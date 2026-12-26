# 44 — Wave-8 Source Closure and Inner-Consistency Check

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 8 — final source-resolution pass)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo 18109461; 104 pp.); the 4,199-row permissioned Bluesky mirror; public X captures.  
**Scope:** close the remaining media/source gaps identifiable from accessible material, run a numerical cross-reference consistency pass, and update the open-gap ledger.  
**Evidence labels:** `[OBSERVED]` retrieved source or direct inspection; `[DERIVED]` independent check; `[UNVERIFIED]` inaccessible.

---

## 1. Bottom line

- **`G-04` resolved:** Figure 5 is a rescaled crop of the NOIRLab/NSO Kitt Peak FTS solar spectrum image (`noao-sun.jpg`, N.A. Sharp, NOAO/NSO/Kitt Peak FTS/AURA/NSF). The paper supplies no attribution; this clarifies the existing finding `13-FT-05` but does not change its severity or register count.
- **`G-05` resolved:** the 958-second X root video is a third-party **Arvin Ash** explainer of the fine-structure constant, not an author recording or derivation. Its narration says α “cannot currently be predicted directly from any theory” and is one of “the parameters that is inserted by hand into the standard model.” The video is contextual, not evidence for the author’s claims. No new finding.
- **Cross-reference consistency:** no bracketed citation above `[82]` and no equation reference above Eq. (236) occurs in the paper text; this is consistent with the 82-reference and 256-equation inventories. No broken numeric cross-reference was found.
- **No new Critical/Major/Medium/Minor finding.** Register remains **355 active rows = 16 Critical / 78 Major / 138 Medium / 123 Minor**.

---

## 2. Figure 5 exact source

The paper’s Figure 5 (p. 68) is a horizontal full-visible spectrum composed of stacked coloured bands, with black Fraunhofer lines. The NOIRLab image **High resolution solar spectrum** is a 8192 × 5464 image with the same band structure, colour order, and line pattern:

- Source page: <https://noirlab.edu/public/images/noao-sun/>
- Image: <https://storage.noirlab.edu/media/archives/images/large/noao-sun.jpg>
- Credit on source page: **N.A.Sharp, NOAO/NSO/Kitt Peak FTS/AURA/NSF**

Comparing the rendered Figure 5 with the NOIRLab image shows an exact visual match after scaling/cropping. The paper gives no credit or licence. This confirms the existing finding **`13-FT-05`** (unlabelled and unsourced Figure 5) and resolves `G-04` at the provenance level; it adds no duplicate row.

---

## 3. X root video identification

The public X capture (`sources/x-2001336739877830780-fxtwitter.json`) exposes a 958.0 s MP4. A local Whisper transcription of the audio identifies it as **Arvin Ash, “The Mystery of the Fine-Structure Constant”** (sponsored by Brilliant), not author narration. The transcript includes:

> “The complex physics behind the constant...”
> “...its value cannot currently be predicted directly from any theory. It's one of those fundamental constants we simply have to measure experimentally...”
> “...the parameters that is inserted by hand into the standard model...”

The X root text introduces it with “What is the fine structure constant? Watch the video below and you'll find out”; it is an embedded explainer, not a proof of the root’s derivation. The video’s own claims about α are third-party educational content and are outside the paper’s claim register. This closes `G-05`; no new row.

A short note and key excerpts are stored in [`sources/x-root-video-note.md`](../sources/x-root-video-note.md).

---

## 4. Inner consistency scan

A text scan of `sources/zenodo-18109461-layout.txt` finds:

- bracket citation references: maximum index **82**, no out-of-range reference;
- equation references of the form “Eq. (N)”: maximum **236**, all within the 1–256 range;
- no textual reference to a non-existent citation or equation number;
- the 82-reference and 256-equation inventories remain consistent with `sources/zenodo-18109461-layout.txt` and [`EQUATION_CROSSWALK.md`](../EQUATION_CROSSWALK.md).

This does not re-open or alter any prior finding.

---

## 5. Remaining resolved/unresolved ledger

- **Resolved:** Figure 5 provenance (`G-04`); X root video content (`G-05`).
- **Still unresolved:** `[76]` Marshall & Santos full text (`G-01`); dimension-6 7/4/3 list/code (`G-02`, with `W7-OP-01`); Figure 4 exact scan citation (`G-03`); 3.6%-mass formula (`G-06`); full X timeline (`G-07`); absent soliton/nonlocal kernel (`G-08`); “one part in \(10^{18}\)” mass constancy (`G-09`); secondary historical sources (`G-10`); deleted material (`G-11`).
- **No new findings.**

**Verdict:** **NO-GO unchanged.**
