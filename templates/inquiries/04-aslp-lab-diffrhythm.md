# Inquiry 4 — ASLP-lab (DiffRhythm)

**Status: DISPATCHED 2026-12-27 — GitHub Issue https://github.com/ASLP-lab/DiffRhythm/issues/143 (open)**
Sent as: public GitHub issue (per COO final-review release order; disclosure window: priority clarifications until 2027-01-04, preprint planned 2027-01-05, post-publication written corrections accepted into an immediate v1.1 revision)

---

*Dispatched text (verbatim):*

Dear DiffRhythm maintainers,

We are SunoPull Research, an independent audio-engineering research group (https://sunopull.com/about). While preparing a public, reproducible audit of licensing and weight provenance across open music-AI systems, we reviewed DiffRhythm at:

- Code repository: https://github.com/ASLP-lab/DiffRhythm (observed 2026-12-27; Apache-2.0)
- Weight releases: https://huggingface.co/ASLP-lab/DiffRhythm-base, https://huggingface.co/ASLP-lab/DiffRhythm-full, and https://huggingface.co/ASLP-lab/DiffRhythm2 (observed 2026-12-27; apache-2.0)
- VAE component release: https://huggingface.co/ASLP-lab/DiffRhythm-vae (observed 2026-12-27; license metadata reported as "other")

**What we observed (factual, first-hand):** the main checkpoint releases carry the `apache-2.0` tag, while the VAE component release carries an `other` license tag without an accompanying standard license identifier.

**What we would be grateful to have clarified in writing:**

1. Which license governs the VAE component release (`DiffRhythm-vae`) — is it covered by the Apache-2.0 terms of the main release, or by separate terms?
2. May the VAE component be redistributed and used commercially as part of a full DiffRhythm inference pipeline?
3. May we reference your reply as the authoritative input to our audit record?

We will treat your reply as authoritative. We plan to publish the initial preprint of our audit on **2027-01-05** and will keep a priority window for your clarifications until **2027-01-04**; after publication we remain open to written corrections at any time and will issue a v1.1 revision immediately upon receiving one. If no reply arrives before publication, our report will state the pre-inquiry, objectively documented status only (component tagged `other` as of 2026-12-27), with no interpretation. If any statement above is inaccurate, please correct it and we will amend immediately. This request is for factual clarification only and is not legal advice or an opinion on your licensing.

With thanks for your time,

Cherry Yan — SunoPull Research
support@sunopull.com · https://sunopull.com/about · ORCID 0009-0009-9104-2751
