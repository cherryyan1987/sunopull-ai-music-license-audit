#!/usr/bin/env python3
"""Open AI Music Model License & Weight-Provenance Audit Verifier (v0.1).

Zero third-party dependencies (Python >= 3.9, standard library only).

Modes:
  default        Hash the local evidence archive, read the audit matrix, and
                 emit audit_report.json with mandatory source/license metadata.
  --hash-file F  Print the SHA-256 of any local artifact (weight/config
                 provenance chain) and append it to the report.
  --fetch        Re-retrieve each evidence URL listed in the matrix and report
                 drift vs the archived SHA-256 (license texts that changed
                 upstream since archival). Requires network; skips failures.

Engineering audit, not legal advice.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

SCHEMA_VERSION = "1.0"
CHUNK = 4 * 1024 * 1024  # 4 MB streaming, mirrors the SunoPull provenance chain

HEADER = {
    "schemaVersion": SCHEMA_VERSION,
    "benchmark": "Open AI Music Model License & Weight-Provenance Audit Benchmark (2026)",
    "source": "SunoPull Research (https://sunopull.com/about)",
    "license_code": "PolyForm Noncommercial 1.0.0 (https://polyformproject.org/licenses/noncommercial/1.0.0/)",
    "license_data": "CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/)",
    "disclaimer": "Engineering audit, not legal advice.",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(CHUNK), b""):
            h.update(chunk)
    return h.hexdigest()


def rel_posix(p: Path, root: Path) -> str:
    """POSIX path relative to the repository root when inside it; bare
    filename otherwise (never emit absolute local paths)."""
    try:
        return p.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return p.name


def count_values(rows: list, column: str) -> dict:
    out = {"yes": 0, "no": 0, "unknown": 0}
    for row in rows:
        v = (row.get(column) or "unknown").strip().lower()
        out[v if v in out else "unknown"] += 1
    return out


def hash_evidence_dir(evidence_dir: Path) -> dict:
    out = {}
    if not evidence_dir.is_dir():
        return out
    for p in sorted(evidence_dir.rglob("*")):
        if p.is_file():
            out[str(p.relative_to(evidence_dir))] = {
                "bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            }
    return out


def load_matrix(matrix_path: Path) -> list:
    if not matrix_path.is_file():
        return []
    with matrix_path.open(newline="", encoding="utf-8") as fh:
        return [
            {k: (v or "").strip() for k, v in row.items()}
            for row in csv.DictReader(fh)
        ]


def name_to_evidence_file(name: str) -> str:
    """Best-effort mapping from a matrix name to its archived evidence file."""
    slug = {
        "ACE Music v1 Flash": "ACE-Music-V1-Flash-Community-License_2026-12-27.txt",
        "DeFormer": "DeFormer-LICENSE_2026-12-27.txt",
        "HarmoChrono": "HarmoChrono-WEIGHTS_LICENSE_2026-12-27.md",
        "Apollo": "Apollo-LICENSE_2026-12-27.txt",
    }.get(name)
    return slug or ""


def fetch_url(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "SunoPull-Audit-Verifier/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def main() -> int:
    here = Path(__file__).resolve().parent          # .../scripts
    root = here.parent                              # repository root
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--matrix", default=str(root / "data" / "license_provenance_matrix.csv"))
    ap.add_argument("--evidence-dir", default=str(root / "evidence" / "licenses"))
    ap.add_argument("--out", default=str(root / "audit_report.json"))
    ap.add_argument("--hash-file", action="append", default=[], help="local artifact to hash (repeatable)")
    ap.add_argument("--fetch", action="store_true", help="re-fetch evidence URLs and detect drift")
    args = ap.parse_args()

    report = dict(HEADER)
    report["generated"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    report["matrixPath"] = rel_posix(Path(args.matrix), root)
    report["evidenceDir"] = rel_posix(Path(args.evidence_dir), root)

    matrix = load_matrix(Path(args.matrix))
    report["matrixEntries"] = len(matrix)
    report["verdicts"] = {}
    for row in matrix:
        v = row.get("verdict", "unknown")
        report["verdicts"][v] = report["verdicts"].get(v, 0) + 1
    report["summary"] = {
        "systems": len(matrix),
        "codeWeightDivergent": count_values(matrix, "code_weight_divergent"),
        "weightNonCommercial": count_values(matrix, "weight_nc"),
    }

    evidence = hash_evidence_dir(Path(args.evidence_dir))
    report["evidenceFiles"] = evidence

    if args.hash_file:
        report["hashedArtifacts"] = []
        for f in args.hash_file:
            p = Path(f)
            if not p.is_file():
                print(f"error: no such file: {f}", file=sys.stderr)
                return 2
            entry = {"file": rel_posix(p, root), "bytes": p.stat().st_size, "sha256": sha256_file(p)}
            report["hashedArtifacts"].append(entry)
            print(f"{entry['sha256']}  {entry['bytes']:>12} B  {p}")

    if args.fetch:
        drift = []
        for row in matrix:
            name, url = row.get("system", ""), row.get("evidence_url", "")
            key = name_to_evidence_file(name)
            if not url or not url.startswith("http"):
                continue
            try:
                live = fetch_url(url)
            except Exception as exc:  # noqa: BLE001 - report, never crash
                drift.append({"system": name, "url": url, "status": "fetch-failed", "error": str(exc)})
                continue
            rec = {
                "system": name,
                "url": url,
                "liveBytes": len(live),
                "liveSha256": hashlib.sha256(live).hexdigest(),
                "status": "fetched-no-archive-to-compare",
            }
            if key and key in evidence:
                rec["archivedSha256"] = evidence[key]["sha256"]
                rec["drift"] = rec["archivedSha256"] != rec["liveSha256"]
                rec["status"] = "drift-detected" if rec["drift"] else "matches-archive"
            drift.append(rec)
        report["fetchResults"] = drift

    out = Path(args.out)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"audit_report.json -> {out}  ({report['matrixEntries']} matrix entries, {len(evidence)} evidence files)")
    if evidence:
        print("\nEvidence archive hashes:")
        for name, rec in evidence.items():
            print(f"  {rec['sha256']}  {rec['bytes']:>9} B  {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
