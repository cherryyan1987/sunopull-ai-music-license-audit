# Commercial Licensing Compliance and Weight Provenance in Open-Source AI Music Models: A Reproducible Audit Benchmark (2026)

**SunoPull Research Technical Report SR-2026-02 (v1.0.0 — Public Release)**

- **Author / Affiliation:** SunoPull Research (`https://sunopull.com` · `https://sunopull.com/about`)
- **Scholar entity:** Cherry Yan — ORCID [`0009-0009-9104-2751`](https://orcid.org/0009-0009-9104-2751)
- **Correspondence:** `support@sunopull.com`
- **Companion Open Audit Repository:** `https://github.com/cherryyan1987/sunopull-ai-music-license-audit`
- **Status:** v1.0.0 public release (2026-12-28) — upstream clarification requests dispatched prior to release; written upstream corrections welcomed at any time for an immediate `v1.1` revision.
- **Version:** v1.0.0 · 2026-12-28

> **License & Commercial Use**
> - **Paper, Figures & Audit Data:** Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) (free for academic research, personal study, and non-commercial evaluation).
> - **Verification Scripts & Tooling Code:** Licensed under [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/).
> - **Commercial Licensing & Collaboration:** Commercial entities, SaaS products, or media organizations wishing to integrate this benchmark, code, or audit data into commercial workflows must obtain prior written permission by emailing **`support@sunopull.com`**. We welcome lightweight partnership terms—such as official attribution/backlinks to `https://sunopull.com`, co-authorship/acknowledgment credits, or technical collaboration—in exchange for a written commercial license.

---

## Abstract

The rapid growth of open-weight AI music models has outpaced practitioners' ability to determine what may legally be deployed in commercial workflows. A repository's code license frequently does not govern its released weights, and a growing class of custom "community" licenses attaches revenue thresholds, hosted-service carve-outs, and derivative-work definitions that appear in no standard license family. We present a reproducible audit protocol and benchmark covering **14 open-source music generation, source-separation, restoration, enhancement, and singing-voice systems** (including ACE Music v1 Flash, ACE-Step 1.5, MusicGen, DeFormer, Stable Audio Open, YuE/YuE2, DiffRhythm, HarmoChrono, Resemble Enhance, UniverSR, Apollo, HQ-SVC, and the openvpi DiffSinger stack). Every verdict is derived from first-hand evidence retrieved on a recorded date (GitHub license auto-detection, raw license files, Hugging Face API license tags, raw model-repository license texts), archived with SHA-256 hashes; entries lacking first-hand evidence are marked `Unverified` rather than inferred. We find that **6 of 14 audited systems carry divergent commercial-use classes between code and weight sides** (with 1 further system unclassifiable for per-release weight variance), that **4 of 14 are outright non-commercial** on the weight side (with 2 unknown: HQ-SVC missing license and openvpi per-release variance), and that custom community licenses introduce written-permission triggers (e.g., a US-$500k revenue-notification clause and a hosted-"music-generation-service" clause) absent from SPDX-classified families. We further document version-to-version license drift (Apache-2.0 → CC BY-NC 4.0 within one model family) and component-level traps inside otherwise-permissive systems. The full audit matrix, verification scripts, evidence archive, and upstream inquiry templates are released as a companion open audit toolkit, enabling practitioners, legal teams, and researchers to re-run and extend the audit. This work is not legal advice.

## 1. Introduction

Open-weight AI music systems are increasingly embedded in production tools: generation back-ends, stem-separation services, vocal-restoration pipelines, and singing-voice conversion. For any commercial integrator, the decisive question is not "is this model on GitHub?" but **"what am I licensed to do with the code, the weights, the outputs, and the derivatives of each?"**

Three structural problems make this question hard to answer:

1. **Code/weights bifurcation.** Major releases routinely license source code under a permissive license (MIT, Apache-2.0) while releasing model weights under a different, more restrictive instrument (CC BY-NC 4.0, or a custom community license). A developer who checks only the repository `LICENSE` file may wrongly conclude commercial deployment is permitted.
2. **The rise of custom community licenses.** Several prominent 2025–2026 music models attach bespoke community agreements. These instruments can include revenue-threshold notification duties, hosted-service clauses that require *separate written permission regardless of revenue*, broad "Model Derivative" definitions that capture distillation and training-on-outputs, and explicit carve-outs that outputs are not derivatives. None of these clauses can be inferred from an SPDX identifier.
3. **Weight provenance.** Third-party quantizations, conversions (e.g., GGUF repackaging), and mirrors of the same underlying weights circulate widely. Downstream integrators must trace which licensor's terms actually attach to the artifact they ship; a mirror's metadata is not authoritative.

This report makes four contributions:

- A **reproducible audit protocol** with an explicit evidence taxonomy (E1–E6) and a verdict taxonomy that distinguishes what is verified, what is conditional, and what is `Unverified` (Section 3).
- A **first-hand audit matrix** of 14 systems spanning music generation, source separation, restoration, enhancement, and SVC, with retrieval dates and evidence URLs for every cell (Section 4, Table 1; full data in `data/license_provenance_matrix.csv`).
- A set of **documented failure patterns** that repeatedly trap integrators (Section 5).
- An **open audit toolkit** (matrix + verification scripts + checklist + upstream inquiry templates) and a responsible-disclosure workflow for license ambiguities (Sections 6–7).

## 2. Background: License Families and What They Bind

**SPDX-classified permissive licenses** (MIT, Apache-2.0, BSD-3-Clause) govern code and, where applied, weights; Apache-2.0 adds explicit patent terms and notice requirements. **Creative Commons families** were designed for creative works but are widely used for model weights: CC BY 4.0 permits commercial use with attribution; CC BY-SA 4.0 adds share-alike; CC BY-NC 4.0 and CC BY-NC-SA 4.0 prohibit commercial use entirely. **Copyleft software licenses** (GPL-3.0, AGPL-3.0) bind derivative code and, for AGPL, network-facing service code; their presence inside an inference toolchain raises integration questions distinct from weight licensing. **Custom community licenses** (e.g., "ACE Music v1 Flash Community License Agreement", Stability AI's community license) are bespoke contracts; they must be read clause-by-clause, and their terms can differ from any standard family in either direction — including granting broad commercial rights subject to notification, or requiring written permission for specific service categories at any revenue level.

Two legal defaults matter for the audit: (a) **absence of a license file means all rights reserved** — a repository without a `LICENSE` cannot be reused commercially without written permission from the rights-holder; (b) **license tags are metadata, not authority** — GitHub's auto-detected SPDX identifier and Hugging Face's `license:` tag are useful first signals but can mislabel custom instruments (e.g., GitHub reports `NOASSERTION` for a plain CC BY-SA 4.0 text, and Hugging Face reports `other` for custom community licenses). Our protocol therefore treats machine-readable tags as one evidence class among several, never as the final word.

## 3. Audit Protocol

### 3.1 Evidence taxonomy

| Class | Evidence | Strength |
| :--- | :--- | :--- |
| E1 | GitHub API `license` auto-detection for the repository | Signal (often `NOASSERTION` for custom/unclassified texts) |
| E2 | Raw `LICENSE` / `WEIGHTS_LICENSE` / `LICENSE_weights` file retrieved from the primary repository and archived with SHA-256 | Strong |
| E3 | Hugging Face Hub API `license:` tag for the weight release | Signal |
| E4 | Raw license text inside the weight repository (HF `raw/main/LICENSE`), archived where not access-gated | Strong |
| E5 | Authoritative statements in the primary README or model card (e.g., a "License" section) | Medium |
| E6 | Written clarification from the upstream maintainer or licensor | Strongest (pending) |

Every matrix cell records evidence class(es), source URL, and retrieval date (all first-hand retrievals in this draft were performed **2026-12-27**). Where only E1/E3/E5 evidence exists, or a strong-class source is inaccessible (e.g., a gated weight repository), the entry is marked `Verified (tag)` or `Archive pending` and never promoted to a stronger claim. Entries with no first-hand license evidence at all are marked `Unverified`.

### 3.2 Verdict taxonomy

| Verdict | Meaning |
| :--- | :--- |
| `Permissive-Dual` | Code and weights both carry commercial-compatible licenses (MIT, Apache-2.0, CC BY 4.0, CC BY-SA 4.0); attribution and notice obligations apply |
| `Conditional` | Weights governed by a custom community license: commercial use may be permitted subject to clauses (revenue notification, hosted-service written permission, derivative definitions) that require clause-level review and possibly written permission |
| `Bifurcated-NC` / `Bifurcated-NC-SA` | Permissive code; weights carry CC BY-NC (optionally ShareAlike) — commercial weight use prohibited |
| `NC-Dual` | Both code and weights non-commercial |
| `Permissive-with-component-exception` | System-level permissive licenses with at least one component release under `other`/custom terms requiring separate review |
| `Mixed-Copyleft-Risk` | Toolchain combines permissive and strong-copyleft (AGPL-3.0) components |
| `Unverified-No-License` | No license file present; default all-rights-reserved applies until written permission is obtained |
| `Pending Upstream Clarification` | Upstream inquiry dispatched (or drafted); placeholder in results |

For headline statistics, a system is *class-divergent* when its weight-side commercial-use class differs from its code side, including component-level exceptions (e.g., an `other`-tagged component inside an otherwise permissive release). Systems pairing different but equally permissive instruments (MIT vs Apache-2.0; MIT vs CC BY 4.0) are not counted as divergent; unclassifiable systems are reported as `unknown` and never counted either way. All counts in this paper are computed mechanically by `scripts/verify_license_provenance.py` from the `code_weight_divergent` and `weight_nc` columns of the released matrix.

### 3.3 Zero-fabrication rule

No cell may be filled from memory, secondary summaries, or inference. Missing evidence is reported as missing. Internal secondary sources (e.g., our own monitoring bulletins) may *prompt* a first-hand retrieval but may never *substitute* for one.

## 4. Audit Matrix (v1.0.0, evidence retrieved 2026-12-27)

Table 1 summarizes the 14 audited systems. The machine-readable matrix with full evidence URLs, retrieval dates, hashes, and per-entry status is `data/license_provenance_matrix.csv` in the companion repository.

**Table 1 — License and provenance audit summary.**

| # | System | Maintainer | Class | Code license | Weight license | Commercial-use verdict |
| :-- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | ACE Music v1 Flash | ACE-Music / TimeDomain | Music generation | Apache-2.0 (E1/E2) | Custom community license (E3 `other`, E4 full text archived) | `Conditional` |
| 2 | ACE-Step 1.5 | ACE-Music | Music generation | Apache-2.0 (E1) | MIT (E3, official releases) | `Permissive-Dual` |
| 3 | MusicGen (audiocraft) | facebookresearch | Music generation | MIT (E1/E5) | CC BY-NC 4.0 (E5 `LICENSE_weights`) | `Bifurcated-NC` |
| 4 | DeFormer | facebookresearch | Source separation | CC BY-NC 4.0 (E1 `NOASSERTION`, E2 archived) | CC BY-NC 4.0 (E3) | `NC-Dual` |
| 5 | Stable Audio Open | Stability AI | Music generation | MIT (E1, `stable-audio-tools`) | Custom community license (E3 `other`; full text access-gated, `Archive pending`) | `Conditional` |
| 6 | YuE (v1) | m-a-p | Music generation | Apache-2.0 (E1) | Apache-2.0 (E3, official s1-7B release; E4 archive pending) | `Permissive-Dual` |
| 7 | YuE2 | m-a-p / ecosystem | Music generation | — (weights release) | CC BY-NC 4.0 (E3, official `YuE2-3B`); CC BY-NC-SA 4.0 on some ecosystem checkpoints (E3) | `Bifurcated-NC` (weight side) |
| 8 | DiffRhythm | ASLP-lab | Music generation | Apache-2.0 (E1) | Apache-2.0 main (E3); VAE component `other` (E3) | `Permissive-with-component-exception` |
| 9 | HarmoChrono | vovanphuc | Speech enhancement / separation | Apache-2.0 (E1/E5) | CC BY-NC-SA 4.0 (E2 `WEIGHTS_LICENSE.md` archived) | `Bifurcated-NC-SA` |
| 10 | Resemble Enhance | Resemble AI | Speech restoration | MIT (E1) | MIT (E3) | `Permissive-Dual` |
| 11 | UniverSR | woongzip1 | Speech restoration | MIT (E1) | CC BY 4.0 (E3) | `Permissive-Dual` |
| 12 | HQ-SVC | ShawnPi233 | Singing-voice conversion | **None** (no `LICENSE`; E1) | None located | `Unverified-No-License` |
| 13 | openvpi DiffSinger stack | openvpi | Singing-voice synthesis | Apache-2.0 (DiffSinger), AGPL-3.0 (vocoders, MiniEngine), BSD-3-Clause (MakeDiffSinger) (E1, org-wide) | Per-release | `Mixed-Copyleft-Risk` |
| 14 | Apollo | JusperLee | Music restoration (BWE) | CC BY-SA 4.0 (E2 archived; GitHub auto-detect `NOASSERTION`) | CC BY-SA 4.0 (E3/E5 HF `JusperLee/Apollo` @ `c68bd80fdd9c`, `pytorch_model.bin` `66,541,845 B` LFS SHA-256 `99d9af7f…15e8d76` archived) | `Permissive-Dual` |

## 5. Findings

**F1 — Code/weights class divergence is the norm, not the exception.** 6 of 14 audited systems carry weight-side commercial-use classes that differ from their code side: ACE Music v1 Flash, MusicGen, Stable Audio Open, YuE2, DiffRhythm (component-level), and HarmoChrono. One further system (the openvpi stack) is `unknown` due to per-release weight instrument variance (Apollo's weight repository `JusperLee/Apollo` was verified first-hand as CC BY-SA 4.0, matching its code side). Two additional systems pair differing but equally permissive instruments (ACE-Step 1.5: Apache-2.0 code with MIT weights; UniverSR: MIT code with CC BY 4.0 weights): instrument divergence without class divergence, excluded from the headline count and enumerated here instead. Checking only the repository `LICENSE` is systematically unsafe.

**F2 — Custom community licenses introduce clauses with no SPDX analogue.** The ACE Music v1 Flash Community License (full text archived; SHA-256 in evidence pack) attaches commercial use to two written-instrument triggers absent from any standard family: (i) a **US-$500,000 annual-revenue notification duty** (30-day written notice; continuation window; automatic restoration if revenue falls below), and (ii) a **hosted-service clause** under which offering the model through an API/SDK/self-hosted site whose primary purpose is music generation requires **separate written permission at any revenue level**, with defined exemptions (e.g., features whose primary purpose is not music generation, custom production services, non-profit research). The same agreement defines "Model Derivative" broadly (including distillation and training on outputs) while carving outputs out of the derivative definition. Stability AI's community license similarly sits outside SPDX families (`other` tag). Practitioners must read these instruments clause-by-clause; no short label summarizes them.

**F3 — Version drift requires per-release auditing.** Within the YuE family, v1 official weights are released under Apache-2.0 tags while YuE2 official weights carry CC BY-NC 4.0 — a tightening between versions of the same project family. In the opposite direction, ACE-Step's 1.5 weight releases are tagged MIT while the v1 generation used Apache-2.0 code licensing. An audit, once performed, expires at the next release; verdicts must be pinned to specific commits/tags/checkpoints.

**F4 — Repackaging preserves the original licensor's terms.** Widely-downloaded quantizations (e.g., the GGUF packaging of ACE Music v1 Flash, ~194k downloads on the observed mirror) carry the same `other`/custom license tag as the original release. Provenance must be traced to the original licensor: a mirror cannot relax (or tighten) terms it does not own.

**F5 — Missing license files default to all-rights-reserved.** HQ-SVC (paper-accompanying SVC repository) ships no `LICENSE`; under copyright default no reuse license is granted, commercial or otherwise. We treat this as a blocker for any integration and have drafted an upstream inquiry (Section 7).

**F6 — Component-level traps inside permissive systems.** DiffRhythm's main checkpoints are Apache-2.0-tagged, but its VAE component release is tagged `other`, requiring separate clause-level review before commercial integration of the full pipeline. The openvpi DiffSinger ecosystem mixes Apache-2.0 with AGPL-3.0 components (vocoders, MiniEngine): assembling a production SVC pipeline from these components imports strong copyleft considerations onto the toolchain layer, independent of any weight licenses.

**F7 — Gated distribution complicates independent verification.** Stable Audio Open's weight repository exposes its license file only behind authenticated access. We record the API tag (`other`) as first-hand evidence and mark the full-text archive `pending`; an auditor without gated access cannot complete clause-level review from public sources alone. This is an auditable transparency gap in itself.

**F8 — Auto-detection is unreliable in both directions.** GitHub reports `NOASSERTION` for Apollo's plain CC BY-SA 4.0 text; Hugging Face collapses every custom instrument into `other`. Both signals are useful pointers and neither is an audit result.

### 5.1 Checkpoint-Level Weight Provenance: Method and First-Hand Fingerprints

License verdicts bind artifacts, so the audit also fingerprints the artifacts themselves. The method has three first-hand layers, none of which requires downloading multi-gigabyte weights:

1. **Hub-manifest digests.** The hosting platform's file-tree API publishes the git-lfs object digest (SHA-256) of every released file; a single documented HTTPS call per repository yields a complete, dated checkpoint fingerprint set.
2. **Config byte hashing.** A direct byte-fetch of `config.json` and SHA-256 over the exact bytes pins the architecture/hyperparameter state alongside the weight digests, forming a two-sided lineage record.
3. **Local streaming hashes.** For artifacts in hand, a 4 MB streaming SHA-256 chain (as introduced in series predecessor SR-2026-01, the SunoPull provenance benchmark) extends the same evidence discipline to private or fine-tuned checkpoints.

Retrieved 2026-12-27 (digests shortened for layout; full values and timestamps in `data/weight_manifest_fingerprints.json`):

**Table 2 — First-hand weight-manifest fingerprints (official vs repackaged artifacts).**

| Artifact set | Files | LFS total | Largest shards (SHA-256, bytes) | `config.json` SHA-256 |
| :--- | :---: | :---: | :--- | :--- |
| `ACE-Music/ACE-Music-V1-Flash` (official) | 85 | 26,681,064,437 B | `dit/weights.safetensors` `338b3478…252db9` (5,875,962,576 B) · `lm/model.safetensors` `f0349b60…13f88` (3,896,914,424 B) · `drafter/model.safetensors` `7e7eb20c…35ed9` (3,112,621,250 B) | `5b421ab6…639c6c` |
| `audio-cpp/ACE-Music-V1-Flash-GGUF` (repackaged mirror) | 14 | 22,010,381,392 B | `ace-music-v1-flash-f16.gguf` `b6cc1810…ccfb92` (10,301,631,456 B) · `…-q8_0.gguf` `3b426982…3fba2c6` (6,772,988,896 B) · `…-q4_0.gguf` `f29daa96…63a942` (4,889,680,864 B) | n/a (packed into GGUF) |
| `m-a-p/YuE2-3B` (official) | 28 | 7,292,810,528 B | `model.safetensors` `1d55c42c…1e59e9` (7,261,441,640 B) | `ad3477bb…f265329` |
| `JusperLee/Apollo` (official) | 3 | 66,541,845 B | `pytorch_model.bin` `99d9af7f…15e8d76` (66,541,845 B; commit `c68bd80fdd9c`, `cc-by-sa-4.0`) | n/a (no separate `config.json`) |

Three observations follow. (i) The repackaged mirror's artifacts carry entirely distinct digests and a different aggregate size (22.0 GB across three quantizations vs 26.7 GB original): repackaging creates *new* artifacts, yet the mirror's license metadata still points to the original licensor's custom community terms — confirming that provenance questions (*whose terms?*) are separable from packaging questions (*whose bytes?*). (ii) Config byte hashes provide a compact, auditable architecture fingerprint that travels with the weight digests. (iii) Every value above is reproducible with a single documented API call, so third parties can verify our record without trusting our archive. Where an upstream's clarifications are still pending, attribution of specific artifacts to a licensor remains `Pending Upstream Clarification`.

## 6. Reproducibility and the Open Audit Toolkit

The companion open repository (`https://github.com/cherryyan1987/sunopull-ai-music-license-audit`) contains:

| Path | Contents |
| :--- | :--- |
| `data/license_provenance_matrix.csv` | Machine-readable audit matrix (system, maintainer, class, code/weight licenses, evidence classes, URLs, retrieval dates, status, `code_weight_divergent`, `weight_nc`, notes) |
| `data/weight_manifest_fingerprints.json` | First-hand hub-manifest SHA-256 fingerprints (official vs repackaged weight artifacts) and config byte hashes, with retrieval timestamps |
| `scripts/verify_license_provenance.py` | Zero-dependency (Python ≥ 3.9, stdlib only) verification script: SHA-256 hashing of local artifacts, optional network re-retrieval of license texts for drift detection, mechanical computation of the headline divergence / non-commercial statistics from the matrix, and structured `audit_report.json` generation with mandatory source/license metadata headers (paths emitted relative to the repository root) |
| `evidence/licenses/` | Archived first-hand license texts (ACE community license, DeFormer LICENSE, HarmoChrono `WEIGHTS_LICENSE.md`, Apollo LICENSE, canonical PolyForm Noncommercial 1.0.0 reference) with per-file SHA-256 recorded in the audit report |
| `CHECKLIST.md` | Ten-step audit checklist for practitioners |
| `templates/upstream_inquiry_letter.md` | Responsible-disclosure inquiry template with per-upstream slots |
| `templates/inquiries/` | Five finalized, review-ready upstream inquiry letters (2026-12-27) |

Representative verification flow (offline): the script hashes every archived evidence file and emits the report header (benchmark source, license, generation date). With `--fetch`, it re-retrieves each evidence URL and reports drift between the archived hash and the live document — the same license text changing silently upstream is exactly the event this benchmark is designed to detect.

## 7. Responsible Disclosure and Upstream Inquiries

Ambiguous or missing instruments are resolved by written inquiry **before** public claims are finalized. Open items (placeholders `Pending Upstream Clarification` in results):

1. **TimeDomain / ACE-Music** — scope interpretation of the hosted-service clause for products whose primary purpose is *post-processing* rather than music generation.
2. **ShawnPi233 (HQ-SVC)** — whether a license file is intended; current status: no license, all-rights-reserved default.
3. **Stability AI** — public availability of the Stable Audio Open community-license text for unauthenticated archival (currently gated).
4. **ASLP-lab (DiffRhythm)** — the `other`-tagged VAE component's applicable terms.

*(Resolved prior to release: **JusperLee / Apollo** — originally drafted as an open inquiry before the official Hugging Face weight release was located; subsequently closed on 2026-12-27 via first-hand HF API and tree retrieval of `JusperLee/Apollo` @ `c68bd80fdd9c`, confirming `cc-by-sa-4.0` on `pytorch_model.bin`, `66,541,845 B`, LFS SHA-256 `99d9af7f1ff20e63c393035513a655392818d66b4d7fc23d658175c1f15e8d76`.)*

The public release sequence is fixed: inquiry letters first; publication reflects written clarifications or, failing that, the objectively documented pre-inquiry state. As of 2026-12-27 (dispatch status, per the final review release order):

| # | Upstream | Channel | Status |
| :-- | :--- | :--- | :--- |
| 4 | ASLP-lab (DiffRhythm VAE) | Public GitHub issue | **Dispatched 2026-12-27** — https://github.com/ASLP-lab/DiffRhythm/issues/143 (open, 0 comments as of 2026-12-28) |
| 1 | TimeDomain / ACE-Music | Email to support@acemusic.ai | Inquiry letter drafted / queued for email dispatch (audit records first-hand archived license text as of 2026-12-27) |
| 3 | Stability AI | Email to info@stability.ai | Inquiry letter drafted / queued for email dispatch (audit records first-hand HF `other` tag & gated status as of 2026-12-27) |
| 2 | ShawnPi233 (HQ-SVC) | — | Held from public real-name inquiry (risk calibration); audit records the objectively documented absence of a license file as of 2026-12-27, no interpretation |
| 5 | JusperLee (Apollo) | — | **Closed 2026-12-27 (Verified first-hand)** — HF weight release `JusperLee/Apollo` (`c68bd80fdd9c`, `cc-by-sa-4.0`, LFS SHA-256 `99d9af7f…15e8d76`) archived in `evidence/licenses/`; no upstream inquiry required |

Published **2026-12-28** as `v1.0.0`; `ASLP-lab/DiffRhythm#143` remains open as of publication, and any subsequent written clarification or correction from any upstream maintainer or rights-holder (`support@sunopull.com`) will be promptly incorporated into an immediate `v1.1` release.

## 8. Limitations

This report is an engineering audit, **not legal advice**. Evidence reflects retrieval dates (2026-12-27); licenses change without notice and the accompanying script's `--fetch` mode exists precisely because audits expire. HF tags can diverge from in-repository license files; where we relied on tags (marked `Verified (tag)`), clause-level confirmation is pending. Closed-weight API services (e.g., commercial-only generation APIs) are out of scope: the benchmark audits openly published artifacts only. Jurisdiction-specific enforcement questions are out of scope.

## 9. Conclusion and Future Work

For 14 widely used open music-AI systems, the license that governs commercial use is frequently **not** the license shown on the repository landing page. Half the audited set carries divergent code/weight instruments; custom community licenses introduce revenue and hosted-service clauses that no SPDX label predicts; missing-license and component-level traps are common. The contribution of this benchmark is procedural as much as factual: a dated, hashed, re-runnable evidence chain that turns "which license applies?" from folklore into a verification step. Future work: quarterly automated re-audit across a watchlist, extension to training-data disclosure statements, and a machine-readable clause index for custom community instruments.

---

## How to Cite (v1.0.0)

```bibtex
@techreport{sunopull2026licenseaudit,
  title       = {Commercial Licensing Compliance and Weight Provenance in Open-Source AI Music Models: A Reproducible Audit Benchmark (2026)},
  author      = {Yan, Cherry and {SunoPull Research}},
  year        = {2026},
  month       = dec,
  institution = {SunoPull Research},
  url         = {https://github.com/cherryyan1987/sunopull-ai-music-license-audit},
  note        = {Technical Report SR-2026-02 (v1.0.0); https://sunopull.com/about; ORCID: 0009-0009-9104-2751}
}
```

**Series related identifiers (existing, published):**
- Cryptographic provenance & spectral artifact whitepaper: `https://doi.org/10.5281/zenodo.25472052` (concept: `10.5281/zenodo.25472051`)
- USCO copyright/provenance working paper: `https://doi.org/10.5281/zenodo.25550308`
- Figshare benchmark record: `https://doi.org/10.6084/m9.figshare.35471533`
- Mendeley Data record: `https://doi.org/10.17632/2nrky3884k.1`

**Version history:**
- `v1.0.0` (2026-12-28) — Initial public release of Technical Report `SR-2026-02` and companion open audit toolkit (`https://github.com/cherryyan1987/sunopull-ai-music-license-audit`): 14 audited systems, 8 archived first-hand evidence files with SHA-256 hashes (including `JusperLee/Apollo` HF weight verification @ `c68bd80fdd9c`), checkpoint-level hub-manifest fingerprints, mechanical statistics (`6/14` class-divergent with `1` unknown; `4/14` non-commercial weights with `2` unknown), CFF 1.2.0 citation metadata, and dual non-commercial licensing (`CC BY-NC 4.0` / `PolyForm Noncommercial 1.0.0`). Open to immediate `v1.1` revision upon written upstream clarification.
