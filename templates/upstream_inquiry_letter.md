# Upstream License Inquiry Letter — Responsible Disclosure Template (v0.1)

Neutral, non-promotional, one page. Send from `support@sunopull.com` before any
public claim about the queried system is finalized. Replace every `[bracketed]`
slot. Keep the legal-interpretation disclaimer; we ask, we do not assert.

---

**Subject:** License clarification request — [PROJECT NAME] ([artifact: code repository / model weights / component])

Dear [MAINTAINER / LICENSOR TEAM],

We are [SunoPull Research, an independent audio-engineering research group
(https://sunopull.com/about)]. While preparing a public, reproducible audit of
licensing and weight provenance across open music-AI systems, we reviewed
[PROJECT NAME] at:

- Code repository: [URL] (observed [DATE])
- Weight release: [URL] (observed [DATE])

**What we observed (factual, first-hand):**

1. [E.g., the repository contains no LICENSE file; GitHub reports no license.]
2. [E.g., the model release carries a custom community license; section [X.Y]
   states [short neutral quote of the clause].]

**What we would be grateful to have clarified in writing:**

1. [PRECISE QUESTION — e.g., "Does the hosted-service clause apply to a
   product whose primary purpose is audio post-processing rather than music
   generation?"]
2. [E.g., "Is a license file intended for the repository, and under which
   terms may the weights be redistributed?"]
3. [E.g., "Is the weight license text publicly available for unauthenticated
   archival by independent auditors?"]

We will treat your reply as the authoritative input to our audit record. If we
receive no reply within [30] days, our public report will state the
pre-inquiry, objectively documented status only (e.g., "no license file
present as of [DATE]") with no interpretation. If any statement above is
inaccurate, please correct it and we will amend immediately.

This request is for factual clarification only and is not legal advice or an
opinion on your licensing. We are happy to keep any portion of your response
confidential if marked as such.

With thanks for your time,
Cherry Yan — SunoPull Research
support@sunopull.com · https://sunopull.com/about · ORCID 0009-0009-9104-2751

---

## Open items in this audit round (status: `Pending Upstream Clarification`)

| # | Upstream | Question focus | Slot to fill |
| :-- | :--- | :--- | :--- |
| 1 | TimeDomain / ACE-Music (ACE Music v1 Flash) | Hosted-service clause scope for post-processing products; revenue-notification mechanics | §4.3 + §[revenue clause] |
| 2 | ShawnPi233 (HQ-SVC) | License intended for repo/weights; whether one will be added | No `LICENSE` present |
| 3 | Stability AI (Stable Audio Open) | Public availability of community-license text for unauthenticated archival | Gated `LICENSE.txt` |
| 4 | ASLP-lab (DiffRhythm) | Applicable terms of the `other`-tagged VAE component release | HF tag `other` |
| 5 | JusperLee (Apollo) | *Closed 2026-12-27 — verified first-hand via HF `JusperLee/Apollo` (`c68bd80fdd9c`, `cc-by-sa-4.0`, `pytorch_model.bin` LFS SHA-256 `99d9af7f…15e8d76`); inquiry no longer needed* | Closed (Verified) |

*Sequence rule: inquiry letters out first; publication reflects written
clarifications or the objectively documented pre-inquiry state after a
reasonable disclosure window.*
