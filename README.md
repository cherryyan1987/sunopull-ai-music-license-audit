# SunoPull Research — Open AI Music Model License & Weight-Provenance Audit Toolkit (2026)

> **Release: `v1.0.0` (2026-12-28) — Technical Report `SR-2026-02`**  
> Companion repository for *Commercial Licensing Compliance and Weight Provenance in Open-Source AI Music Models: A Reproducible Audit Benchmark (2026)*.  
> **Zenodo Permanent DOI (v1.0.0):** [`10.5281/zenodo.25704186`](https://doi.org/10.5281/zenodo.25704186) ([Record](https://zenodo.org/records/25704186)) · **Concept DOI:** [`10.5281/zenodo.25704185`](https://doi.org/10.5281/zenodo.25704185)  
> **Dataset Mirrors:** [Hugging Face](https://huggingface.co/datasets/cherryyan/sunopull-ai-music-license-audit) · [Kaggle](https://www.kaggle.com/datasets/sunopullresearch/sunopull-ai-music-license-audit-benchmark-2026)  
> **Author / Affiliation:** SunoPull Research (`Cherry Yan`, ORCID [`0009-0009-9104-2751`](https://orcid.org/0009-0009-9104-2751)) · [`https://sunopull.com/about`](https://sunopull.com/about) · `support@sunopull.com`

---

> **License & Commercial Use**
> - **Paper, Figures & Audit Data (`whitepaper.md`, PDF, `data/`, `evidence/`, `audit_report.json`):** Licensed under **[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)** (free for academic research, personal study, and non-commercial evaluation; attribution required).
> - **Verification Scripts & Tooling Code (`scripts/`):** Licensed under **[PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/)** (see `LICENSE` and `NOTICE`).
> - **Commercial Licensing & Collaboration:** Commercial entities, SaaS products, or media organizations wishing to integrate this benchmark, code, or audit data into commercial workflows must obtain prior written permission by emailing **`support@sunopull.com`**. Lightweight partnership terms—such as official attribution/backlinks to `https://sunopull.com`, co-authorship/acknowledgment credits, or technical collaboration—are welcome in exchange for a written commercial license.
> - **Hosted browser tools for audio post-production and co-creation provenance verification:** [`https://sunopull.com`](https://sunopull.com)

---

## Overview

A dated, hashed, re-runnable engineering audit of **14 open-source music generation, source-separation, restoration, enhancement, and singing-voice systems**, determining which licenses actually bind code, weights, components, and derivatives—using first-hand evidence only. Entries lacking first-hand evidence are marked `Unverified`; written upstream clarifications are accepted at any time via `support@sunopull.com` for an immediate `v1.1` revision.

## Headline Findings (`v1.0.0`, first-hand evidence retrieved `2026-12-27`)

- **6 / 14** systems carry divergent commercial-use classes between code and weight sides (including component-level exceptions), with **1** further system (`openvpi` stack) unclassifiable (`unknown`) due to per-release weight variance (`8 / 14` pair differing license instruments overall).
- **4 / 14** are outright non-commercial on the weight side (`MusicGen`, `DeFormer`, `YuE2`, `HarmoChrono`), with **2** `unknown` (`HQ-SVC` missing license, `openvpi` per-release).
- **Custom community licenses** introduce written-permission triggers with no SPDX analogue—for example, a **USD 500k annual-revenue notification duty** and a **hosted "music-generation-service" clause** requiring separate written permission at any revenue level (`ACE Music v1 Flash`; full license text archived with SHA-256).
- **Version drift is real:** within one model family (`YuE` → `YuE2`), official weight licensing tightened from `Apache-2.0` to `CC BY-NC 4.0`. Every audit must be pinned to a specific commit/checkpoint.
- **Missing `LICENSE` = all rights reserved** (`HQ-SVC`): no reuse license exists until the rights-holder grants one.
- **Auto-detection tags are signals, not verdicts:** GitHub reports `NOASSERTION` for plain `CC BY-SA 4.0` (`Apollo`, whose Hugging Face weight release `JusperLee/Apollo` @ `c68bd80fdd9c`, `pytorch_model.bin` LFS SHA-256 `99d9af7f…15e8d76`, is also verified first-hand as `CC BY-SA 4.0`), while Hugging Face collapses custom instruments into `other`.

## Repository Contents

| Path | Contents |
| :--- | :--- |
| `whitepaper.md` | Full English technical report `SR-2026-02` (`v1.0.0`, Markdown source) |
| `SunoPull-2026-License-Provenance-Audit-Whitepaper-v1.0.0.pdf` | Publication-formatted 8-page PDF (`v1.0.0`) |
| `data/license_provenance_matrix.csv` | Machine-readable 14-system audit matrix (code/weight licenses, evidence classes, URLs, retrieval dates, verdicts) |
| `data/weight_manifest_fingerprints.json` | First-hand hub-manifest SHA-256 fingerprints: official vs. repackaged GGUF mirror weight artifacts and `config.json` byte hashes |
| `scripts/verify_license_provenance.py` | Zero-dependency verifier (Python `>= 3.9` stdlib): evidence hashing, optional live `--fetch` drift detection, mechanical matrix statistics, structured `audit_report.json` |
| `evidence/licenses/` | Archived first-hand license texts & Hugging Face API snapshots (8 files, SHA-256 recorded in `audit_report.json`) |
| `CHECKLIST.md` | Ten-step license & weight-provenance audit checklist for engineering teams |
| `templates/upstream_inquiry_letter.md` & `templates/inquiries/` | Responsible-disclosure inquiry template & dispatch archive |
| `CITATION.cff` / `LICENSE` / `LICENSE-DATA.md` / `NOTICE` | Machine-readable citation metadata (CFF 1.2.0) and dual non-commercial license files |

## Quick Start (Zero Dependencies)

```bash
# Offline: hash the evidence archive, compute matrix statistics, and emit audit_report.json
python3 scripts/verify_license_provenance.py

# Hash any local checkpoint or config artifact (4 MB streaming SHA-256)
python3 scripts/verify_license_provenance.py --hash-file /path/to/checkpoint.safetensors

# Online: re-fetch evidence URLs and detect upstream license drift vs archived SHA-256
python3 scripts/verify_license_provenance.py --fetch
```

Requires Python `>= 3.9` (standard library only).

## How to Cite (One-Click BibTeX & GitHub *Cite this repository*)

> SunoPull Research (2026). *Commercial Licensing Compliance and Weight Provenance in Open-Source AI Music Models: A Reproducible Audit Benchmark (2026)*. Technical Report `SR-2026-02` (`v1.0.0`). Available at: `https://github.com/cherryyan1987/sunopull-ai-music-license-audit` and `https://sunopull.com/about`.

```bibtex
@techreport{sunopull2026licenseaudit,
  title       = {Commercial Licensing Compliance and Weight Provenance in Open-Source AI Music Models: A Reproducible Audit Benchmark (2026)},
  author      = {Yan, Cherry and {SunoPull Research}},
  year        = {2026},
  month       = dec,
  institution = {SunoPull Research},
  doi         = {10.5281/zenodo.25704186},
  url         = {https://doi.org/10.5281/zenodo.25704186},
  note        = {Technical Report SR-2026-02 (v1.0.0); https://sunopull.com/about; ORCID: 0009-0009-9104-2751}
}
```

## Related SunoPull Research Series & Permanent DOIs

- **SR-2026-01 (Spectral & Cryptographic Provenance Benchmark):** Zenodo DOI [`10.5281/zenodo.25472052`](https://doi.org/10.5281/zenodo.25472052) · Figshare DOI [`10.6084/m9.figshare.35471533`](https://doi.org/10.6084/m9.figshare.35471533) · Mendeley Data DOI [`10.17632/2nrky3884k.1`](https://doi.org/10.17632/2nrky3884k.1)
- **USCO Copyright Provenance Working Paper:** Zenodo DOI [`10.5281/zenodo.25550308`](https://doi.org/10.5281/zenodo.25550308)
- **Research Index:** [`https://sunopull.com/about`](https://sunopull.com/about)

## Related Tools

Browser-based audio diagnostics and post-production workflows maintained by SunoPull Research:

- **AI Music Humanizer** ([`https://sunopull.com/ai-music-humanizer`](https://sunopull.com/ai-music-humanizer)) — 12-stem acoustic human–AI co-creation and aligned MIDI workflow for re-instrumenting AI-generated tracks with studio-sampled acoustic parts.
- **Song Analyzer** ([`https://sunopull.com/song-analyzer`](https://sunopull.com/song-analyzer)) — 4D audio quality and release-readiness diagnostics covering integrated loudness (LUFS), true peak, spectral artifacts, and tempo drift.
- **Audio Visualizer** ([`https://sunopull.com/audio-visualizer`](https://sunopull.com/audio-visualizer)) — Watermark-free 2D/Pro/3D audio visualizer and Spotify Canvas generator rendered directly from source audio.
- **AI Music Enhancer** ([`https://sunopull.com/ai-music-enhancer`](https://sunopull.com/ai-music-enhancer)) — Spectral clarity, vocal enhancement, and loudness-matched acoustic restoration workflow targeting streaming release dynamics (integrated LUFS and true-peak headroom).

*This toolkit is an engineering audit, not legal advice. Every verdict is pinned to an evidence retrieval date; upstream licenses may change without notice.*
