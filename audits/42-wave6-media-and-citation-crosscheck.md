# 42 — Wave-6 Media, OCR, and Citation Cross-Check

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 6 — media and bibliographic residual)  
**Audit date:** 2026-12-25. **Scope:** mediacompleteness for the 41 paper-adjacent clusters; re-verification of the two unresolved bibliographic records; consistency of OCR content with the existing register.  
**Evidence labels:** `[OBSERVED]` retrieved image/OCR or primary page; `[DERIVED]` independent check; `[UNVERIFIED]` inaccessible.

---

## 1. Bottom line

- **66 images from all 41 paper-adjacent mirror clusters were retrieved via the public Bluesky API and OCRed with Tesseract.** All 66 requests succeeded and produced readable text or an identifiable image. This closes the paper-adjacent media gap left in audits 20/30/37.
- **No new artifact-level finding** emerged from the OCR. The 19 Dec 2025 images contain the previously audited Consa paper page, the AI “trapdoor/private-key” conversation, and the Mathematica output confirming α ≈ 0.0074108; the 21 Dec images contain the derivation and the `8/e^7` numerator/Mathematica output.
- **Two unresolved reference records were re-verified:** `[21]`’s real SEP entry is *Philosophical Issues in Quantum Theory* by **Wayne Myrvold** (2016; substantive revision 2022), not a Wüthrich entry; `[77]`’s closest matching paper is Khrennikov, *Found. Phys. Lett.* **19**(4):299–319 (2006), DOI `10.1007/s10702-006-0796-9`, not a 2010 *Found. Phys.* 40:532–563 record. These confirm existing citation findings (`C-03`; `04-F-04/F-05`) and supply exact replacement metadata.
- **Media limits:** the X root video (`2001331712631214080`) and non-paper media outside the 41 paper-adjacent clusters remain untranscribed; the 66 images were not manually viewed, only OCRed.

---

## 2. Media retrieval and OCR

**Method:** For each of the 230 rkeys in audit 20 Appendix B, fetched public `app.bsky.feed.getPosts` views on 2026-12-25; extracted every `app.bsky.embed.images` full-size URL; downloaded 66 images; ran `tesseract <file> stdout --psm 6`. All files were readable image assets (WebP/JPEG) and produced usable OCR.

**Clusters yielding images and OCR:**

| Cluster / representative rkey | Images | OCR content (summary) |
|---|---:|---|
| `3m5vysqv3nt2p` | 1 | Italian press clipping on Olinto De Pretto/E=mc² priority; already covered in `17-MP`/audit 20. |
| `3macrluknsq2n` | 1 | Schwinger biography quote; personal/history, no new finding. |
| `3macuyb56ys27` (19 Dec thread) | 17 | Consa page; AI “trapdoor” strategy; draft review; “Schwinger limit”; “weapons gradient”; Mathematica solution α ≈ 0.0074108; already covered by audits 20/30/37. |
| `3mahubhb2oc27` | 3 | Handwritten derivation screenshots for E=ℏω and Schrödinger equation; covered by paper claims/audit 05. |
| `3mahubq7ios27` | 1 | ChatGPT transcription of the derivation; no new claim. |
| `3mahxioiw4c2u` | 1 | Quote from chemistry/QED foundations; already covered under many-body claim. |
| `3mahxj5m4ys2u` | 4 | AI/chemistry exchange images; covered by audit 20/29. |
| `3mahxmbn7l22u` | 1 | AI screenshot about textbook history; covered by `W4-PUB-06`/claims. |
| `3mahxz7cv222p` | 7 | Fock 1926 paper scans and OCR; supports paper's Fock citation; no new finding. |
| `3mahzh...` / `3mahyi...` / `3mahz...` | 8 | AI conversation and Mathematica `Solve` images; `α≈0.0074108`; consistent with audit 35/37. |
| `3mahzkpsjnc2e` | 1 | AI “almost zero” screenshot; already covered. |
| `3makdpjc3lk2w` etc. | 4 | Mathematica/Nb images for `8/e^7` and implicit α; output 137.079; already covered. |
| `3makfbtv2ns2c`, `3makfbxe4ek2c`, `3makfbzw6dt2c` | 5 | `8/e^7` numerical images; covered by C-09/C-22. |
| `3makfgckyz32c`, `3makfjp2ltd2c`, `3makfoqzr5t2c` | 3 | AI/tweet images; no new quantitative claim. |
| `3makhfjjtnv2c`, `3makhoxn74v2c`, `3makjnybvyw2c` | 5 | Schwinger video stills/screenshots; no new claim. |
| `3mbexzh6j4k2r` | 1 | Paper announcement graphic; no new claim. |
| `3mcgrt7rwtn25` | 1 | Popular article screenshot (“Some Version of You Always Beats Death”); no new technical claim. |
| `3mfrh7rwx4l2q` | 1 | Blank/white image; no claim. |

**Cross-check of OCR against existing findings:**
- The 19 Dec image `015-3macv2aeack27` records the AI review's own list of steps/potential problems; `019-3macv2pdyts27` explicitly says “if this derivation is correct” and “Finish the Noether derivation. Close the system. Then publish.” This supports the prior finding that the AI review was conditional/draft feedback, not an independent verification (`INV-06`).
- Image `042-3mahzkv25vk2e` / `043-3mahzkwtfwk2e` shows Mathematica solving the implicit fine-structure equation and outputs \(\alpha\approx0.0074108\), consistent with the audit-35 derived root (0.0074104–0.0074108) and refuting the “1.2%” public framing as a root error (1.55%).
- Image `046-3mahzlklu7k2e` calls the result “within 1%” and “experimentally” close; this is the same overclaiming already captured by `D-01`/`A-38`/`W4-PUB-03`.
- The Fock 1926 scans confirm the paper’s reference to five-dimensional Laplace formulation; no misquotation found.

No new finding is assigned from OCR.

---

## 3. Bibliographic resolution of the two “no-record” references

### 3.1 `[21]` — SEP entry author/title corrected

**Printed entry:** “Christian Wuthrich. Quantum theory: Philosophical issues. Stanford Encyclopedia of Philosophy (Fall 2022 edition), 2022. Accessed 2025-12-21.”  
**Retrieved SEP entry:** *Philosophical Issues in Quantum Theory*, by **Wayne Myrvold**, first published 2016; substantive revision 23 March 2022 (`https://plato.stanford.edu/entries/qt-issues/`).  
**Assessment:** `[OBSERVED]` no Wüthrich entry with that title exists; the paper’s `[21]` combines a non-existent author/title with the real SEP topic. This confirms `04-F-05` / `C-03`.  
**Correction:** Cite Myrvold (2022) or another genuinely relevant interpretation source; do not use `[21]` as printed.

### 3.2 `[77]` — Khrennikov PCSFT record corrected

**Printed entry:** “Andrei Khrennikov. Prequantum classical statistical field theory: Complex representation, Hamilton-Jacobi dynamics and spin. Foundations of Physics, 40:532–563, 2010.”  
**Retrieved record:** the matching article is *Prequantum Classical Statistical Field Theory: Complex Representation, Hamilton–Schrödinger Equation, and Interpretation of Stationary States*, *Foundations of Physics Letters* **19**(4):299–319 (2006), DOI `10.1007/s10702-006-0796-9`. A different 2010 *Found. Phys.* paper by Khrennikov is *Description of Composite Quantum Systems by Means of Classical Random Fields*, 40(8):1051–1064.  
**Assessment:** `[OBSERVED]` the exact printed 2010 volume/pages do not correspond; the 2006 FPL paper is the real closest match. This confirms `04-F-04` / `C-03`.  
**Correction:** Replace with the 2006 FPL paper and/or the correct 2010 Found. Phys. paper; retain `[78]` for *Beyond Quantum*, which is an edited volume.

---

## 4. Remaining media and reference limits

- Images outside the 41 paper-adjacent clusters (other 9/11, war, politics, etc.) were not OCRed.
- The X root video (`2001331712631214080`, 957.962 s) remains untranscribed; the 17 Dec images are not available as stills through the existing X capture.
- `[76]` Marshall & Santos (1988) remains closed-access; content remains `[UNVERIFIED]`.
- No new source defects were found; the citation findings of audit 04/15 stand.
