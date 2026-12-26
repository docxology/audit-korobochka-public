# 13 — Figures, Tables, Captions, Cross-References, PDF Structure, and Typography Audit

**Audit ID:** `audit-korobochka-2026-12-24` / `13-figures-tables-typography`
**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo record [18109461](https://zenodo.org/records/18109461), DOI `10.5281/zenodo.18109461`, 104-page PDF, 31 Dec 2025, marked `[DRAFT]`).
**Local evidence:** `sources/zenodo-18109461-draft.pdf` (MD5 `83816c73a6d4a33c58db719926e247f1`, matches the Zenodo file entry), `sources/zenodo-18109461-layout.txt`, `sources/zenodo-18109461-metadata.json`.
**Scope:** every figure, table, caption, boxed/display item, figure/table/equation/section cross-reference, numbering, pagination, TOC/bookmark accuracy, PDF document metadata, title page, footnotes, reference-list formatting, and typographical/formatting defects visible in the 104-page PDF.
**Evidence labels:** `[OBSERVED]` directly inspected or quoted; `[DERIVED]` independent calculation/measurement; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` could not be verified independently.
**Tools used:** `pdftotext -layout`, `pdftoppm` (110–300 dpi), `pdftocairo -svg`, PyMuPDF 2.3 (`get_drawings`, `get_text`, `get_toc`, `metadata`), `pdfimages -list`, `pdffonts`, `qpdf --json/--check`, `md5`, Python 3 numerical checks, YouTube oEmbed, web searches for two epigraph attributions.
**Companion reports consulted to avoid duplication:** `00`–`08` (first wave), `14-history-factual-claims`, `15-citation-gap-audit`, `16-second-pass-gap-hunter`, `22-report-consistency-audit`, `24-provenance-metadata`.

---

## 0. Bottom line

1. **Inventory is complete and figure/table numbering is sound.** The paper has **8 numbered figures (Figures 1–8)**, **2 numbered tables (Tables 1–2)**, **one uncaptioned/unnumbered image** on p. 66, **28 boxed numbered equations**, **2 inline boxed expressions**, **2 epigraphs**, **4 block quotations**, bulleted lists on seven pages (pp. 16, 39, 42–43, 78, 88, 93), and a dedication/acknowledgment block. Figures 1–8 and Tables 1–2 are numbered without gaps or duplicates; every figure number is reached from the text, and Table 1 is cited, but **Table 2 is never cited by number**. All 23 explicit "equation (N)" references resolve to existing numbered equations (Eqs. 1–256 are gapless and monotonic).
2. **Two High-severity defects.** (i) **FT-01:** §11.3 "Flux Closure" is published as an explicitly unfinished bracketed placeholder ("*…will be added next year*") and contains an unrelated, uncaptioned, unnumbered, uncredited anime-style meme image. (ii) **FT-03:** Figure 3's vertical axis is mislabelled/scaled by **18 orders of magnitude** (plotted numbers are the spectral-energy-density formula in J m⁻⁴ multiplied by 10⁶ while labelled kJ m⁻³ nm⁻¹), and the text, caption, and figure disagree on whether the plotted quantity is spectral radiance or spectral energy density.
3. **Figure provenance is weak.** Figures 1, 4, 5 and 7 are third-party images; no caption or reference supplies a credit, source or licence for any of them. Only Figure 7 has any attribution at all — a bare YouTube URL in footnote 55; oEmbed identifies the video as **"Laminar Flow" by UNM Physics and Astronomy** (`@catwebster`). Figures 4 and 5 additionally lack axis/scale information (FT-02, FT-04, FT-05).
4. **Figure 6's geometry is actually correct, but its axis is mislabelled by omission.** The vector figure is drawn uniformly in **wavenumber**, with ticks at quarter points (384, 428, 484, 557, 656 nm) and lines at the correct Balmer wavelengths (383.5 … 656.3 nm); because the axis carries no title or reciprocal-wavelength indication, the tick values are easily misread as the wavelengths of the \(n\)-labelled lines. The caption also incorrectly says "other single-electron elements" (FT-06; refines first-wave F-08).
5. **TOC and bookmarks end at §12 (p. 88).** Appendices A–C (pp. 91–98), the Epilogue (p. 99), the References (pp. 100–104) and Appendix C's three unnumbered subsections (pp. 94, 95, 97) are absent from both the printed Contents and the PDF outline; the bookmark for §11.7.7 has lost the ω in "ω0". All 68 entries that *are* listed have correct page numbers (FT-13).
6. **PDF-level metadata is empty.** `/Info` is absent, there is no XMP stream, no `/Lang`, no page labels, no tagging, and one structural warning (duplicated `/Group` in embedded `planck.pdf`); several Type-3 fonts lack Unicode maps (FT-14). Most of the missing `/Info`/XMP and record-level metadata findings are already covered by `24-provenance-metadata` PROV-09/PROV-10; the PDF-specific additions are listed in FT-14 and FT-13.
7. **Tables:** Table 1's numbers reproduce correctly (derived \(f_0\) = 122.146, 128.245, 120.796 EHz; mean 123.729; sample SD 3.9685 EHz vs printed \(123.7\pm3.9\)); Table 2's \(f_0=123.559\) EHz equals \(m_e c^2/h=123.558997\) EHz. But Table 1's "Experiment" column contains reference numbers, it omits the computed \(f_0\) values the text points to, its uncertainties are incomplete, and the Tl-208 row is kinematically impossible for a single 180° Compton scatter (**FT-11, FT-12, FT-19**; the last overlaps `16 GAP-15`/`07 N5`).
8. **Low-level typography** is otherwise clean for a 104-page manuscript: no missing figure/table numbers, no unresolved `??` references, all footnotes 1–70 present and sequential, page numbers 1–104 correct. Remaining defects are itemized in **FT-15–FT-21** (reference formatting, reference-document anomalies, duplicate word, spelling inconsistencies, boxed-inline math, layout).

---

## 1. Method and verification

- **Page-by-page text:** `pdftotext -layout` and per-page slicing; all 104 printed page numbers match the PDF page index (verified programmatically: every page's last non-empty line equals its PDF page number).
- **Visual inspection:** pages 1, 16, 19, 28, 32, 58, 63, 66, 68, 73, 79, 82, 83, 85, 93, 94 rendered at 100–300 dpi and inspected; Figures 1–8 and both tables inspected at their native resolution where rasterized.
- **Figure 3 pixel measurement:** page 58 rendered at 300 dpi (2480×3508 px); plot frame, gridlines and curve peaks measured programmatically. Axis calibration: x=0 tick at 670.5 px, 500 nm gridline at 1001 px (0.662 px nm⁻¹); y=0 at bottom frame 2698 px, dashed gridlines 188 px per \(2\times10^{11}\). Peak extraction by colour class (green/yellow/red/dark-red).
- **Figure 6 vector geometry:** `pdftocairo -svg` page 68; bar, seven coloured line paths and five tick paths extracted with their coordinates (`source-44` group).
- **PDF structure:** `qpdf --json`, `qpdf --check`, `pdffonts`, `pdfimages -list`, PyMuPDF `doc.metadata`, `doc.get_toc()`, `get_drawings()` (boxed-equation detection), `get_page_labels()`.
- **Independent numerics (Python):** Planck \(u_\lambda\) and Wien peak; Rydberg/Balmer wavelengths; Compton shift/inverse and kinematic bound; CODATA \(m_e c^2/h\); mean/sample SD.
- **External checks (limited):** YouTube oEmbed for `p08_KlTKP50`; web search (secondary sources) for the Feynman and Schwinger epigraphs. No reverse-image search was possible; image-source attributions below are labelled `[INFERENCE]`/`[UNVERIFIED]` unless directly observed.

---

## 2. Complete figure and table inventory

### 2.1 Figures

| # | Page | Form / resolution (pdfimages/PyMuPDF) | Content as printed | In-text callout | Origin & credit status | Independent verification |
|---|---|---|---|---|---|---|
| **1** | 19 | Two rasters: **787×924** (314 ppi, JPEG, left) and **326×320** (130 ppi, Flate, right) | Left: blue false-colour BEC vortex-lattice image with "100 µm" scale bar. Right: isometric line drawing of a regular 3×4 array of helical flux lines with upward **B** arrow | p. 19: "a photograph of such a phenomenon together with an illustration appears in figure 1" | Third-party images; **no credit, source or licence** for either panel | Visual only; left scale bar as printed; no provenance |
| **2** | 28 | Vector Form XObject `worldtube.pdf` (Illustrator metadata per `24` §2.2) | Worldtube schematic with five clock dials at top (\(\theta(x,T)\)), five at bottom (\(\theta(x,0)\)), grey \(\rho(x,0)\) block, top \(\rho(x,T)\) distribution, central curve labelled \(\theta(x,t)=0\), x and t arrows | p. 27 "appears schematically in figure 2"; p. 33 "Returning to figure 2" | Appears author-made; no credit needed | Diagram conventions defective (FT-09); caption identified with constant-phase front — see `16 GAP-10` |
| **3** | 58 | Vector Form XObject `planck.pdf` (Mathematica metadata per `24` §2.2) | Five Planck curves, 3500–5500 K, y-axis "Spectral Energy Density (kJ/m³·nm)", x-axis "Wavelength (nm)", plot title "Black-Body Radiation Spectra" | p. 58: "That trend appears in fig. 3." | Author-generated; no credit needed | Curve shapes & Wien peaks correct; **axis units wrong by 10¹⁸** (FT-03); x-range extends below 0 |
| **4** | 63 | Raster **572×757** (228 ppi, Flate) | Scan of a hand-lettered Dutch resistance–temperature plot: y ticks "0,15 Ω … 0,00", x ticks "4,00 … 4,40", annotations "10⁻⁵ Ω" and cursive "Hg" | p. 62: "A scan of the original result is included in this section in figure 4" | Third-party historical scan; **no source citation or credit** (likely Kamerlingh Onnes 1911 Leiden plot [`INFERENCE`]) | Caption values compatible with trace; axes lack labels/units (FT-04) |
| **5** | 68 | Raster **1536×1024** (279 ppi, JPEG) | Multi-strip colour spectrum montage, red at top to violet at bottom, dark vertical absorption features; no axis, ticks, labels or scale | p. 67: "observable in figure 5" | Third-party image; **no credit/source**; visually resembles the NOAO/Kitt Peak FTS solar atlas (N.A. Sharp) [`INFERENCE`, `UNVERIFIED`] | Cannot verify "Fraunhofer" wavelengths (no scale) (FT-05) |
| **6** | 68 | Vector Form XObject `balmer-spectrum.pdf` (Illustrator metadata per `24` §2.2) | Black bar with seven coloured emission lines and labels n=9 … n=3; tick values 384, 428, 484, 557, 656 nm; no axis title | p. 69: "spectra like the one in figure 6" | Author-generated | Line **positions correct** in 1/λ; ticks are quarter-point wavelengths, not Balmer lines; caption error (FT-06) |
| **7** | 73 | Raster **1457×363** (232 ppi, Flate) — three-panel composite | Three frames of a rotating-cylinder dye-reversibility demonstration: left dye droplets, centre dye band, right re-formed blobs | p. 73: "included in figure 7.⁵⁵" | **Third-party YouTube screenshots**; only credit is fn 55 URL; oEmbed: "Laminar Flow", author "UNM Physics and Astronomy" (`https://www.youtube.com/@catwebster`) | Sequence plausible; caption overstates "thoroughly mixed" (FT-07) |
| **8** | 79 | Vector Form XObject `compton-scattering.pdf` (Illustrator metadata per `24` §2.2) | Schematic: Molybdenum K-alpha tube → slit/ωγ → carbon target → θ → calcite Bragg deflector → ω′γ → "Ionisation Chamber"; two unlabelled slanted bars on scattered beam | p. 78: "carefully illustrated in fig. 8" | Appears author-made | Labels/terminology defects (FT-10) |

**Unnumbered, uncaptioned image (not a figure in the numbering):** page **66**, §11.3, **512×574** raster (186 ppi): an anime-style meme/fan-art image with a speech balloon "Cryogenics? I happen to be an expert on this subject." and a note reading "To boss / letter of resignation / best / Cirno". No caption, no number, no in-text reference, no credit (FT-01).

### 2.2 Tables

| # | Page | Form | Contents | In-text callout | Source status | Numeric verification |
|---|---|---|---|---|---|---|
| **1** | 85 | 3 data rows + header; rules above/below header and below table; caption above | columns `Source \| f (EHz) \| f′ (EHz) \| θ (°) \| Experiment`; rows Cs-137 160.07 / 69.28 ±0.5 / 90 ±5 / [71]; Cs-137 160.07 / 55.73 ±0.4 / 120 ±5 / [71]; Tl-208 632.06 / 55.13 / 180 / [72] | p. 85: "See table 1 for the computed values" (lowercase) | [71] Campion 2020 student lab report (Cs-137 rows independently reproduced by `15 CIT2-04`); [72] Knoll textbook. Sampled from three rows of a larger dataset | derived f0 122.146 / 128.245 / 120.796 EHz (matches text 122.1 / 128.2 / 120.8); mean 123.729; sample SD 3.9685. **Row 3 violates the 180° kinematic bound** (FT-19) |
| **2** | 85 | 4 rows + header; caption above | `Constant \| Value \| Unit`: c = 299 792 458 m s⁻¹; ℏ = 1.054 571 817…×10⁻³⁴ J s; mₑ = 9.109 383 7139(28)×10⁻³¹ kg; f0 = 123.559 EHz | **No "Table 2" callout anywhere in the text** | "CODATA 2022" named in caption but **no CODATA entry in the reference list**; no formula | \(m_ec^2/h=123.558997\) EHz → printed 123.559 correct; constants match CODATA 2022 |

### 2.3 Verbatim captions (for reference; see Appendix A for the exact strings)

Captions are printed **below** every figure and **above** every table (correct convention). All ten captions exist, are numbered sequentially, and end with a period except Table 2. Full verbatim text is given in Appendix A.

### 2.4 Boxed and other display items

**Numbered boxed equations (28 boxes; page and equation number).** Extracted from vector drawings:

- p. 23 — Eq. (14): \(\chi\equiv E_0/\omega_0\)
- p. 35 — Eq. (67): \(\Box\psi+\frac{m^2c^2}{\chi^2}\psi=\bigl(\partial_\mu\partial^\mu+\frac{m^2c^2}{\chi^2}\bigr)\psi=0\)
- p. 39 — Eq. (75): \(\Phi_{\mu\nu}=F_{\mu\nu}+\sum_i S_e[\psi_i]\)
- p. 48 — Eq. (104): \(J^\mu_M=\kappa(g_1 j^\mu+2g_2 A^\mu\rho+g_3\partial^\mu\rho)\)
- p. 49 — Eq. (111): \(j^\mu_N=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)\)
- p. 50 — Eq. (114): \(g_1\partial_\mu j^\mu=-\frac12 g_1^2\partial_\mu(A^\mu\rho)\)
- p. 51 — Eq. (117): \(g_3=0\)
- p. 51 — Eq. (121): \(g_2=\frac14 g_1^2,\ g_3=0\)
- p. 53 — Eq. (128): \(\partial_\mu\partial^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi-\frac{2qi}{\hbar}A^\mu\partial_\mu\psi-\frac{q^2}{\hbar^2}A_\mu A^\mu\psi-\frac{iq}{\hbar}\psi\partial_\mu A^\mu=0\)
- p. 53 — Eq. (134): \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\)
- p. 53 — Eq. (135): \(D_\mu\equiv\partial_\mu-\frac{i g_1}{2}A_\mu\)
- p. 56 — Eq. (155): \(-\frac{\hbar^2}{2m}\nabla^2\Psi+V\Psi=i\hbar\partial_t\Psi\)
- p. 60 — Eq. (165): \(E_n=nhf_0=nE_0\)
- p. 60 — Eq. (167): \(\chi=\frac{h}{2\pi}=\hbar\)
- p. 61 — Eq. (169): \(\nabla\cdot\mathbf E=\kappa\mu_0 g_1 c j^0+\kappa\mu_0\frac{g_1^2}{2}\phi|\psi|^2\)
- p. 62 — Eq. (175): \(\kappa g_1=\frac{q\chi}{mc^2\epsilon_0\mu_0}=\frac{q\chi}{m}\)
- p. 65 — Eq. (188): \(\kappa g_1^2=\frac{2q^2}{m}\)
- p. 65 — Eq. (189): two adjacent boxes — \(g_1=\frac{2q}{\chi}\) and \(\kappa=\frac{\chi^2}{2m}\) — sharing one equation number
- p. 66 — Eq. (193): \(\mathbf J_s=-\frac{n_s q^2}{m}\mathbf A\)
- p. 71 — Eq. (197): \(-\frac{\chi^2}{2m}\nabla^2\bar\Psi+\frac12 g_1\chi\phi\bar\Psi=E\bar\Psi\)
- p. 81 — Eq. (211): \(\Phi\equiv\phi_i-\phi_f=(\omega-\omega_0)t-\mathbf k\cdot\mathbf x\)
- p. 83 — Eq. (222): \(\omega_\gamma-\omega'_\gamma=\Omega\equiv\omega-\omega_0\)
- p. 83 — Eq. (224): \(\mathbf k'_\gamma=\mathbf k_\gamma-\mathbf k\)
- p. 83 — Eq. (225): \(\omega^2=\omega_0^2+c^2|\mathbf k|^2\)
- p. 83 — Eq. (226): \(\omega_\gamma=c|\mathbf k_\gamma|,\ \omega'_\gamma=c|\mathbf k'_\gamma|\)
- p. 84 — Eq. (232): \(\frac{1}{\omega'_\gamma}-\frac{1}{\omega_\gamma}=\frac{1}{\omega_0}(1-\cos\theta)\)
- p. 94 — Eq. (245): **partial box only** around \(\alpha=r_e/\bar\lambda_C\); the remaining chain "\(=e^2/(4\pi\epsilon_0\hbar c)=0.0072973525643(11)\)" extends outside the box

**Inline (running-text) boxes:** p. 32, `j^µ ≡ ρ·∂^µθ`; p. 82, `Ω ≡ ω − ω₀` (duplicated by boxed Eq. 222 on p. 83). See FT-21.

**Consistency checks on boxes:** the statement on p. 83 "With the last four boxed equations, the problem is now completely constrained" matches exactly four preceding boxes — (222), (224), (225), (226) — so the count is correct despite (223) being unboxed between them.

**Other display items:**

| Item | Page | Assessment |
|---|---|---|
| Schwinger epigraph: "If you can't join 'em, beat 'em" – Julian Schwinger | 4 | Genuine Schwinger motto (frontispiece of *Particles, Sources, and Fields*; verified via secondary sources); no reference given — recommend citing the book |
| Four block quotations: Feynman (1965) [3]; Weng Cho Chew (2019) [4]; Weinberg (1995) [5]; Garcia (1991) [6] | 7 | Each carries a citation number; no formatting defect; quotation fidelity not re-verified here (`[UNVERIFIED]`, outside scope) |
| Dirac epigraph: "All good theoretical physicists put this number [α] up on their wall and worry about it." – Paul Dirac | 93 | **Misattributed**: actually Richard P. Feynman, *QED* (1985), p. 129. Already covered by `15 CIT2-06` and `14 HC-81`; not re-filed |
| Bulleted lists (soliton categories; Lagrangian monomial lists; requirements for an ontological framework; three Compton electron models) | 16, 39, 42–43, 78, 88, 93 | Bullet glyphs present and consistent (7 pages); p. 16 has the "Peakons. which…" punctuation defect (FT-16). Bullet glyphs extract as `\x88` rather than a Unicode bullet (search/accessibility note) |
| Appendix C unnumbered subsection heads ("Timelike and Spacelike Self-Energies", "Dimensional Analysis and Ring Vortex Analogy", "On the Reported Universality of χ = ℏ") | 94, 95, 97 | Styled at the same 14.3 pt size as numbered subsections but unnumbered and absent from TOC/bookmarks (FT-13) |
| Appendix headings A, B, C; "Epilogue: …"; "References" | 91, 92, 93, 99, 100 | Present as 17.2 pt headings but absent from TOC/bookmarks (FT-13) |
| Dedication / acknowledgments block ("Dedicated to all those who supported me …") and sign-off "Yours forever, Korobochka" | 99 | No heading; indented block at page foot; no metadata/affiliation info (see `24 PROV-06`) |

---

## 3. Independent numerical verification

### 3.1 Figure 3 (Planck spectra, p. 58) — pixel measurement at 300 dpi

Calibration: x-axis 0 nm at 670.5 px, 0.662 px/nm (500/1000/1500 nm gridlines at 1001/1332/1662 px); y-axis 0 at 2698 px, 188 px per \(2\times10^{11}\).

| \(T\) | plotted peak λ | Wien \(\lambda_{\max}\) | plotted peak value | true \(u_{\lambda,\max}\) (J m⁻⁴) | plotted / true |
|---|---|---|---|---|---|
| 5500 K | 527.2 nm | 526.9 nm | \(8.63\times10^{11}\) | \(8.64\times10^{5}\) | \(1.00\times10^{6}\) |
| 5000 K | 580.3 nm | 579.6 nm | \(5.36\times10^{11}\) | \(5.365\times10^{5}\) | \(1.00\times10^{6}\) |
| 4500 K | 645.0 nm | 643.9 nm | \(3.17\times10^{11}\) | \(3.168\times10^{5}\) | \(1.00\times10^{6}\) |
| 4000 K | 726.3 nm | 724.4 nm | \(1.77\times10^{11}\) | \(1.758\times10^{5}\) | \(1.01\times10^{6}\) |
| 3500 K | not cleanly separable (legend/black) | 827.9 nm | (peak of curve \(\approx 9\times10^{10}\) by eye) | \(9.017\times10^{4}\) | \(\approx 1\times10^{6}\) |

- Where \(u_\lambda=\dfrac{8\pi hc}{\lambda^5(e^{hc/\lambda k_BT}-1)}\) in J m⁻⁴ and \(\lambda_{\max}=b/T\) with \(b=2.89777\times10^{-3}\) m K.
- The plotted numbers equal \(u_\lambda[\mathrm{J\,m^{-4}}]\times10^{6}\). Decoding: \(u_\lambda[\mathrm{J\,m^{-4}}]\times10^{-3}\) (J→kJ) \(\times10^{9}\) (m→nm **multiplied instead of divided**) \(=u_\lambda\times10^{6}\). The correct value per labelled unit is \(u_\lambda\times10^{-9}/10^3\): \(8.64\times10^{-7}\) kJ m⁻³ nm⁻¹ at 5500 K. **Net label error 10¹⁸.**
- The curve is the **volume energy density** \(u_\lambda\), not radiance; blackbody spectral radiance is \(B_\lambda=(c/4\pi)u_\lambda\) (W m⁻² sr⁻¹ m⁻¹). The p. 58 sentence calling the peak "spectral **radiance** (an expression of power per area per wavelength)" conflicts with both the axis and caption ("spectral energy density").
- Axis range: the frame extends from \(\approx-42\) nm to \(\approx2042\) nm; the plotted region includes unphysical negative wavelengths.

### 3.2 Figure 6 (Balmer bar, p. 68) — vector-coordinate measurement

Bar: x = 16.74 to 380.20 (figure-local pt; width 363.46). Coloured lines: 16.24, 28.30, 45.91, 73.03, 118.00, 200.80, 379.70 → fractional positions 0.000, 0.032, 0.080, 0.155, 0.279, 0.506, 0.998. Grey tick marks: 16.74, 107.61, 198.47, 289.34, 380.20 → 0, 0.25, 0.50, 0.75, 1.00.

Using hydrogen vacuum lines \(n=9\to2\): 383.54 nm (\(1/\lambda=26072.9\) cm⁻¹) and \(n=3\to2\): 656.28 nm (\(1/\lambda=15237.5\) cm⁻¹):

| fraction | line mapped (1/λ linear) | actual Balmer line |
|---|---|---|
| 0.000 (n=9) | 383.5 nm | 383.5 nm |
| 0.032 (n=8) | 388.7 nm | 388.9 nm |
| 0.080 (n=7) | 396.9 nm | 397.0 nm |
| 0.155 (n=6) | 410.1 nm | 410.2 nm |
| 0.279 (n=5) | 433.9 nm | 434.0 nm |
| 0.506 (n=4) | 485.7 nm | 486.1 nm |
| 0.998 (n=3) | 656.3 nm | 656.3 nm |

Tick fractions 0.25/0.50/0.75 on the same scale give **428.0 / 484.2 / 557.2 nm** — exactly the three intermediate labels printed (428, 484, 557 nm). So the tick numbers are internally correct *for a wavenumber-linear axis*, but **no Balmer line lies at those tick positions** (the nearest lines are 434.0, 486.1 nm), and the figure does not state that the scale is \(1/\lambda\). Pressing conclusion: the geometry is right; the presentation is misleading.

### 3.3 Table 1 and Table 2

- Derived per-row \(f_0=(1-\cos\theta)/(1/f'-1/f)\): **122.146, 128.245, 120.796 EHz**; text prints 122.1, 128.2, 120.8; mean **123.729**; sample SD **3.9685** (from unrounded rows) or 3.951 from rounded inputs; printed \(123.7\pm3.9\) EHz. (Overlaps `16 GAP-15`, `22 RC-03/04`.)
- Exact Compton prediction \(f'=f/[1+(hf/m_ec^2)(1-\cos\theta)]\), \(f_0=m_ec^2/h=123.558997\) EHz:
  - Row 1 (160.07, 90°): predicted **69.732** vs listed 69.28 (−0.65%; implies θ = 90.66°, within ±5°).
  - Row 2 (160.07, 120°): predicted **54.386** vs listed 55.73 (+2.47%; implies θ = 116.4°, within ±5°; angular sensitivity 0.362 EHz/deg).
  - Row 3 (632.06, 180°): predicted **56.279** vs listed 55.13 (−2.04%). For a single scatter at any angle, the minimum is \(f'_{\min}=56.279\) EHz; the listed value implies \(1-\cos\theta=2.0457\), i.e. **\(\cos\theta=-1.0457\), no real angle**. (FT-19)
- Table 2: \(m_ec^2/h = 8.187105788\times10^{-14}/6.62607015\times10^{-34}=1.235589965\times10^{20}\) Hz = **123.559 EHz**; printed correctly. c exact; ℏ and \(m_e\) match CODATA 2022.
- MeV→EHz conversions in Table 1 are consistent with \(E=hf\): 0.662 MeV → 160.07 EHz; 2.614 MeV → 632.06 EHz.

### 3.4 Figure 4 caption values

The caption's "approximately 0.125 Ω", "below 10⁻⁵ Ω" and "\(T_c\approx4.2\) K" match the scanned trace (upper points ≈0.125–0.13 Ω; dashed vertical drop at 4.19–4.20 K; hand annotation "10⁻⁵ Ω"). Because the axes carry no titles/units, these values are checkable only via the caption and the handwritten annotations.

---

## 4. Cross-reference, numbering, TOC, and page audit

### 4.1 Figure/table callout matrix

| Item | First callout (page, exact wording) | Item page | Status |
|---|---|---|---|
| Figure 1 | p. 19: "appears in figure 1" | 19 | OK |
| Figure 2 | p. 27: "appears schematically in figure 2"; p. 33: "Returning to figure 2" | 28 | OK (after callout) |
| Figure 3 | p. 58: "That trend appears in fig. 3." | 58 | OK; abbreviation "fig." inconsistent |
| Figure 4 | p. 62: "included in this section in figure 4" | 63 | OK (next page) |
| Figure 5 | p. 67: "observable in figure 5" | 68 | OK |
| Figure 6 | p. 69: "spectra like the one in figure 6" | 68 | OK (callout after figure) |
| Figure 7 | p. 73: "included in figure 7.⁵⁵" | 73 | OK; reads as "7.55" in linear text |
| Figure 8 | p. 78: "illustrated in fig. 8" | 79 | OK; abbreviation inconsistent |
| Table 1 | p. 85: "See table 1 for the computed values" | 85 | OK; lowercase; table lacks computed values |
| Table 2 | **none** | 85 | **No numbered callout** |

No figure is cross-referenced with a wrong number; no orphan figure; no duplicate figure/table numbers; no table/figure referenced but missing.

### 4.2 Equation numbering and references

- Extracted right-margin tags: **all numbers 1–256 present exactly once, monotonic** (Eqs. 99 and 106 have tags on multi-line displays and are easy to miss by text scan but exist).
- All 23 explicit references of the form "equation (N)" / "Eq. (N)" resolve to an existing N. Spot-content checks passed for (21)/(27)/(31)/(35)/(48)/(63)/(76)/(80)/(84)/(85)/(103)/(114)/(134)/(168)/(232)/(236).
- p. 94 cites "Wheeler-Feynman action (80)" → Eq. (80) on p. 40 is the Wheeler–Feynman action ✓.
- p. 66 "Rewriting (179) with these constants" → Eq. (179) exists on p. 64–65 ✓ (not re-derived here).
- p. 83 "last four boxed equations" = (222), (224), (225), (226) ✓.
- No unresolved `??`, `\ref`, `\cite` or placeholder text other than the explicit §11.3 bracket.

### 4.3 TOC and PDF outline vs body

- Printed Contents (pp. 1–3) parses to **68 entries** (12 sections + 56 subsections); PDF outline (`doc.get_toc()`) has the same **68 entries** and 12 top-level entries, ending at `Conclusion` p. 88.
- **All 68 listed page numbers match the body headings** (verified by locating each heading; only two needed normalization for line-wrapped text).
- **Omitted from both TOC and outline:** Appendix A (p. 91), Appendix B (p. 92), Appendix C (p. 93), Appendix C's three unnumbered subsections (pp. 94, 95, 97), Epilogue (p. 99), References (pp. 100–104). The final 14 pages have no navigation entries.
- **Bookmark text defect:** §11.7.7 bookmark reads `Measuring the Soliton Frequency 0` (ω lost) vs printed `Measuring the Soliton Frequency ω0`.
- No List of Figures/Tables.
- Headings present in body but unstyled as headings: none beyond the above.

### 4.4 Footnotes

- Footnotes **1–70 all present, sequential, no duplicates** (46, 55, 60 are URL/lowercase and were verified separately).
- Counts by page: e.g. fn 1–2 p. 4, fn 3 p. 5, fn 4 p. 6, fn 5 p. 8, fn 6–7 p. 9, fn 8 p. 12, fn 9 p. 16, fn 10 p. 17, fn 11 p. 19, … fn 45–46 p. 63, fn 54 p. 71, fn 55 p. 73, fn 60 p. 78, fn 61 p. 82, fn 62–63 p. 85, fn 64 p. 86, fn 65 p. 88, fn 66 p. 89, fn 67 p. 90, fn 68 p. 92, fn 69 p. 95, fn 70 p. 97.
- Content/anchor defects: fn 63 (p. 85) is attached to "CODATA 2022" but discusses data-selection variance; fn 62 (p. 85) discusses the Tl-208 decay chain but is anchored to the generic "two radioactive gamma ray sources" sentence; fn 55 (p. 73) is only a YouTube URL (FT-18, FT-02).

### 4.5 Page numbering and section-structure checks

- Printed page numbers 1–104 appear at the bottom of every page and match the PDF page index exactly. No unnumbered pages; no roman front matter.
- Sections 1–12 are numbered continuously; all subsection numbers in TOC are present in the body (5.1–5.5, 6.1–6.3, 8.1–8.3, 9.1–9.2, 10.1–10.6, 10.3.1–10.3.4, 11.1–11.7, 11.2.1–11.2.3, 11.4.1–11.4.8, 11.7.1–11.7.8). No section 5.6 exists.
- Appendices are lettered A–C; Epilogue and References unnumbered. Appendix C's internal headings are unnumbered (FT-13).

---

## 5. Itemized findings

**Summary table**

| ID | Severity | Topic | Status |
|---|---|---|---|
| FT-01 | High | §11.3 incomplete placeholder + uncaptioned meme image in published PDF | New (extends first-wave F-07) |
| FT-02 | Medium | Third-party figure credits/licences absent (Figs 1, 4, 5, 7; p. 66 image) | New |
| FT-03 | High | Fig. 3 axis units/scaling wrong by 10¹⁸; radiance vs energy density conflict | Extends first-wave F-12 |
| FT-04 | Medium | Fig. 4 scan lacks axis labels/units/source; conventions | New |
| FT-05 | Medium | Fig. 5 no wavelength scale/range/credit | New |
| FT-06 | Medium | Fig. 6 reciprocal-wavelength axis unlabelled; ticks ≠ Balmer lines; caption errors | Refines first-wave F-08 |
| FT-07 | Low | Fig. 7 caption overstates "thoroughly mixed"; panel framing | New |
| FT-08 | Low | Fig. 1 caption "partially ordered" belongs to left photo; right is schematic, 130 ppi | New |
| FT-09 | Low | Fig. 2 diagram conventions (t=0 row below axis, unlabelled central arrow/boundary, caption wording) and ρ labelled "charge density" vs body ρ = \|ψ\|² | New (concept in `16 GAP-10`) |
| FT-10 | Low | Fig. 8 unlabelled bars, calcite drawing, Ionisation/spectrograph inconsistencies | New |
| FT-11 | Medium | Table 1 column/header/provenance/precision presentation | New (data verified by `15 CIT2-04`) |
| FT-12 | Low | Table 2 source/formula/callout/caption style | New |
| FT-13 | Medium | TOC/outline omit Appendices, Epilogue, References, Appendix C subheads; bookmark loses ω | New |
| FT-14 | Medium | PDF metadata empty, no /Lang, page labels, tagging; Type-3 fonts; duplicated /Group | Extends `24 PROV-10` |
| FT-15 | Low | Reference-list formatting/spacing/capitalisation/incomplete entries | New (incomplete refs noted in `04`) |
| FT-16 | Low | Typographical/grammar/spelling defects | Partly known (`[28, α29]`) |
| FT-17 | Low | Ambiguous/unresolved cross-reference wording | New |
| FT-18 | Low | Footnote anchor/content mismatches (fn 62, 63, 55) | New |
| FT-19 | Medium | Table 1 Tl-208 row outside 180° single-scatter kinematics; missing uncertainty | Extends `07 N5`, `16 GAP-15` |
| FT-20 | Low | Float/blank-page layout defects (p. 68 etc.) | New |
| FT-21 | Low | Inline boxed math; partial box around Eq. (245); duplicate boxed identity | New |

---

### FT-01 [High] — §11.3 "Flux Closure" is published unfinished and contains an unrelated, uncaptioned, unnumbered, uncredited image

**Location:** p. 66 (§11.3, TOC p. 66); continuation p. 67; image xref 1144, rect (198.4, 506.9)–(396.8, 729.3), 512×574 px, 186 ppi.

**Evidence:**
- `[OBSERVED]` p. 66 after the heading "11.3 Flux Closure" the body is:
  > "[To be completed in the final revision of this paper. Here I will demonstrate how the spinless soliton creates the same "magnetic flux quantum" in superconductors due to"
  and p. 67 begins:
  > "phase coherence, but from the phase function only and because of its undefined nature when ρ = 0, much like a vortex integral, ∇θ · dl = 2πn. It was taken out from the paper to meet the deadline and will be added next year.]"
- `[OBSERVED]` Between the heading and the bracket sits a raster image with a speech balloon "Cryogenics? I happen to be an expert on this subject." and a note "To boss / letter of resignation / best / Cirno" (an anime-style fan-art/meme). It has **no caption, no figure number, no in-text reference, no credit or licence**.
- `[OBSERVED]` The paper is a published Zenodo v1 record (`status: published`, `is_last: true`, `publication_date: 2025-12-31`) with DOI 10.5281/zenodo.18109461. The bracket promises work for "next year" inside the published artifact.
- `[OBSERVED]` First-wave `03 F-07` already reports the absent flux-quantum derivation; the image, the "next year"/deadline wording, and the fact this is a published record are new.
- `[INFERENCE]` An unrelated decorative image in place of a requested derivation is not a figure of the paper and creates both a scholarly-completeness problem and a copyright/attribution problem.

**Correction:** Complete §11.3 (or remove the section and all claims depending on flux quantization); remove the meme image or, if retained, number it, caption it, credit its artist/source and explain its relevance; remove "[DRAFT]" and time-dependent unfinished notes from any published version; issue a corrected version with an erratum.

---

### FT-02 [Medium] — Third-party images have no credit, licence, or bibliographic source

**Location:** Figure 1 (p. 19), Figure 4 (p. 63), Figure 5 (p. 68), Figure 7 (p. 73), §11.3 image (p. 66).

**Evidence:**
- `[OBSERVED]` None of the captions carries a source, author, "reproduced from", or licence line; the reference list [1]–[82] contains no entry for any of these images or for Onnes's original plot, the BEC photograph, the solar atlas, or the UNM video.
- `[OBSERVED]` The only attribution anywhere is p. 73 footnote 55: `https://youtu.be/p08_KlTKP50`, with body text "screenshots from a popular demonstration".
- `[OBSERVED]` YouTube oEmbed for `p08_KlTKP50` returns `title: "Laminar Flow"`, `author_name: "UNM Physics and Astronomy"`, `author_url: "https://www.youtube.com/@catwebster"` (retrieved 2026-12-24). No channel credit, title, date, or permission statement appears in the paper.
- `[OBSERVED]` Figure 4 is a scan of a Dutch hand-lettered resistance–temperature plot with a cursive "Hg" and “10⁻⁵ Ω” annotation; the p. 62 text calls it "a scan of the original result" but gives no reference. `[INFERENCE]` it is the 1911 Kamerlingh Onnes Leiden demonstration plot; exact communication number `[UNVERIFIED]`.
- `[OBSERVED]` Figure 5's 1536×1024 JPEG is an unlabelled multi-strip colour solar-spectrum montage; `[INFERENCE]` it resembles the NOAO/Kitt Peak FTS atlas by N. A. Sharp (commonly reproduced as ~50 horizontal strips covering the visible range); no source, instrument, or licence is given `[UNVERIFIED]`.
- `[OBSERVED]` Figure 1's left panel (blue BEC vortex image with 100 µm bar) and right panel (flux-line-lattice line art) are unidentified; the right panel's 326×320 (130 ppi) resolution indicates a low-quality reproduction.

**Correction:** Add explicit credit lines and references for every third-party image (author, title, journal/report number, year, URL, licence/permission status); for Figure 7 include the video title/author/URL and a reuse statement; for Figure 4 cite the original Leiden publication; for Figure 5 identify the instrument/atlas and its licence; for Figure 1 identify both panels; obtain permission where required or replace with original diagrams.

---

### FT-03 [High] — Figure 3's vertical scale is wrong by 10¹⁸ and its quantity is inconsistent with the text

**Location:** p. 58, Figure 3 (`planck.pdf`); p. 58 body sentence; caption.

**Evidence:**
- `[OBSERVED]` axis label: **"Spectral Energy Density (kJ/m³·nm)"**; y ticks \(2,4,6,8\times10^{11}\); legend 5500 K, 5000 K, 4500 K, 4000 K, 3500 K; x-axis "Wavelength (nm)" 0–2000; plot title "Black-Body Radiation Spectra".
- `[OBSERVED]` caption: "Blackbody radiation spectra for temperatures ranging from 3500 K to 5500 K, showing spectral energy density as a function of wavelength."
- `[OBSERVED]` preceding text: "with peak spectral **radiance** (an expression of power per area per wavelength) at a wavelength that decreases as temperature increases. That trend appears in fig. 3."
- `[DERIVED]` pixel measurements (Section 3.1): peak \((λ,\text{value})\) = (527.2 nm, \(8.63\times10^{11}\)), (580.3, \(5.36\times10^{11}\)), (645.0, \(3.17\times10^{11}\)), (726.3, \(1.77\times10^{11}\)); Wien peaks 526.9, 579.6, 643.9, 724.4 nm. Curve shapes/peaks are correct.
- `[DERIVED]` the plotted formula is \(u_\lambda=8\pi hc/\lambda^5(e^{hc/\lambda kT}-1)\) in J m⁻⁴ (its peak values are \(8.64,5.365,3.168,1.758\times10^{5}\) J m⁻⁴). The plotted ordinates are \(u_\lambda\times10^{6}\), i.e. the code converted J→kJ (÷10³) and multiplied by 10⁹ nm/m instead of dividing. In the printed units (kJ m⁻³ nm⁻¹) the true peak is \(8.64\times10^{-7}\); the label/scale error is a factor **10¹⁸**.
- `[DERIVED]` the curve is **energy density**, not radiance (\(B_\lambda=(c/4\pi)u_\lambda\)); the text's "radiance" usage is inconsistent with both axis and caption.
- `[OBSERVED]` x-axis frame runs from about −42 nm to 2042 nm (auto-margins), showing an unphysical negative-wavelength region; the in-figure title duplicates the caption and uses "Black-Body" while §11.1/caption use "Blackbody".

**Correction:** regenerate with a correct, explicit ordinate: either \(u_\lambda\) [J m⁻⁴] (per metre) or spectral energy density per nm [J m⁻³ nm⁻¹ = 10⁻⁹ × u_λ] labelled "Spectral energy density, \(u_\lambda\) (J m⁻³ nm⁻¹)" — or plot \(B_\lambda\) in W m⁻² sr⁻¹ nm⁻¹ if radiance is intended; fix the text to match; clip the x-axis at 0; drop the redundant in-figure title; state the generating formula and constants. (`03 F-12` already flags the 18-order unit issue; this finding adds the exact scaling diagnosis, radiance conflict, negative-x and title issues.)

---

### FT-04 [Medium] — Figure 4 is a low-resolution scan with unlabelled axes, Dutch decimal commas, and no source citation

**Location:** p. 63, Figure 4 (572×757 raster, 228 ppi); called on p. 62.

**Evidence:**
- `[OBSERVED]` y tick labels `0,15 Ω`, `0,125`, `0,10`, `0,075`, `0,05`, `0,025`, `0,00`; x tick labels `4,00`, `4,10`, `4,20`, `4,30`, `4,40`; no axis titles, no "K" or "T" label; hand annotations `10⁻⁵ Ω` and a cursive mark readable as "Hg".
- `[OBSERVED]` caption uses decimal points and SI symbols ("approximately 0.125 Ω … below 10⁻⁵ Ω at the critical temperature \(T_c\approx4.2\) K") while the figure uses decimal commas and no temperature unit.
- `[OBSERVED]` no citation to Onnes's original publication anywhere in the article or references.
- `[DERIVED]` caption values are consistent with the plotted points (top points ≈0.125–0.13 Ω at 4.2–4.35 K; dashed drop at 4.19–4.20 K), so the caption is honest, but the axes alone are not self-explanatory.
- `[OBSERVED]` effective resolution 228 ppi; the handwritten labels are soft and partially illegible at print size.

**Correction:** add axis labels and units ("Temperature \(T\) (K)", "Resistance \(R\) (Ω)"); add a note that the original uses decimal commas or redraw with modern labels; cite the primary source (Kamerlingh Onnes, Leiden, 1911) as a numbered reference and state permission; re-scan at ≥600 ppi or redraw; keep the caption's conversions explicit.

---

### FT-05 [Medium] — Figure 5 has no wavelength axis, range, or provenance

**Location:** p. 68, Figure 5 (1536×1024 JPEG, 279 ppi); called on p. 67.

**Evidence:**
- `[OBSERVED]` the image contains only colour strips and dark absorption features; there are no tick marks, wavelength numbers, direction labels, instrument labels, or panel/order labels anywhere in the raster or caption ("Solar spectrum showing Fraunhofer absorption lines.").
- `[OBSERVED]` no source term or credit; references contain no solar-spectrum source.
- `[OBSERVED]` the image is a vertically stacked order montage (red top → violet bottom); without a wavelength map, a reader cannot check the identification of any Fraunhofer line or the spectral range.
- `[INFERENCE]` `[UNVERIFIED]` visual style is consistent with the widely reproduced NOAO/Kitt Peak Fourier-Transform Spectrometer visible solar atlas (N. A. Sharp), which is typically presented with annotation and credit; the reproduction here is unannotated.

**Correction:** provide a wavelength scale and per-strip range (or present a single linear-order annotated spectrum), state the observation source/instrument and licence, and describe what the strips are; if the source is the NOAO atlas, credit it accordingly.

---

### FT-06 [Medium] — Figure 6's wavelength axis is a disguised wavenumber scale; ticks do not label the Balmer lines; caption wording is wrong

**Location:** p. 68, Figure 6 (`balmer-spectrum.pdf`); p. 69 text; p. 67–68 caption.

**Evidence:**
- `[OBSERVED]` the black bar carries seven coloured lines labelled n=9 … n=3 and five tick labels "384 nm", "428 nm", "484 nm", "557 nm", "656 nm"; there is no axis title, no tick line labels, and no note that the spacing is in wavenumber.
- `[DERIVED]` (Section 3.2) line fractions are 0.000, 0.032, 0.080, 0.155, 0.279, 0.506, 0.998 — the correct Balmer positions on a \(1/\lambda\)-linear scale from 383.5 to 656.3 nm; the tick marks are at fractions 0, 0.25, 0.50, 0.75, 1.00 and equal wavelengths 384, 428.0, 484.2, 557.2, 656.3 nm. Hence **no line is at a labelled tick** (n=5 is 434.0 nm; n=4 is 486.1 nm).
- `[OBSERVED]` in visual layout, the "428 nm" label sits adjacent to the n=5 line region and "484 nm" near the n=4 line, inviting the misreading that these are line wavelengths; first-wave `03 F-08` read the labels that way ("428 and 557 nm are not Balmer labels"). This audit refines: the numbers are the correct quarter-point values for the hidden reciprocal-wavelength axis, but the presentation invites the same error.
- `[OBSERVED]` caption: "Hydrogen and other single-electron elements had a pattern to their emission lines. These are the n=2 Balmer series." There is only one single-electron *element* (hydrogen); He⁺, Li²⁺ etc. are hydrogen-like *ions*, which the body correctly calls "singly ionized helium, and doubly ionized lithium" (p. 67). The past tense "had" is also odd for a physical series.

**Correction:** label the axis "wavenumber (cm⁻¹)" (and/or add a linear-λ panel) and mark each line with its actual wavelength (383.5, 388.9, 397.0, 410.2, 434.0, 486.1, 656.3 nm) or place ticks at those lines; state the scale transformation in the caption; change caption to "Hydrogen and hydrogen-like ions" and present tense; consider showing the transition labels \(n\to2\).

---

### FT-07 [Low] — Figure 7's caption overstates the centre panel and hides panel differences

**Location:** p. 73, Figure 7 and caption; body p. 73; fn 55.

**Evidence:**
- `[OBSERVED]` caption: "Center: After several rotations of the inner cylinder, the dye appears thoroughly mixed." On inspection, the centre panel shows the dye collected in a horizontal band across the cylinder with clear fluid above and below — azimuthally spread, not "thoroughly mixed".
- `[OBSERVED]` caption: "Left: Colored dye droplets are injected into a viscous fluid (corn syrup) confined between two concentric cylinders." The left panel shows three already-suspended droplets and a hand at the top; no injection stream is visible.
- `[OBSERVED]` the three panels are crops of different framing/zoom: the right panel is a close-up of the dye blobs (white background, different framing) while the left and centre share one wider view; the caption says "Left/Center/Right" without noting the change of view.
- `[OBSERVED]` body text: "screenshots from a popular demonstration are included in figure 7" with footnote only "https://youtu.be/p08_KlTKP50" — no title/channel; see FT-02.

**Correction:** rewrite the centre description ("the dye is sheared into a uniform azimuthal band"), say "dye droplets suspended in" rather than "injected", note that the right panel is a closer view, and credit the demonstration (title/author/URL/date/permission).

---

### FT-08 [Low] — Figure 1's caption misdescribes the right panel and hides that it is a low-resolution schematic

**Location:** p. 19, Figure 1 and caption.

**Evidence:**
- `[OBSERVED]` caption: "Right: The vortices form a partially ordered structure of an Abrikosov-like lattice." The right panel is an isometric line drawing of an ideal regular 3×4 array of helical flux lines with a vertical **B** arrow — an ordered schematic of a flux-line/Abrikosov lattice, not a "partially ordered structure" observation. The "partially ordered" wording fits the left photograph, where the vortex positions are partly disordered.
- `[OBSERVED]` body text (p. 19) calls the pair "a photograph … together with an illustration", so the schematic nature is acknowledged in prose but not in the caption.
- `[OBSERVED]` image sizes: left 787×924 (314 ppi), right 326×320 (130 ppi); the schematic is visibly coarse compared with the photograph.
- `[OBSERVED]` no credits for either panel (FT-02).

**Correction:** caption: "Left: … (photograph; credit). Right: schematic of an Abrikosov-like flux-line lattice (illustration; credit)."; keep "partially ordered" for the photograph only; replace the right panel with a higher-resolution original drawing or credit the existing source.

---

### FT-09 [Low] — Figure 2's diagram conventions and caption wording

**Location:** p. 28, Figure 2 (`worldtube.pdf`).

**Evidence:**
- `[OBSERVED]` the row of five arrow-clocks labelled θ(x,0) is drawn **below** the horizontal x-axis line, i.e. in the negative-t half-plane, even though it is labelled t=0; the grey ρ(x,0) block is drawn just above the axis.
- `[OBSERVED]` there are two vertical arrows: an unlabelled long arrow from the x-axis through the worldtube to the top distribution, and a detached arrow labelled "t" at the right that does not share the origin. The caption explains neither.
- `[OBSERVED]` the grey wavy worldtube boundary has no legend/label and is not described in the caption.
- `[OBSERVED]` caption: "Worldtube of spacetime of a soliton…" (idiom: "worldtube in spacetime"); "synchronised" (British spelling; the paper predominantly uses US spelling: "analyze", "polarization", "modeling", "center"); caption "θ(x, 0)" vs figure "θ(x,0)".
- `[OBSERVED]` caption: "The gray block represents the **charge density** ρ(x, 0)." Elsewhere the paper explicitly reserves ρ for the wavefunction-normalised density: p. 9 fn 6: "The notation ρq distinguishes regular charge-weighted density from the wavefunction-normalized density encountered later"; p. 48 after Eq. (100): "Here a shorthand has been used to write |ψ|² = ρ". The figure's ρ is therefore a third use of the symbol (the caption calls it charge density, the body calls ρ=|ψ|²); at the very least the caption should say "density ρ(x,0)" or use ρ_q.
- `[OBSERVED]` the caption's identification of the constant-phase curve with "the connected particle"/"rest frame" is independently criticized in `16 GAP-10` (constant-phase surfaces move superluminally); not repeated here.

**Correction:** place the t=0 clocks on the t=0 line (above the x-axis or with a marked t=0 baseline), remove the duplicate vertical arrow or label both, label the worldtube boundary, and clarify in the caption what each arrow and curve is; fix "worldtube in spacetime"; harmonize spelling; call the grey quantity "density ρ(x,0)" or use ρ_q consistently with the body definitions.

---

### FT-10 [Low] — Figure 8 schematic has unlabelled elements, an ambiguous crystal drawing, and terminology inconsistencies

**Location:** p. 79, Figure 8 (`compton-scattering.pdf`); p. 78 text; caption.

**Evidence:**
- `[OBSERVED]` two thick parallel slanted bars cross the red scattered beam between the carbon target and the calcite; they are unlabelled and unmentioned in the caption (possibly a second collimator).
- `[OBSERVED]` "Calcite Bragg Deflector" is drawn as an open rectangular slab with the red ray entering a face and leaving another — visually a transmission geometry rather than a Bragg-reflecting crystal face; the caption says "acting as a spectrometer".
- `[OBSERVED]` figure label "Ionisation Chamber" (British) vs caption/body "ionization chamber" (American); p. 78 text calls the calcite "a spectrograph" whereas the caption calls it "a spectrometer".
- `[OBSERVED]` p. 78 states "The setup allowed Compton to vary two angles, one to set the scattering angle … and another to scan the Bragg deflector"; the caption mentions only "The scattering angle θ can be varied to measure the wavelength shift as a function of deflection."

**Correction:** label every drawn optical element (source, collimating slits, target, crystal, chamber), draw Bragg reflection at the crystal face, unify "spectrograph/spectrometer" and "ionization" spelling, and mention both variable angles in the caption.

---

### FT-11 [Medium] — Table 1 presentation: mislabelled column, missing computed values and uncertainties, ω vs f

**Location:** p. 85, Table 1 and surrounding text.

**Evidence:**
- `[OBSERVED]` header exactly: `Source | f (EHz) | f′ (EHz) | θ (°) | Experiment`; the "Experiment" cells are `[71]`, `[71]`, `[72]`.
- `[OBSERVED]` text: "See table 1 for the computed values; energies in the source (usually quoted in MeV) have been converted into frequencies." The table contains only input \(f,f',\theta\) and references; the computed values (122.1, 128.2, 120.8) appear only in the prose and Eq. (237).
- `[OBSERVED]` cells: "69.28 ±0.5", "90 ±5", "55.73 ±0.4", "120 ±5", "55.13", "180" — no uncertainty on either source \(f\) (160.07 / 632.06 EHz), none on row 3 \(f'\), none on row 3 θ; no space after ±; degrees sign present only in the header.
- `[OBSERVED]` caption says "used for ω0 extraction" but the columns are \(f\) in Hz (EHz), not angular frequency; p. 85 acknowledges "For convenience, Hertz is used rather than radial frequency".
- `[OBSERVED]` `15 CIT2-04` verifies the two Cs-137 rows against Campion's Table III (90°: 286.53±2.04 keV → 69.28 EHz; 120°: 230.49±1.51 keV → 55.73 EHz); row 3 is cited to Knoll's textbook without page/example, and the paper's wording "one by a physics student and the other by a professional nuclear engineer" describes the author of a textbook rather than an experiment with publicly available data.

**Correction:** rename the last column "Ref." (or "Source"); add a column "\(f_0\) (EHz)" for the derived values (122.1, 128.2, 120.8) or change "computed values" to "converted values"; add uncertainties and units for every entry, including \(f\) and row 3; state the \(E=hf\) conversion and the MeV energies used; title the table with \(f_0\) rather than \(\omega_0\) (or add \(2\pi\)); credit the Knoll table/page.

---

### FT-12 [Low] — Table 2: source not cited, formula/uncertainty missing, style inconsistencies, no callout

**Location:** p. 85, Table 2.

**Evidence:**
- `[OBSERVED]` caption exactly "Table 2: CODATA 2022 Recommended Values and Calculated f0" — no terminal period; Title Case, unlike the sentence-case Table 1 caption.
- `[OBSERVED]` rows: `c | 299 792 458 | m s−1`, `ℏ | 1.054 571 817 . . . × 10−34 | J s`, `me | 9.109 383 7139(28) × 10−31 | kg`, `f0 | 123.559 | EHz`.
- `[OBSERVED]` no reference entry for "CODATA 2022"; no formula showing \(f_0=m_ec^2/h\); no uncertainty on \(f_0\); ℏ is listed though the computation requires \(h=2\pi\hbar\).
- `[OBSERVED]` the table is introduced only by the preceding sentence ending "…derived from CODATA 2022:⁶³" (colon plus fn 63); "Table 2" is not cited by number anywhere.
- `[DERIVED]` values are correct: \(m_ec^2/h=123.5589965\) EHz, matching 123.559; constants match CODATA 2022.

**Correction:** add the CODATA 2022 reference (report/URL/DOI) and state \(f_0=m_ec^2/h=m_ec^2/(2\pi\hbar)\); list \(h\) or state its derivation from ℏ; give an uncertainty or explain rounding; add "Table 2" callout; normalize caption style and add the period.

---

### FT-13 [Medium] — TOC and PDF bookmarks omit Appendices, Epilogue, References, and Appendix C subheadings; bookmark loses ω

**Location:** Contents pp. 1–3; PDF outline; pp. 91–104.

**Evidence:**
- `[OBSERVED]` Contents ends "12 Conclusion 88"; there are no entries after it. `doc.get_toc()` has **68 entries**, 12 top-level, ending `[1, 'Conclusion', 88]`, so the outline likewise ends at §12.
- `[OBSERVED]` body headings after p. 88: "Appendix A: On the Non-Existence of Photons as Ontic Entities" (p. 91), "Appendix B: On Bell's Theorem and Nonlocality" (p. 92), "Appendix C: On the Origin of χ and α" (p. 93), unnumbered 14.3-pt heads "Timelike and Spacelike Self-Energies" (p. 94), "Dimensional Analysis and Ring Vortex Analogy" (p. 95), "On the Reported Universality of χ = ℏ" (p. 97), "Epilogue: On the Meaningless Classification of 'Classical' and 'Quantum'" (p. 99), "References" (p. 100).
- `[OBSERVED]` outline entry "Measuring the Soliton Frequency 0" vs printed TOC "Measuring the Soliton Frequency ω0" (the ω glyph was dropped in the bookmark).
- `[OBSERVED]` all 68 listed TOC page numbers match the body; so the defect is omission, not mispagination.
- `[OBSERVED]` no List of Figures/Tables.

**Correction:** add appendix/epilogue/reference entries and nested Appendix C subheadings to the TOC and outline (or number the C subsections and include them); fix the ω bookmark glyph; optionally add Lists of Figures/Tables; retain the verified page numbers.

---

### FT-14 [Medium] — PDF document metadata/structure defects (beyond `24 PROV-10`)

**Location:** whole PDF.

**Evidence:**
- `[OBSERVED]` PyMuPDF `doc.metadata` returns empty strings for format only: title `''`, author `''`, subject `''`, keywords `''`, creator `''`, producer `''`, creationDate `''`, modDate `''`. `pdfinfo` reports "Metadata Stream: no", "Tagged: no", "Custom Metadata: no"; `qpdf --json` docinfo `None`.
- `[OBSERVED]` catalog `/Lang` is null (no language tag); `get_page_labels()` is empty; page labels default to 1–104, which happens to match printed numbers.
- `[OBSERVED]` `qpdf --check`: "WARNING: zenodo-18109461-draft.pdf (object 994 0, offset 790627): dictionary has duplicated key /Group; last occurrence overrides earlier ones". Object 994 is the embedded `planck.pdf` Form XObject (Figure 3).
- `[OBSERVED]` `pdffonts`: four Type 3 fonts (`F59`, `F64`, `F102`, `F95`) are embedded but have no Unicode maps (uni `no`); the other embedded fonts have unicode maps except `LAJOUH+MyriadPro-Regular`, `ZMQFZA+MyriadPro-Regular` and `IBSJSC+ArialMT`, which are also reported `uni no`.
- `[OBSERVED]` `24 PROV-10` already reports the absent `/Info`, absent XMP, untagged status and generic `draft.pdf` name; `24 PROV-09` covers record-level metadata hygiene. This finding adds `/Lang`, page labels, Type-3/Unicode, the duplicated `/Group`, and the outline/bookmark issue (FT-13).

**Correction:** set `/Info` (Title, Author, Subject, Keywords, Creator, Producer, CreationDate) and XMP; set `/Lang (en)`; tag the document for accessibility; define page labels if front matter is added; regenerate `planck.pdf` without the duplicate `/Group`; embed text as Unicode-mapped fonts where feasible (or accept for math); keep the file name informative when republishing.

---

### FT-15 [Low] — Reference-list formatting, spacing, capitalisation, and completeness

**Location:** pp. 100–104; in-text citations.

**Evidence:**
- `[OBSERVED]` 82 entries, numbered 1–82, first-appearance order strictly 1…82; all cited; no missing numbers.
- `[OBSERVED]` no blank separator between [55] and [56] (p. 103: "…(1925)." immediately followed by "[56] Erwin Schrödinger…") nor between [62] and [63] (p. 103: "…June 1961." immediately followed by "[63] Paul Busch…"); all other entries have a blank line.
- `[OBSERVED]` title capitalisation has destroyed proper names/German nouns: [8] "Der experimentelle nachweis der richtungsquantelung im magnetfeld"; [35] "A search for the de broglie particle internal clock"; [36] "…the de broglie internal clock"; [39] "…nonlocal nonlinear kerr media"; [54] "Über quantentheoretische umdeutung kinematischer und mechanischer beziehungen"; [64] "…hamiltonian nonlinear wave equations".
- `[OBSERVED]` incomplete entries: [36] "arXiv, 2014." (no identifier); [42] "Foundations of ghost stability. 2024." (no journal/arXiv/DOI). `04-citation-integrity` already marked both as OK* (metadata incomplete).
- `[OBSERVED]` [21] "Christian Wuthrich" (missing ü); [41] "4th revised english edition" (lowercase "english"); [29] "viXra:2509.0080, September 2025" (viXra ID format vs arXiv style).
- `[OBSERVED]` citation-group order: [65, 12, 66] on p. 78 is non-ascending (the only non-ascending group; [12] was already established earlier).
- `[OBSERVED]` missing spaces before citation brackets: p. 13 "interpretations[20, 21]", "admits[18, 22]"; p. 17 "solutions[31]"; p. 44 "method[43]"; p. 45 "effect[44]"; p. 64 "well[48]"; p. 78 "phenomenon[67, 68, 69]".
- `[OBSERVED]` inconsistent identifier provision: most journal articles have no DOI; [4] lecture notes, [21]/[24] encyclopedia entries without URL, [43] Nobel lecture without pages/URL, [47] "English translation available at various sources." No DOIs anywhere in the list.

**Correction:** separate every entry with a blank line; protect proper nouns and German nouns in the .bib (`{Richtungsquantelung}`, `{de Broglie}`, `{Kerr}`, `{Hamiltonian}`, `{Umdeutung}`, `{Beziehungen}`); complete [36] and [42] (arXiv:1409.0888 and arXiv:2408.16832 per `04`); add diacritics; normalize citation spacing and ascending order; add DOIs/URLs and consistent access dates; standardize arXiv/viXra/encyclopedia/lecture-note formats.

---

### FT-16 [Low] — Typographical, spelling and grammar defects

**Location and evidence (all `[OBSERVED]`):**

| # | Page | Defect / exact text | Correction |
|---|---|---|---|
| a | 29 | "Continuity is maintained via **the the** same nonlinear forces" | delete duplicate "the" |
| b | 16 | "Peakons**. which** need discontinuous derivatives in the field …" | change period to comma/em dash |
| c | 85 | Eq. (237): "= 123.7 ± **3.9EHz**" | insert space: "3.9 EHz" |
| d | 85 (fn 63) | "**5-10EHz**" | "5–10 EHz" (en dash + spaces) |
| e | 73 | "included in figure **7.⁵⁵**" — the footnote superscript after the sentence period reads as decimal "7.55" in linear text | move footnote marker after the sentence/paragraph or use a non-numeric citation |
| f | 15 | "Oliver Consa **p** [28, **α29**]" — stray "p" and α-prefixed citation (first-wave `04` notes the α29 artifact; the stray "p" is new) | "Oliver Consa [28, 29]" |
| g | 27, 28, 79 | mixed US/UK spellings: "modelling" (p. 27), "synchronised" (Fig. 2 caption, p. 28), "Ionisation" (Fig. 8, p. 79) beside US "modeling", "ionization", "polarization", "analyzed", "center" | pick one convention (US, as dominant) |
| h | 58 vs 11.1 title | "Black-**Body** Radiation Spectra" (Fig. 3 title) vs "Blackbody Radiation" (§11.1) | "Blackbody" consistently |
| i | 68 | "Hydrogen and other single-electron **elements had** a pattern to their emission lines" | see FT-06: "Hydrogen and hydrogen-like ions show…" |
| j | 15 | "acknowledges in section 5.6 of the paper" — ambiguous external ref (FT-17) | name the paper [28] |

**Severity rationale:** none of these changes a numerical result; they affect polish and one citation rendering. Low.

---

### FT-17 [Low] — Ambiguous or unresolved cross-reference wording

**Location:** pp. 15, 67, 82; figure/table callout style.

**Evidence:**
- `[OBSERVED]` p. 15: "The derivation may lack full justification (as the author acknowledges in section 5.6 of the paper)" — this paper's section 5 ends at 5.5 (TOC p. 2/body p. 19), so "section 5.6 of the paper" can only refer to Consa [28]'s paper; the phrasing invites the reader to look for a non-existent §5.6 here.
- `[OBSERVED]` p. 67: "Only qualitative explanations and contrasts remain, with one exception: transition probabilities, discussed below but treated fully elsewhere." — no target; §11.4.8 treats them and itself says an analysis "lies beyond the present scope" (p. 75).
- `[OBSERVED]` p. 82: after Poynting's theorem, "The result scales with what was calculated by a constant (see section 8 for details)." — §8 is "Wave Mechanics: Bridging Lorentz Invariance to Kinematics" (pp. 27–36); the cited scaling is not apparent there; target unclear.
- `[OBSERVED]` no unresolved `??`; all equation references resolve; no missing figure/table numbers. The only absent callout is Table 2.
- `[OBSERVED]` style: "fig. 3"/"fig. 8" vs "figure 1/2/4/5/6/7"; "table 1" lowercase.

**Correction:** replace with explicit targets ("Consa [28], §5.6"; "§11.4.8"; an equation number), remove the dangling "elsewhere" or specify the work; cite "Table 2"; unify "Figure"/"Table" abbreviations (and capitalisation) across the paper.

---

### FT-18 [Low] — Footnote anchor/content mismatches

**Location:** fn 62–63 (p. 85); fn 55 (p. 73); fn 60 (p. 78).

**Evidence:**
- `[OBSERVED]` p. 85: "Coincidentally, f̄0 lies near the theoretical value derived from CODATA 2022:⁶³" with fn 63: "Of course, another choice of selections would be off by 5-10EHz which still is acceptable taking the variances and systematic errors into account." The note discusses the data-selection sentence in the *previous* paragraph ("some representative data … were picked for purely demonstrative purposes"), not CODATA; it appears anchored one sentence late.
- `[OBSERVED]` fn 62 is attached to "…two radioactive gamma ray sources near the predicted frequency of the electron.⁶²" and reads: "Please consider that the Tl-208 source is part of the Thorium chain and not the direct source." The remark is specifically about the Tl-208 row; anchor to the row or phrase "Tl-208"; "Thorium chain" should be "Th-232 (thorium) decay chain".
- `[OBSERVED]` fn 55 is only the URL (FT-02); fn 60 "a hot cathode variant of the Crookes tube" is correctly anchored to "Coolidge tube".
- `[OBSERVED]` all footnote numbers 1–70 present/sequential; no orphan marks found.

**Correction:** move fn 63 to the data-selection sentence (and clarify statistical vs systematic), reword and re-anchor fn 62, replace fn 55 with a full citation, and add explanatory wording for fn 63's "5–10 EHz" claim.

---

### FT-19 [Medium] — Table 1's Tl-208 row is outside the single-scatter kinematic bound and has no uncertainty

**Location:** p. 85, Table 1 row 3; Eq. (236), p. 84.

**Evidence:**
- `[OBSERVED]` row: `Tl-208 | 632.06 | 55.13 | 180 | [72]`.
- `[DERIVED]` with \(f_0=m_ec^2/h=123.559\) EHz and \(f=632.06\) EHz, \(f'(\theta)=f/[1+(f/f_0)(1-\cos\theta)]\); the minimum over all real θ is 56.279 EHz at 180°. The listed 55.13 EHz is 2.04% below this bound and implies \(1-\cos\theta=2.0457\), \(\cos\theta=-1.0457\) (no real angle).
- `[DERIVED]` rows 1–2 are within their stated ±5° angle ranges: predicted 69.732 (listed 69.28; implied θ 90.66°), predicted 54.386 (listed 55.73; implied θ 116.4°). Row 3 carries **no** angle or \(f'\) uncertainty, so the inconsistency cannot be absorbed.
- `[OBSERVED]` `07-literature-replication` N5 and `16 GAP-15` already note the ±2% deviation and the misreported SD/uncertainties; `15 CIT2-04` found the 120° point ≈3.7σ from Klein–Nishina. This finding adds the hard kinematic bound and the impossible angle. A detector “backscatter peak” is not a single 180° Compton event and must be labelled as such.

**Correction:** replace the Tl-208 entry with a verified single-scatter measurement or label it explicitly as a detector backscatter/edge feature and explain its relation to θ; add uncertainties for θ and \(f'\) for all rows; state whether the values are peak centroids or full-spectrum fits; propagate angle errors (as in `16 GAP-15`) rather than taking the sample scatter of three selected rows.

---

### FT-20 [Low] — Float/blank-page layout defects

**Location:** pp. 22, 26, 36, 63, 68, 73, 98.

**Evidence:**
- `[OBSERVED]` p. 68 contains **only** Figure 5 + caption and Figure 6 + its labels/caption (5 text blocks; no body prose); Figure 5's callout is on p. 67 and the §11.4.1 text resumes on p. 69, so the discussion is interrupted by a figure-only page with large blank areas.
- `[OBSERVED]` Figure 4 (p. 63) appears at the top of the page, separated from the p. 62 paragraph that introduces it ("A scan of the original result is included in this section in figure 4"); Figure 5 callout p. 67 → figure p. 68; Figure 6 (p. 68) precedes its callout on p. 69.
- `[OBSERVED]` near-empty pages: p. 22 (4 lines), p. 26 (14), p. 36 (10), p. 98 (16; end of Appendix C, followed by blank space before the Epilogue).
- `[OBSERVED]` page 68's figures are large; Fig. 5 (279 ppi at 397 pt wide) and Fig. 6 could be resized/reflowed to avoid a dedicated float page.

**Correction:** tighten float placement (e.g., reduce Fig. 5 width to share the page with text, move Fig. 6 adjacent to its p. 69 callout), avoid half-empty chapter-end pages where the next section could start on the same page, or use `\clearpage` deliberately for appendices only. Style/layout, not content.

---

### FT-21 [Low] — Boxed-display irregularities

**Location:** p. 32, p. 82, p. 83, p. 94.

**Evidence:**
- `[OBSERVED]` p. 32, prose: "In the last part of the expression, [box: \(j^\mu\equiv\rho\cdot\partial^\mu\theta\)] was defined." — a box around inline math mid-sentence.
- `[OBSERVED]` p. 82, prose: "…with a beat frequency of [box: \(\Omega\equiv\omega-\omega_0\)], a \(k\) vector halfway…"— a second inline box; the same identity is boxed again as Eq. (222) on p. 83.
- `[OBSERVED]` p. 94, Eq. (245): the box encloses only the first equality \(\alpha=r_e/\bar\lambda_C\); the rest "\(=e^2/(4\pi\epsilon_0\hbar c)=0.0072973525643(11)\)" lies outside the box. Every other boxed equation encloses the full relation.
- `[OBSERVED]` p. 65, Eq. (189): two adjacent boxes (\(g_1=2q/\chi\) and \(\kappa=\chi^2/2m\)) share one number.
- `[OBSERVED]` overall 28 numbered boxed equations are consistent in style; "the last four boxed equations" (p. 83) matches (222), (224), (225), (226).

**Correction:** remove boxes around inline symbols (or convert them to numbered displays), avoid boxing the same identity twice, enclose the whole Eq. (245) chain in the box (or split its numbering), and state a convention for doubly-boxed numbered pairs.

---

## 6. Already covered by first wave or parallel audits (cross-reference, not re-filed)

| Topic | Existing ID | Relationship to this report |
|---|---|---|
| §11.3 flux-quantum derivation absent / placeholder | `03-experimental-claims` **F-07** | FT-01 extends with the uncaptioned image, "next year" wording, published status |
| Fig. 6 Balmer labels / "557 not a Balmer line" | `03-experimental-claims` **F-08** | FT-06 refines: labels are correct quarter-point values on a hidden 1/λ axis; lines are at correct wavenumbers |
| Fig. 3 18-order unit error | `03-experimental-claims` **F-12** | FT-03 adds exact ×10⁶-of-u_λ diagnosis, radiance/energy-density conflict, negative-x and title issues |
| Table 1 arithmetic / mean / uncertainties / SD | `03` F-02/F-03; `00` F-15; `06` A-10; `07` N5; `08`; `16` GAP-15; `22` RC-03/04 | Not repeated; FT-11 is presentation, FT-19 is the kinematic bound |
| Table 1 source provenance (Campion/Knoll) | `04` L-32; `15` CIT2-04; `14` HC-74 | FT-11 quotes the CIT2-04 verification; no duplicate |
| Dirac epigraph misattributed | `15` CIT2-06; `14` HC-81 | Listed in display inventory; not re-filed |
| Absent PDF `/Info`, XMP, tagging; `[DRAFT]`; no DOI in PDF; no licence; meeting field; `Schr&uml;odinger`; creator/affiliation | `24-provenance-metadata` **PROV-05, -06, -08, -09, -10** | FT-14 adds /Lang, page labels, Type-3 fonts, duplicate /Group; FT-13 adds TOC/outline omissions |
| `[28, α29]` artifact | `04-citation-integrity` | FT-16f adds the stray "p" only |
| Reference entries [36], [42] incomplete | `04-citation-integrity` (OK*) | FT-15 mentions them as formatting examples |
| License null; 82 references; Eqs. (148)–(151) c-factors; Zaiken record 18129852 | Known errata per assignment | Not repeated |

---

## 7. Coverage statement

**Completed:**
- All **8 numbered figures** identified, page-mapped, inspected at native/rendered resolution, and checked for caption accuracy, axis labels/units/scale, numerical content (Figs. 3, 6 quantitatively; 2, 4, 7, 8 visually), origin/credit, and in-text reference.
- All **2 tables** transcribed cell-by-cell; numerical values independently recomputed; labels, units, captions, sources and citations checked.
- **All 104 pages** text-extracted; all page numbers checked; all **68 TOC entries** and all **68 outline entries** mapped to body headings; omissions identified.
- **All 256 numbered equations** accounted for (gap/duplicate scan); all 23 explicit equation-number references resolved and spot-checked for content; all **70 footnotes** enumerated.
- **All figures/table callouts** enumerated; **all 10 captions** transcribed verbatim (Appendix A).
- **All boxed displays** enumerated (28 numbered boxes + 2 inline boxes) from PDF vector geometry; epigraphs, block quotes, bulleted lists and dedication block inventoried.
- **PDF structure**: `pdfinfo`, `qpdf --check/--json`, `pdffonts`, `pdfimages`, PyMuPDF metadata/outline/page-labels; one structural warning and font details recorded.
- **Reference list** (82 entries) scanned for formatting, spacing, order, completeness, capitalisation, and in-text citation spacing; record metadata cross-checked with `24`.
- **Displayed-equation rendering spot-check (typographic only):** pages 23, 35, 53, 56, 65, 82–85, 94 and 97 rendered and inspected for broken fractions, clipped delimiters, overprinted sub/superscripts and box defects. No broken fraction or clipped glyph was found; the only box defects are the partial box in Eq. (245) and the adjacent-pair boxes in Eq. (189) (FT-21). Sign, coefficient and notation-consistency analysis of the equations is not repeated here; it belongs to `09`–`12` and the first-wave algebra audits. The one notation conflict caught in this scope is Figure 2's "charge density ρ" (FT-09).
- Numerical checks run on: Planck \(u_\lambda\)/Wien (5 temperatures), Balmer/Rydberg (7 transitions + 3 tick values), Compton shift/bound (3 rows), derived \(f_0\), mean/SD, CODATA \(f_0\).

**Not covered / out of scope:**
- Derivation-level correctness of equations and signs (handled by `09`–`12` and first-wave audits).
- Content-level citation integrity and quotation accuracy of ordinary citations (`04`, `15`), historical claims (`14`), public/mirror claims (other reports). Only the two epigraphs were checked, and both are already covered elsewhere.
- Copyright status of the third-party images beyond the absence of credit/licence; no permissions records exist in the supplied sources.
- Reverse-image identification of Figures 1 and 5; no image-search service or archive copy was available. Source guesses are labelled `[UNVERIFIED]`.

---

## 8. Confidence and gaps

- **High confidence** in the figure/table inventory, caption transcriptions, numbering, page references, TOC/bookmark omissions, PDF metadata/font/drawing tests, and all numeric checks: these come from direct extraction or deterministic pixel/vector measurement and are reproducible from the supplied PDF.
- **High confidence** in the `[DRAFT]`/§11.3/incomplete-section status: the bracket and image are directly visible; the Zenodo record says published v1.
- **Medium confidence** for image provenance: Figure 7's source is confirmed via YouTube oEmbed; the NOAO/Kitt Peak identification of Figure 5 and the Onnes identification of Figure 4 are informed inferences (`[UNVERIFIED]` exact source/citation); Figure 1's panels remain unidentified.
- **Medium confidence** for reading Figure 3 peaks: pixel calibration gives 1–2 nm and ~1% ordinate precision; the uniform ×10⁶ ratio across four temperatures and the Wien match make the conclusion robust.
- **Gaps:** (1) original high-quality copies of Figs. 4–5 were not accessible for direct comparison; (2) the Knoll page/table for the Tl-208 datum and the Campion row derivation rely on `15`/`04` rather than the unavailable originals; (3) quote fidelity for the four p. 7 block quotations was not independently re-verified; (4) internal hyperlink destinations were not tested (only bookmarks/TOC labels and page numbers); (5) exact count/style of boxed equations in Appendix C beyond the detected boxes relies on vector detection that can miss borderless or unusual boxes; (6) the displayed-equation rendering check was a spot-check of selected pages, not a glyph-level proof of all 256 equations.
- No **Critical** findings in this scope; two **High** (FT-01, FT-03); the remainder are Medium/Low presentation, labeling, provenance and navigation defects.

---

## Appendix A — Verbatim captions

**Figure 1 (p. 19):** "Figure 1: Left: Lattice of quantum vortices observed in a Bose-Einstein condensate. The dark spots are the cores of quantized vortices, where the density of the superfluid vanishes. Right: The vortices form a partially ordered structure of an Abrikosov-like lattice."

**Figure 2 (p. 28):** "Figure 2: Worldtube of spacetime of a soliton undergoing motion with a gradient of phase or uneven acceleration. The arrows at the bottom depict synchronised ‘rest frame’ clocks where the soliton is coherent in the lab frame, θ(x, 0). The gray block represents the charge density ρ(x, 0). Continuous contraction of length and dilation of time cause the phase of the soliton to decohere and the effective charge density to continuously morph in spacetime. An example wavefront is plotted centrally, where phase remains constant while x and t trace a continuous path showing the connected particle. This corresponds to the rest frame of the soliton at that instant. At t = T, the lab frame has a distribution over θ and ρ."

**Figure 3 (p. 58):** "Figure 3: Blackbody radiation spectra for temperatures ranging from 3500 K to 5500 K, showing spectral energy density as a function of wavelength."

**Figure 4 (p. 63):** "Figure 4: The first observation of superconductivity: electrical resistance of mercury (Hg) as a function of temperature. The resistance drops abruptly from approximately 0.125 Ω to below 10−5 Ω at the critical temperature Tc ≈ 4.2 K."

**Figure 5 (p. 68):** "Figure 5: Solar spectrum showing Fraunhofer absorption lines."

**Figure 6 (p. 68):** "Figure 6: Hydrogen and other single-electron elements had a pattern to their emission lines. These are the n=2 Balmer series."

**Figure 7 (p. 73):** "Figure 7: Demonstration of laminar flow reversibility in a Taylor–Couette apparatus. Left: Colored dye droplets are injected into a viscous fluid (corn syrup) confined between two concentric cylinders. Center: After several rotations of the inner cylinder, the dye appears thoroughly mixed. Right: Reversing the rotation by the same number of turns “unmixes” the fluid, returning the dye to approximately its original configuration. This reversibility is possible because the low-Reynolds-number flow is dominated by viscous forces, and molecular diffusion occurs on a much slower timescale than the demonstration."

**Figure 8 (p. 79):** "Figure 8: Schematic of Compton’s experimental apparatus. A Molybdenum K-alpha x-ray source emits radiation at frequency ωγ, which passes through a collimating slit before striking a carbon target. The scattered radiation at frequency ω′γ is analyzed by a calcite Bragg deflector acting as a spectrometer, with intensity recorded by an ionization chamber. The scattering angle θ can be varied to measure the wavelength shift as a function of deflection."

**Table 1 (p. 85):** "Table 1: Experimental Compton scattering data used for ω0 extraction."

**Table 2 (p. 85):** "Table 2: CODATA 2022 Recommended Values and Calculated f0"

---

## Appendix B — Checklist by requirement

| Requirement | Result |
|---|---|
| Every figure 1…last exists with caption/number | ✓ 8/8; sequential; no duplicates |
| Every table exists with caption/number | ✓ 2/2; Table 2 lacks in-text callout |
| Every boxed/display item enumerated | ✓ 28 numbered boxes, 2 inline boxes, epigraphs, block quotes, lists, dedication |
| Caption accuracy | ✗ Figs. 1, 6, 7 captions in error; Fig. 3 wording conflict; Fig. 2's worldtube physics is critiqued in `16 GAP-10`; others OK |
| Axis labels/units/scale | ✗ Figs. 3, 4, 5, 6 defective; Fig. 4/5 unlabelled; Fig. 3 wrong units |
| Plotted values vs independent calculation | Fig. 3 curves correct but ordinates ×10⁶ of J m⁻⁴; Fig. 6 positions correct in wavenumber; Table 1/2 values reproduce |
| Source/attribution; original vs third-party | ✗ Figs. 1, 4, 5, 7 third-party uncredited; Figs. 2, 3, 6, 8 author-generated |
| Figure/table/section/equation cross-references | ✓ figure/equation numbers resolve; Table 2 uncalled; 3 ambiguous section refs; §11.3 placeholder |
| Missing/duplicate/out-of-order numbers | ✓ none for figures/tables/equations/footnotes; TOC omissions (appendices etc.) |
| Unresolved placeholders | ✗ §11.3 bracket placeholder; "figure 7.⁵⁵" ambiguity |
| Typographical errors/malformed symbols/grammar | ✗ minor list in FT-15–17, FT-21 |
| PDF metadata | ✗ absent /Info, XMP, /Lang; untagged; qpdf warning; Type-3 fonts |
| Title page, date, author attribution | ✓ title/date match record; [DRAFT] vs published; no DOI/licence/affiliation (see 24) |
| Footnotes | ✓ numbering 1–70; anchors fn 62/63 misplaced; fn 55 URL-only |
| Page numbering | ✓ 1–104 match printed numbers |
| TOC accuracy vs body | ✓ page numbers 68/68; ✗ omissions of Appendices/Epilogue/References/C-subsections |
| References formatting | ✗ spacing [56]/[63], capitalisation, incomplete [36]/[42], citation spacing/order, no DOIs |
| Missing sections promised in TOC | ✓ no listed section missing in body; ✗ body sections missing from TOC |

---

*Prepared for the second-wave comprehensive audit under the supplied contract. Page numbers are printed/PDF page numbers (identical). Evidence labels follow the contract. No inference about the author's identity, traits, intent, or mental state is made; image-source identification is deliberately limited to what could be verified.*
