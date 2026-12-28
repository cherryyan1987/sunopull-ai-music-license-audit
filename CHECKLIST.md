# Audit Checklist — Open AI Music Model License & Provenance (v0.1)

Before integrating any open music-AI system into a commercial (or any
production) workflow, complete every step. Record evidence URLs and retrieval
dates for each; archive raw texts with `scripts/verify_license_provenance.py`.

1. **Locate the primary source.** Identify the *original* maintainer's code
   repository and weight release. Treat mirrors, quantizations, and GGUF/ONNX
   repackagings as non-authoritative copies whose terms derive from the
   original licensor.
2. **Detect the code license.** Read GitHub's auto-detected identifier AND the
   raw `LICENSE` file. If auto-detection says `NOASSERTION`, classify the full
   text yourself (e.g., a plain CC BY-SA 4.0 text is not "unlicensed").
3. **Locate every weight release.** Check the model hub (Hugging Face or
   equivalent) for the *official* release, note the `license:` tag, and open the
   raw license file inside the weight repository. If gated, record that the
   full text is inaccessible to unauthenticated auditors.
4. **Read the weight license in full, clause by clause.** Watch for: revenue
   thresholds (e.g., USD 500k notification duties), hosted-service clauses
   (written permission required for API/SDK/self-hosted serving), derivative
   definitions (do they capture distillation or training on outputs?), and
   output carve-outs (are generated works derivatives?).
5. **Audit the components, not just the headline model.** Separately verify
   every required component (VAE, vocoder, speaker encoder, slicer,
   inference engine). A permissive model with an `other`-tagged component is
   not fully permissive (see DiffRhythm VAE).
6. **Check the toolchain for copyleft.** AGPL-3.0/GPL-3.0 components in the
   inference path (e.g., openvpi vocoders/MiniEngine) raise obligations
   independent of any weight license.
7. **Pin the version.** Licenses drift between releases (Apache-2.0 weights in
   one version, CC BY-NC 4.0 in the next). Record the exact repo commit, HF
   revision, and checkpoint filenames you audited.
8. **If no `LICENSE` exists, stop.** Absence means all rights reserved: obtain
   written permission before any use. Send a short, neutral inquiry (see
   `templates/upstream_inquiry_letter.md`).
9. **Hash and archive.** Run the verifier over the evidence pack
   (`python3 scripts/verify_license_provenance.py`) and store the emitted
   `audit_report.json` with your integration records.
10. **Schedule re-verification.** Re-run with `--fetch` at least quarterly and
    before every major release; silently changed upstream license texts are
    exactly what the drift check is for.

**Verdict vocabulary:** `Permissive-Dual` · `Conditional` · `Bifurcated-NC(-SA)` ·
`NC-Dual` · `Permissive-with-component-exception` · `Mixed-Copyleft-Risk` ·
`Unverified-No-License` · `Pending Upstream Clarification`. When in doubt, mark
`Unverified` — never infer.

*Engineering audit, not legal advice. SunoPull Research (2026).*
