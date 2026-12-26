# 27 — Third-Wave Red-Team Validation: Experimental, Figure/Table, Historical, and Citation Findings

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo 18109461, DOI `10.5281/zenodo.18109461`, 104 pp. (printed pp. = PDF pp.).
**Scope:** Independent third-wave validation of experimental, figure/table/typography, historical/factual, and citation findings in `audits/03`, `04`, `13`, `14`, `15`, plus the first-wave `RED_TEAM_AUDIT.md` C rows. Reference-ledger recheck for all 82 references.
**Method:** Re-extracted the supplied layout text and rendered PDF pages; recomputed unit conversions, Table 1/Table 2 arithmetic, the Figure 3 ordinate check, and the Figure 6 wavenumber check; checked primary metadata through Crossref/DOI pages and SEP; compared exact in-text quotations with the layout text. Prior audit findings were treated as claims to be tested, not as evidence.
**Evidence labels:** `[OBSERVED]` directly present in the supplied PDF/layout or retrieved metadata; `[DERIVED]` independent calculation; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` not directly retrievable.
**Limits:** This pass does not re-audit the derivations outside the assigned scope. External full texts not re-downloaded are marked `[UNVERIFIED]` or rely on the retrieved abstracts/metadata recorded in the prior audits. No edits were made outside this file.

---

## 0. Bottom line

1. **The assigned Critical/High findings are substantially sound.** All Critical/High findings in audits 03, 04, 13 and 14, and the citation rows C-01–C-10, were independently re-checked. No substantive false positive was found among them. The one previously identified false positive, `15-CIT2-01` (the Consa gyromagnetic-ratio formula on p. 15), **remains withdrawn and is not resurrected here**.
2. **Two High clusters need precise wording or severity normalization.** The Figure 3 unit error (`03 F-12` / `13 FT-03`) is real and is normalized **Major**; the Figure 6 issue (`03 F-08` / `13 FT-06`) is only **partially validated** because the line geometry is correct on a hidden \(1/\lambda\) scale and only the tick labels/caption mislead. The claim that “several transitions [are] mislabeled” should be corrected.
3. **The 82-reference ledger remains structurally sound but has a corrected metadata tally.** After resolving `[7]` (Bohm) to its 1951 first edition, the tally is **67 OK, 11 minor, 2 material mismatches, 2 no matching record** — not “68 OK, 10 minor” as stated in `15` §4.3 and `RED_TEAM C-08`. `[76]` remains content-`[UNVERIFIED]`.
4. **Residual new issues are minor.** Three new `W3-EC` findings are recorded: missing primary superconductivity citations, undisclosed incident-energy calibration for Table 1, and an internal “two experiments”/“three experiments” inconsistency. No new Critical or Major issue was found outside the existing register.
5. **Key numerical checks reproduced:** Figure 3 ordinate ratio \(9.99\times10^{17}\) (the 10¹⁸ label/scale error), Table 1 row 3 kinematic impossibility (\(f'=55.13\) EHz vs minimum \(56.279\) EHz at 180°), Figure 6 tick positions (427.9/484.0/557.1 nm on a \(1/\lambda\) axis), Table 2 \(f_0=m_ec^2/h=123.558997\) EHz, and Eq. (198) \(R_\infty=10{,}973{,}731.58\ \mathrm{m^{-1}}\).

### Summary counts

| Set | Rows | Validated | Partially validated | Duplicate | Unverified | Withdrawn/false positive |
|---|---:|---:|---:|---:|---:|---:|
| Audit 03 | 14 | 12 | 1 | 1 | 0 | 0 |
| Audit 04 | 18 | 15 | 2 | 0 | 1 | 0 |
| Audit 13 | 21 | 21 | 0 | 0 | 0 | 0 |
| Audit 14 | 14 | 13 | 1 | 0 | 0 | 0 |
| Audit 15 | 11 | 9 | 0 | 0 | 1 | 1 |
| **Total (assigned audit rows)** | **78** | **70** | **4** | **1** | **2** | **1** |
| RED_TEAM C rows | 10 | 8 | 2 | 0 | 0 | 0 |

Normalized severity totals among assigned audit rows: 1 Critical (`04 F-01`), 11 Major, 26 Medium, 39 Minor, 1 withdrawn/no severity. The authoritative per-audit counts are given at the end of each validation table.

### Severity normalization used in this report

| Normalized | Definition |
|---|---|
| **Critical** | Directly invalidates a load-bearing claimed result, or directly reverses a load-bearing source on a central validation claim. |
| **Major** | Material numerical/factual error, material misrepresentation, or unsupported priority that substantially weakens a central claim. |
| **Medium** | Local factual, data, citation, or method error that weakens the claim without overturning it. |
| **Minor** | Metadata, typography, isolated citation gap, or illustrative overstatement. |

Mapping: original `High` → **Major**; `Medium–High` → **Major** or **Medium** according to impact; `Medium` → **Medium**; `Low` → **Minor**. Where an audit bundled a Major figure error inside a Low row, the component is re-normalized (e.g., `03 F-12`).

---

## 1. Validation — Audit 03 (experimental claims)

| ID | Orig. | Norm. | Verdict | Conf. | Independent basis / correction |
|---|---|---|---|---|---|
| `03 F-01` | High | **Major** | **Validated** | High | p. 60 prints \(E_n=nhf_0\), then Eq. (166) with no mode-count/mean-energy derivation; Eq. (167) sets \(\chi=h/2\pi\). The quantization input is imported. `[OBSERVED]` |
| `03 F-02` | High | **Major** | **Validated** | High | p. 84 Eq. (233) has \(2\pi c/\omega_0\); Eq. (234) drops \(2\pi\). Substituting \(\omega_0=mc^2/\chi\) gives \(2\pi\chi/(mc)\). Known prior correction; not re-litigated. `[DERIVED]` |
| `03 F-03` | High | **Major** | **Validated** | High | Table 1 \(f=160.07,632.06\) EHz are \(E/h\); Table 2 \(f_0=123.559\) EHz \(=m_ec^2/h\). The comparison cancels \(h\), contradicting “independent of \(\hbar\)” on p. 86. `[OBSERVED]`/`[DERIVED]` |
| `03 F-04` | Medium | **Medium** | **Validated** | High | Two Cs-137 rows are the same Campion report; Tl-208 row is a textbook entry; \(\pm3.9\) EHz is the sample scatter of three extracted values, not propagated angle error. ±5° propagates to about ±10.7 / ±6.5 EHz on \(f_0\). `[DERIVED]` |
| `03 F-05` | High | **Major** | **Validated** | Medium–High | p. 65 inserts the measured London relation (187) and sets \(\rho_t=n_s\); p. 66 calls the result “derived without any postulation,” while p. 64 says “A full explanation lies outside the remit.” `[OBSERVED]` |
| `03 F-06` | Medium | **Medium** | **Validated** | High | p. 61 defines \(\rho_t\) as charge density; p. 65 writes “\(\rho_t=n_s\)” with \(n_s\) a number density, then Eq. (188) gives \(\kappa g_1^2=2q^2/m\). The missing \(q\)/carrier convention is real. `[OBSERVED]`/`[DERIVED]` |
| `03 F-07` | Medium | **Medium** | **Validated** | High | p. 66 §11.3 is a bracketed placeholder promising completion “next year”; no flux-quantum calculation. `13 FT-01` adds the uncaptioned image and published status. `[OBSERVED]` |
| `03 F-08` | Medium | **Medium** | **Partially validated** | High | Eq. (198) yields \(R_\infty\), not \(R_H\), and the reduced mass is omitted. **Correction:** the Figure 6 coloured-line positions are correct on a \(1/\lambda\)-linear scale; the tick labels 428/484/557 nm are quarter-point wavelength values, not Balmer line labels (see `13 FT-06`). The phrase “several transitions mislabeled” overstates the geometry defect. `[DERIVED]` |
| `03 F-09` | Low | **Minor** | **Validated** | High | p. 75 states transition probabilities are beyond scope; no rate, dipole element, or linewidth is computed. `[OBSERVED]` |
| `03 F-10` | Medium | **Medium** | **Validated** | High | Eq. (255) returns 98.75% at \(\gamma=2\), which the next paragraph calls “impossible”; Eq. (256) is the correct Lambert-W inversion. Public 0.03%/1.2% claims are not in the paper. `[DERIVED]` |
| `03 F-11` | Low | **Minor** | **Validated** | Medium | Appendix A states \(g^{(2)}(0)\ge1\) correctly; no detector model or numerical \(g^{(2)}(\tau)\) calculation follows. `[OBSERVED]`/`[INFERENCE]` |
| `03 F-12` | Low | **Major** | **Validated** | High | **Component re-normalized:** Fig. 3 is off by 10¹⁸ in the labelled units. At 5500 K the true peak is \(8.640\times10^{-7}\) kJ m⁻³ nm⁻¹; the plot shows \(8.63\times10^{11}\) (ratio \(9.99\times10^{17}\)). The Eq. (185) \(z/x\) and Eq. (247) \(\sqrt{mc}\sqrt{mc}\) slips are Minor. `[DERIVED]` |
| `03 F-13` | Low | **Minor** | **Duplicate** | High | Same issue as `04 F-01` and `04 L-25`; Pippard’s 1953 paper explicitly doubts the London theory. `[OBSERVED]` |
| `03 F-14` | Low | **Minor** | **Validated** | High | §11.5 gives no photoelectric equation; Eq. (203) is the standard unpolarized Thomson differential cross-section, quoted not derived. `[OBSERVED]` |

**Audit 03 totals (14 rows):** 12 Validated, 1 Partially validated, 1 Duplicate. Normalized severities: 4 Major (`F-01`, `F-02`, `F-03`, `F-05`), plus `F-12` as Major = 5; 5 Medium; 4 Minor.

---

## 2. Validation — Audit 04 (citation integrity)

| ID | Orig. | Norm. | Verdict | Conf. | Independent basis / correction |
|---|---|---|---|---|---|
| `04 F-01` | Critical | **Critical** | **Validated** | High | p. 65: “determined to match the London equations [49, 50, 51, 52].” Pippard 1953 (DOI `10.1098/rspa.1953.0040`) abstract: “throws doubt on the phenomenological theory of F. and H. London.” [51] is field-dependent; [49] has the wrong title (Crossref: *Properties of superconducting colloids and emulsions*). `[OBSERVED]` |
| `04 F-02` | High | **Major** | **Validated** | High | p. 75 claims [64] produces “indefinite Rabi oscillations”; the source (Invent. Math. 136:9–74) is about nonlinear Klein–Gordon resonance, radiation damping, and metastability, with a “nonlinear analogue of the Fermi golden rule.” `[OBSERVED]` (abstract in audit 04) |
| `04 F-03` | Medium–High | **Medium** | **Validated** | High | p. 60: “The ‘quanta’ idea came later, because of Einstein.” Planck 1901 already introduces *Energieelemente* and prints \(h=6.55\times10^{-27}\) erg·s; Einstein’s 1905 step is light/field quantization. Historical distortion, not a numerical failure. `[OBSERVED]` |
| `04 F-04` | High | **Major** | **Validated** | High | p. 91 cites [77] as *Found. Phys.* 40:532–563 (2010); no matching record in Crossref. The real 2006 FPL paper is 19(4):299–319, and the 2010 Found. Phys. paper is 40(8):1051–1064. `[OBSERVED]` |
| `04 F-05` | Medium | **Medium** | **Validated** | High | p. 13 cites Wüthrich, “Quantum theory: Philosophical issues,” SEP (2022). No such SEP entry; the actual entry is Wayne Myrvold, *Philosophical Issues in Quantum Theory* (2016, rev. 2022). `[OBSERVED]` |
| `04 F-06` | Medium–High | **Major** | **Validated** | High | p. 17 claims “zero observed change in mass at the level of one part in 10¹⁸ [32, 33].” Huntemann et al. report \(\sim1.6\times10^{-16}\,\mathrm{yr^{-1}}\) on \(m_p/m_e\), not \(10^{-18}\) electron-mass stability. Borexino is a channel-specific lifetime bound. `[OBSERVED]` |
| `04 F-07` | Medium | **Medium** | **Validated** | High | p. 102 [49] title is not the 1940 Proc. R. Soc. A paper; Crossref gives *Properties of superconducting colloids and emulsions*, 175:49–70. `[OBSERVED]` |
| `04 F-08` | Medium | **Medium** | **Partially validated** | High | [35] author list duplicates “N. Catillon” and omits M. Spighel — solid. [36] (Bauer) is an alternative Dirac-consistent analysis, not a rebuttal; but the footnote can be read as citing both for measurement attempts while “somewhat disputed” is the paper’s own broad claim. **Correction:** state the author defect; do not claim [36] itself is a dispute. `[OBSERVED]` |
| `04 F-09` | Medium | **Medium** | **Validated** | High | p. 44 attributes a “brute-force method … proof of low-energy nonlinear uniqueness” to Schwinger’s Nobel lecture [43]. The lecture does not contain that proof. `[OBSERVED]` |
| `04 F-10` | Low–Medium | **Minor** | **Validated** | Medium | The Skyrme quotation is third-person and appears in Rañada & Trueba [17], not in Skyrme’s own [16]. `[OBSERVED]` (via prior retrieval) |
| `04 F-11` | Medium | **Medium** | **Validated** | High | The 1923 Compton paper (Phys. Rev. 21:483) is missing while the text discusses the 1923 experiment; cited sources are 1918/1919 and a 2020 student report. `[OBSERVED]` |
| `04 F-12` | Low–Medium | **Minor** | **Validated** | High | Missing primary references for Derrick 1964, Landau–Peierls 1931, CODATA 2022, Einstein 1905, and Hestenes. `[OBSERVED]` |
| `04 L-28` | Medium | **Medium** | **Validated** | Medium | Aharonov–Bohm 1961 critiques energy–time uncertainty arguments; it is not the direct “natural line broadening” counter-example claimed on p. 74. `[OBSERVED]` (abstract in 04) |
| `04 L-32` | Medium | **Medium** | **Partially validated** | Medium | Campion rows now reproduce (see `15 CIT2-04`); the Knoll textbook row is not an experiment and remains unverified at the table/page level. The “\(\hbar\)-independent” claim remains circular (`03 F-03`). `[OBSERVED]`/`[DERIVED]` |
| `04 L-33` | Low–Medium | **Minor** | **Validated** | Medium | Karageorgis–Strauss concerns steady states of nonlinear wave/heat equations with convex \(f\); it is narrower than generic soliton instability, and Derrick is uncited. `[OBSERVED]` |
| `04 L-36` | Medium | **Medium** | **Unverified** | Low | Marshall & Santos 1988 ([76]) metadata correct, but full text remains closed; the “source relaxation” wording cannot be checked. `[UNVERIFIED]` |
| `04 L-39` | Low–Medium | **Minor** | **Validated** | Medium | 1.615 is the Roberts–Grant vortex-ring energy constant, not an “NLSE \(\delta\)” in the cited paper; the model is later rejected on p. 97. `[OBSERVED]` |
| `04 L-42` | Low | **Minor** | **Validated** | Medium | The ghost-stability paper is real but the reference lacks venue; the citation is relevant only as general context. `[OBSERVED]` |

**Audit 04 totals (18 rows):** 15 Validated, 2 Partially validated, 1 Unverified. Normalized: 1 Critical (`F-01`), 3 Major (`F-02`, `F-04`, `F-06`), 9 Medium (`F-03`, `F-05`, `F-07`, `F-08`, `F-09`, `F-11`, `L-28`, `L-32`, `L-36`), 5 Minor (`F-10`, `F-12`, `L-33`, `L-39`, `L-42`).

### Reconciliation of duplicate citation findings

- `04 F-01` = `04 L-25` = `03 F-13` = `RED_TEAM C-01` (Pippard/London).
- `04 F-02` = `04 L-29` = `RED_TEAM C-02` (Soffer–Weinstein).
- `04 F-03` = `04 L-23` = `RED_TEAM C-04` (Planck).
- `04 F-04` = `04 L-37` and part of `RED_TEAM C-03` (Khrennikov).
- `04 F-05` = `04 L-11` (SEP record).
- `04 F-06` = `04 L-14` = `RED_TEAM C-05` (Huntemann).
- `04 F-09` = `04 L-20` (Schwinger).
- `04 L-32` = `15 CIT2-04` (Campion data).
- `04 L-41` = `15 CIT2-02` (Peacock).
- `04 L-40` = `15 CIT2-03` (Bohm).
- `04 L-36` = `15 CIT2-05` (Marshall–Santos).
- `14 HIS-03` = `15 CIT2-06` = `13` display inventory (Dirac/Feynman epigraph).

---

## 3. Validation — Audit 13 (figures, tables, typography)

| ID | Orig. | Norm. | Verdict | Conf. | Independent basis / correction |
|---|---|---|---|---|---|
| `13 FT-01` | High | **Major** | **Validated** | High | p. 66 §11.3 contains “To be completed in the final revision … next year” and an unrelated uncaptioned, unnumbered image; pp. 66–67 bracket the placeholder. `[OBSERVED]` |
| `13 FT-02` | Medium | **Medium** | **Validated** | High | No credit/licence/source for Figs. 1, 4, 5, 7 or the p. 66 image; only fn. 55 URL for Fig. 7. `[OBSERVED]` |
| `13 FT-03` | High | **Major** | **Validated** | High | Fig. 3 axis label “kJ/m³·nm”; plotted peak ~\(8.6\times10^{11}\) vs true \(8.64\times10^{-7}\) kJ m⁻³ nm⁻¹; ratio \(9.99\times10^{17}\). Text calls it “spectral radiance,” while the plot is energy density. `[DERIVED]` |
| `13 FT-04` | Medium | **Medium** | **Validated** | High | Fig. 4 is a soft 572×757 scan with Dutch decimal commas and no axis titles; no citation for the original plot. `[OBSERVED]` |
| `13 FT-05` | Medium | **Medium** | **Validated** | High | Fig. 5 has no wavelength scale, range, instrument, or source; no credit. `[OBSERVED]` |
| `13 FT-06` | Medium | **Medium** | **Validated** | High | Fig. 6 line positions are correct on a \(1/\lambda\)-linear scale; tick labels correspond to fractions 0.25/0.50/0.75, giving 427.9/484.0/557.1 nm, not Balmer lines. Caption “single-electron elements” is wrong. `[DERIVED]` |
| `13 FT-07` | Low | **Minor** | **Validated** | Medium | Fig. 7 centre panel shows an azimuthal dye band, not “thoroughly mixed”; panel framing differs. `[OBSERVED]` |
| `13 FT-08` | Low | **Minor** | **Validated** | Medium | Fig. 1 caption applies “partially ordered” to the right panel, which is an ideal 3×4 schematic; the left BEC image is partly disordered. `[OBSERVED]` |
| `13 FT-09` | Low | **Minor** | **Validated** | Medium | Fig. 2 places the \(\theta(x,0)\) clock row below the x-axis, has an unlabelled duplicate vertical arrow, and labels \(\rho\) “charge density” despite body use \(\rho=\lvert\psi\rvert^2\). `[OBSERVED]` |
| `13 FT-10` | Low | **Minor** | **Validated** | Medium | Fig. 8 has two unlabelled bars, ambiguous transmission-geometry crystal, and UK/US spelling inconsistencies. `[OBSERVED]` |
| `13 FT-11` | Medium | **Medium** | **Validated** | High | Table 1 header says “Experiment” for [71]/[72], omits \(f_0\) values and most uncertainties, and uses \(\omega_0\) in the caption while columns are \(f\). `[OBSERVED]` |
| `13 FT-12` | Low | **Minor** | **Validated** | High | Table 2 has no callout, no CODATA reference entry, no formula, and no uncertainty on \(f_0\); values are nevertheless correct. `[OBSERVED]` |
| `13 FT-13` | Medium | **Medium** | **Validated** | High | TOC/bookmarks stop at Conclusion; appendices, epilogue, references and Appendix C subheads are omitted; bookmark drops \(\omega\). `[OBSERVED]` |
| `13 FT-14` | Medium | **Medium** | **Validated** | High | `pdfinfo`: no metadata stream, untagged, no `/Lang`; `qpdf --check`: duplicated `/Group` in object 994; Type 3 fonts lack Unicode maps. `[OBSERVED]` |
| `13 FT-15` | Low | **Minor** | **Validated** | High | Reference formatting: missing blank lines between [55]/[56] and [62]/[63], lost German nouns, incomplete [36]/[42], no DOIs. `[OBSERVED]` |
| `13 FT-16` | Low | **Minor** | **Validated** | High | Typographical defects: p. 29 “the the”; p. 16 “Peakons. which”; p. 85 “3.9EHz”/“5-10EHz”; p. 15 “Consa p [28, α29]”; mixed UK/US spellings. `[OBSERVED]` |
| `13 FT-17` | Low | **Minor** | **Validated** | High | p. 15 “section 5.6 of the paper” actually refers to Consa [28]; p. 67 “treated fully elsewhere” is dangling; p. 82 §8 cross-reference is unclear. `[OBSERVED]` |
| `13 FT-18` | Low | **Minor** | **Validated** | High | Fn. 63 is anchored to the CODATA sentence but discusses row selection; fn. 62 is anchored to the source sentence but discusses Tl-208; fn. 55 is only a URL. `[OBSERVED]` |
| `13 FT-19` | Medium | **Medium** | **Validated** | High | Row deviations: row 1 predicts 69.732 vs listed 69.28 (−0.65%, implied θ 90.66°); row 2 predicts 54.386 vs listed 55.73 (+2.47%, implied θ 116.4°); both are within ±5°. Row 3: \(f=632.06\) EHz at 180° gives minimum \(f'=56.279\) EHz; listed \(55.13\) implies \(1-\cos\theta=2.0457\), no real angle; no uncertainty. `[DERIVED]` |
| `13 FT-20` | Low | **Minor** | **Validated** | Medium | Float/blank-page layout: p. 68 is figure-only; pages 22, 26, 36, 98 are underfilled. `[OBSERVED]` |
| `13 FT-21` | Low | **Minor** | **Validated** | Medium | Inline boxes around \(j^\mu\) and \(\Omega\); partial box around Eq. (245); double box for Eq. (189). `[OBSERVED]` |

**Audit 13 totals (21 rows):** 21 Validated. Normalized: 2 Major (`FT-01`, `FT-03`), 8 Medium (`FT-02`, `FT-04`, `FT-05`, `FT-06`, `FT-11`, `FT-13`, `FT-14`, `FT-19`), 11 Minor.

---

## 4. Validation — Audit 14 (history/factual)

| ID | Orig. | Norm. | Verdict | Conf. | Independent basis / correction |
|---|---|---|---|---|---|
| `14 HIS-01` | High | **Major** | **Validated** | High | p. 60: “Planck had derived the non-relativistic limit of the electron soliton formula of section 7.” Planck 1901 contains no soliton, rest frequency, or Lorentz-invariant electron kinematics. `[OBSERVED]` |
| `14 HIS-02` | Medium | **Medium** | **Validated** | High | p. 6 says Wien and Planck “embedded the same core idea”; p. 60 reverses Rayleigh/Planck priority. Rayleigh’s June 1900 paper precedes Planck’s Dec. 1900 derivation; equipartition gives \(T\), not \(\nu\); p. 60 title belongs to the Dec. 1900 lecture; “10 years before Millikan” is 12–16 years. `[OBSERVED]`/`[DERIVED]` |
| `14 HIS-03` | Medium | **Medium** | **Validated** | High | p. 93 epigraph attributed to Paul Dirac is Feynman, *QED* (1985), p. 129. Same finding as `15 CIT2-06`. `[OBSERVED]` |
| `14 HIS-04` | Low | **Minor** | **Validated** | High | p. 6 Ehrenfest quotation amalgamates the Lorentz (“driven me to despair”) and Ioffé (“throw all the physics in the trash”) letters; uncited. `[OBSERVED]` |
| `14 HIS-05` | Low | **Minor** | **Validated** | Medium | p. 6 “Bohr … first” contradicts p. 69 Haas (1910); Haas did not posit “surface waves”; Zeeman/ellipticity wording is loose. `[OBSERVED]` |
| `14 HIS-06` | Low | **Minor** | **Validated** | Medium | p. 5 dichotomy (Poincaré/Lorentz wave equation vs Einstein/Minkowski kinematics) is historically inaccurate; Poincaré formulated relativity and covariance. `[OBSERVED]` |
| `14 HIS-07` | Low | **Minor** | **Validated** | Medium | p. 8/11 Kelvin vortex atoms were in a mechanical aether, not “solutions intrinsic to [Maxwell’s] field”; p. 13 contradicts this. `[OBSERVED]` |
| `14 HIS-08` | Low | **Minor** | **Validated** | High | p. 6 “Compton … energies exceeding all predecessors” is false; Gray 1913 used radium γ-rays at MeV energies. `[OBSERVED]` |
| `14 HIS-09` | Low | **Minor** | **Validated** | Medium | p. 78 says all pre-Compton experiments used lead and aluminum absorption; Sadler & Mesham used aluminium for carbon tertiary radiation. `[OBSERVED]` |
| `14 HIS-10` | Low | **Minor** | **Partially validated** | Medium | p. 79 “Schrödinger solved the puzzle in 1927 … largely ignored.” The 1927 paper is a specialist wave-mechanical reinterpretation; “solved” is overstated. The “largely ignored” judgment is not established by the citation record (~90 citations). `[OBSERVED]` |
| `14 HIS-11` | Medium | **Medium** | **Validated** | Medium | p. 76 “only known formal derivation of Compton scattering from purely classical field-soliton interaction” is an unsupported priority claim; Gordon 1926, Schrödinger 1927, Klein 1927 and standard semiclassical treatments exist. `[OBSERVED]` |
| `14 HIS-12` | Low | **Minor** | **Validated** | High | p. 67 claims Bohmian s-state has undefined location. In Bohmian mechanics positions are distributed as \(\lvert\psi\rvert^2\); the velocity field vanishes. `[OBSERVED]` |
| `14 HIS-13` | Low | **Minor** | **Validated** | Medium | p. 13 calls hurricanes, mushroom clouds, optical-fibre links and traffic jams solitons; these are dissipative/analogical systems, and fibre links require amplification. `[OBSERVED]`/`[INFERENCE]` |
| `14 HIS-14` | Low | **Minor** | **Validated** | High | p. 99 “all the material used was developed during the 1700s and 1800s” is false; the paper relies on 20th-century results. `[OBSERVED]` |

**Audit 14 totals (14 rows):** 13 Validated, 1 Partially validated. Normalized: 1 Major (`HIS-01`), 3 Medium (`HIS-02`, `HIS-03`, `HIS-11`), 10 Minor.

**Additional priority checks (first-wave / claim-table items, not re-filed):**
- **Planck:** `HIS-01` (Planck did not derive the soliton formula) and `HIS-02` (1901 already has energy elements/h) validated; `04 F-03` adds the “quanta came later” distortion.
- **Compton:** `HIS-08` validated (1923 Mo Kα did not exceed Gray’s radium γ-ray energies); `04 F-11` validated (missing 1923 primary source).
- **Poincaré:** `[OBSERVED]` p. 11 quotes “La fin de la matière” but strips the qualifying clause “or at least no constant real mass” (first-wave `F-06`); “positive electrons” are charge carriers, not positrons. p. 88’s “Poincaré had proven [Maxwell’s equations] long ago” from conservation and Lorentz invariance is an unsupported priority/derivation claim (first-wave `F-10`). Both remain **Major** in the first-wave register.
- **Blackbody chronology:** `HIS-02` validated; Rayleigh June 1900 precedes Planck December 1900; equipartition gives \(T\), not \(\nu\); the in-text Planck title is the Dec. 1900 lecture title.
- **Feynman/Dirac epigraph:** `HIS-03`/`15 CIT2-06` validated; the p. 93 “wall and worry” sentence is Feynman (*QED*, 1985, p. 129), not Dirac.

---

## 5. Validation — Audit 15 (citation gap)

| ID | Orig. | Norm. | Verdict | Conf. | Independent basis / correction |
|---|---|---|---|---|---|
| `15 CIT2-01` | Withdrawn | — | **False positive (withdrawn; no defect)** | High | Rendered p. 15 reads \(2\sqrt{1+\alpha/\pi}\); the extracted text drops \(\alpha\). Consa’s Eq. (188) uses half-\(g\) convention; conventional \(g=2\sqrt{1+\alpha/\pi}\approx2.00232\). **Do not resurrect.** `[OBSERVED]` |
| `15 CIT2-02` | Low–Medium | **Minor** | **Validated** | High | p. 29 fn. 16 cites Peacock [38] for collapse/causality contradictions; the thesis’s circularity is about no-signalling proofs, not the collapse discussion. `[OBSERVED]` |
| `15 CIT2-03` | Low | **Minor** | **Validated** | High | [7] is 1951, not 1955; Wheeler corroborates the “backwards” use of Ehrenfest, but “circular” is the paper’s gloss. Direct §9.26 still `[UNVERIFIED]`. `[OBSERVED]` |
| `15 CIT2-04` | Low | **Minor** | **Validated** | High | Campion Table III: 286.53±2.04 keV → 69.28 EHz; 230.49±1.51 keV → 55.73 EHz. Data reproduce; source is an undergraduate report. `[OBSERVED]` |
| `15 CIT2-05` | Low | **Minor** | **Unverified** | Low | Marshall & Santos [76] remains closed-access; the “temporal gap” sentence cannot be checked. `[UNVERIFIED]` |
| `15 CIT2-06` | Medium | **Medium** | **Validated** | High | p. 93 epigraph is Feynman, not Dirac; duplicate of `14 HIS-03`. `[OBSERVED]` |
| `15 CIT2-07` | Low | **Minor** | **Validated** | High | p. 70 Debye/Schrödinger quotations are Bloch (1976) recollections; “damned Göttingen” is from Rechenberg (2010), not a primary quotation. `[OBSERVED]` |
| `15 CIT2-08` | Low | **Minor** | **Validated** | High | p. 9 uses Stern–Gerlach (1922) for electron spin; the experiment used neutral Ag atoms and spin was assigned in 1925. `[OBSERVED]` |
| `15 CIT2-09` | Low | **Minor** | **Validated** | Medium | p. 13’s three-condition ontology criterion is not stated as such in [18, 19]; generic support only. `[INFERENCE]` |
| `15 CIT2-10` | Low | **Minor** | **Validated** | High | Missing Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan and Bohr citations; all are named in text. `[OBSERVED]` |
| `15 CIT2-11` | Low | **Minor** | **Validated** | High | p. 15 renders `[28, α29]`; `[29]` is otherwise uncited. Carried typesetting artifact. `[OBSERVED]` |

**Audit 15 totals (11 rows):** 9 Validated, 1 Unverified, 1 Withdrawn/false positive. Normalized: 1 Medium (`CIT2-06`), 9 Minor (`CIT2-02`–`CIT2-05`, `CIT2-07`–`CIT2-11`), 1 withdrawn/no severity.

---

## 6. First-wave RED_TEAM C rows

| ID | Orig. | Norm. | Verdict | Conf. | Mapping / basis |
|---|---|---|---|---|---|
| `C-01` | Critical | **Critical** | **Validated** | High | Pippard [52] contradicts London-match claim; [49] wrong title. |
| `C-02` | High | **Major** | **Validated** | High | Soffer–Weinstein [64] is nonlinear radiation damping, not Rabi oscillations. |
| `C-03` | High | **Major** | **Validated** | High | [77] Khrennikov 2010 no matching record; [21] SEP entry does not exist. |
| `C-04` | Medium–High | **Medium** | **Validated** | High | Planck 1901 already has energy elements/h; “quanta came later” blurs resonator vs field quantization. |
| `C-05` | Medium–High | **Major** | **Validated** | High | Huntemann 10⁻¹⁶/yr on \(m_p/m_e\), not 10⁻¹⁸ electron mass; Borexino is a lifetime bound. |
| `C-06` | Medium | **Medium** | **Partially validated** | High | Composite row: Schwinger mis-cite, [35]/[36] author/dispute issue, [49] title, Skyrme quote, missing sources, [71] student report. All subpoints stand; the “dispute” wording in [35]/[36] should be narrowed as in `04 F-08`. |
| `C-07` | Medium | **Medium** | **Validated** | Medium | Aharonov–Bohm 1961 is not the line-broadening counter-example; Karageorgis–Strauss narrower; Roberts–Grant constant is a vortex-energy constant. |
| `C-08` | Low | **Minor** | **Partially validated** | High | Tally must be corrected: 67 OK, 11 minor, 2 mismatch, 2 not found (see §8). |
| `C-09` | Low | **Minor** | **Validated** | High | Quotations [3]–[6], [9]/[10], [14], [15], [75], [79]–[81] accurate with noted qualifications. |
| `C-10` | Medium | **Medium** | **Validated** | Medium | Bibliography relies on fringe/heterodox sources for strong anti-photon/topology claims; [21] is fabricated. Qualitative but supported. |

**RED_TEAM C totals:** 8 Validated, 2 Partially validated. Normalized: 1 Critical, 3 Major, 3 Medium, 3 Minor.

---

## 7. New findings (W3-EC)

### W3-EC-01 — Superconductivity history lacks primary citations; Wikipedia oldid is the only support for the “cannot be derived” claim

**Severity:** Minor. **Confidence:** Medium.

**Location:** §11.2.2, pp. 62–64; footnotes 45–46; reference list [1]–[82].

**Evidence (`[OBSERVED]`):**
- p. 63: “In 1935, two German brothers, Fritz and Heinz London, developed a brilliant phenomenological extension to Maxwell’s equations. That was not explained until 1957 with the combined effort of some of the greatest condensed matter physics groups, eventually leading to the Bardeen-Cooper-Schrieffer theory of superconductors.”
- p. 64 quotes Wikipedia: “‘While it is important to note that the above equations cannot be formally derived’”, with fn. 46 `https://en.wikipedia.org/w/index.php?title=London_equations&oldid=1327053077`.
- The reference list has [53] London, *Superfluids* (1950), but no London & London 1935 entry, no BCS 1957 entry, and no Onnes 1911 entry (the latter is already covered by `13 FT-04`).

**Analysis:** The historical outline is broadly accurate, but the load-bearing “London equations are underivable” comparison is supported only by a Wikipedia oldid, and the two named primary papers are absent from the bibliography. The paper itself calls the source “non-ideal as a scholarly source,” so this is a citation-quality gap rather than a factual error. `[INFERENCE]`

**Correction:** Add London & London (1935), *Proc. R. Soc. A* 149:71–88; Bardeen, Cooper & Schrieffer (1957), *Phys. Rev.* 108:1175; and the Onnes 1911 primary communication (or cite the already-noted Figure 4 source). Replace the Wikipedia citation with a scholarly source or remove the comparison.

---

### W3-EC-02 — Table 1 incident-energy calibration is not disclosed; nominal 0.662 MeV differs from the cited report’s fitted 658.67 keV

**Severity:** Minor. **Confidence:** Medium–High.

**Location:** Table 1, p. 85; §11.7.7; [71] Campion (2020).

**Evidence (`[OBSERVED]`/`[DERIVED]`):**
- Table 1 lists Cs-137 \(f=160.07\) EHz for both rows and says “energies in the source (usually quoted in MeV) have been converted into frequencies.”
- 160.07 EHz corresponds to 0.662 MeV (661.99 keV) via \(E=hf\).
- Audit 15 §2.3 recovered Campion’s fitted incident energy from the cited report: \(E_0=658.66801\pm6.22727\) keV, corresponding to ~159.46 EHz.
- The paper does not state whether it used the nominal 0.662 MeV line or Campion’s fit, and gives no incident-energy uncertainty.

**Analysis:** The 0.4% difference is within Campion’s quoted uncertainty and does not change the qualitative conclusion, but it is an undisclosed calibration choice in a table whose stated purpose is an \(\hbar\)-independent measurement. It compounds the circularity noted in `03 F-03`. `[DERIVED]`

**Correction:** State the incident energies and uncertainties actually used for each row (nominal 661.66 keV or Campion’s 658.67±6.23 keV), propagate the incident-energy error into \(f_0\), and state that the MeV→EHz conversion uses \(h\).

---

### W3-EC-03 — Internal “two experiments” vs “three experiments” inconsistency in §11.7.7

**Severity:** Minor. **Confidence:** High.

**Location:** pp. 84–85; Table 1.

**Evidence (`[OBSERVED]`):**
- p. 84: “Values from three experiments are now integrated to get a crude estimate of this value…”
- p. 85: “Two experiments with publicly available data, conducted with relatively good quality equipment, were chosen, one by a physics student and the other by a professional nuclear engineer.”
- Table 1 cites only [71] (twice) and [72]: two source documents for three rows.

**Analysis:** The table has three rows but only two source documents; one is a student report and one is a textbook, not an independent experiment. The inconsistency is subsumed by `03 F-04` but is a distinct textual contradiction worth correcting. `[OBSERVED]`

**Correction:** Say “two source documents (three rows)” or “three rows from two sources”; identify the Knoll table/page and make clear it is a textbook example, not an independent public experiment.

---

## 8. Corrections to prior audit reports

1. **Metadata tally (`15` §4.3/§10, `RED_TEAM C-08`):** After resolving `[7]` to Bohm’s 1951 first edition, `[7]` remains a minor bibliographic defect (1955 → 1951). The correct metadata tally is **67 OK, 11 minor, 2 material mismatches, 2 no matching record** (82 total), not 68 OK/10 minor. The 11 minor entries are [7], [9], [10], [17], [22], [26], [36], [38], [42], [71], [78]. The first-wave 67 OK + 10 OK* + 2 MISMATCH + 2 NOT FOUND + 1 UNVERIFIED = 82; resolving [7] to **OK\*** (year) gives 67 OK + 11 OK* + 2 MISMATCH + 2 NOT FOUND = 82.
2. **Audit 15 §9 coverage map, rows 28–29:** still say “Formula not supported” for [28]/[29], contradicting the withdrawal `CIT2-01`. Change to “No defect: formula \(2\sqrt{1+\alpha/\pi}\) correct; only terminology loose.”
3. **Audit 15 §10:** “67 in audit 04 + 15 here” conflicts with §3’s “68 references covered in 04 + 14 new.” Use the consistent count **68 + 14 = 82** (or count [7] separately).
4. **Audit 03 F-08 / 13 FT-06 wording:** The Figure 6 line positions are correct; only the tick-label presentation and caption are defective. Remove “several transitions mislabeled”; keep the Medium severity for the misleading hidden reciprocal-wavelength axis.
5. **Audit 04 F-08:** Keep the [35] author-list defect (the [49] title defect belongs to F-07); narrow the “misread dispute” claim because the footnote can be read as citing both sources for measurement attempts, with “somewhat disputed” as the paper’s own summary. Normalized severity remains **Medium** because the author-list error is material.
6. **Audit 14 HIS-10:** “Largely ignored” is not established by the citation record. Keep as **Minor** but rephrase as a specialist reinterpretation whose historical reception is not documented.
7. **Audit 03 F-12 severity:** The Figure 3 component is **Major**, not Low; the Low label should apply only to the coordinate/notation slips.

---

## 9. 82-reference ledger recheck

### 9.1 Counts

- **Entries:** 82/82 present and numbered [1]–[82].
- **Cited:** 82/82 appear in the body. `[28]` and `[29]` appear only in the malformed group `[28, α29]` on p. 15; `[29]` is otherwise uncited. `[7]`–[82] otherwise appear normally. `[OBSERVED]` (script over layout text).
- **Metadata:** 67 OK; 11 minor; 2 material mismatches ([35] authors; [49] title); 2 no matching record ([21] SEP; [77] Khrennikov 2010).
- **Claim support:** 43 accurate/supportive; 29 partial/weak; 7 distorted/contrary; 2 fabricated/no-record; 1 content-unverified ([76]).
- **Residual unverified content:** [76] full text (closed); direct Bohm §9.26 (Wheeler secondary); [17] full chapter; [71] raw PDF (indexed extraction only). [29] date (Sept 2025) is resolved.

### 9.2 Key corrections to the ledger

- `[7]` year is 1951, not 1955 (minor).
- `[29]` date “September 2025” is correct; viXra 2509.0080. The formula is correct; `15-CIT2-01` remains withdrawn.
- `[38]` subtitle is “Spacetime,” not “Space-Time” (minor); content misapplied by the paper.
- `[49]` actual title is *Properties of superconducting colloids and emulsions*; [35] author list omits M. Spighel and duplicates N. Catillon.
- `[78]` *Beyond Quantum* is an edited volume (Khrennikov, ed.), not single-authored.
- `[21]`/`[77]` remain the only no-record entries.

### 9.3 Full ledger

Status key: **M** = metadata; **C** = claim support. `OK` = sound; `Min` = minor defect; `Mis` = material mismatch; `NF` = no record; `Part` = partial/weak; `Dist` = distorted/contrary; `Unv` = content unverified.

| # | Reference (short) | M | C | Residual note |
|---:|---|---|---|---|
| 1 | Sakurai & Napolitano, *Modern QM* 2e (2011) | OK | OK | Representative textbook |
| 2 | Ballentine, *QM: A Modern Development* (1998) | OK | OK | Representative textbook |
| 3 | Feynman, Leighton & Sands, *FLP III* (1965) | OK | OK | Quote exact; context is free-particle term |
| 4 | Chew, ECE 604 notes (2019) | OK | OK | Quote exact |
| 5 | Weinberg, *QFT I* (1995) | OK | OK | Quote exact |
| 6 | Garcia & Damask (1991) | OK | OK | Selective: omits experimental justification |
| 7 | Bohm, *Quantum Theory* (1955) | Min | Part | Year 1951; “circular” is paper’s gloss |
| 8 | Gerlach & Stern (1922) | OK | Part | Used anachronistically for electron spin |
| 9 | Poincaré, *L’Athenaeum* (1906) | Min | Part | Actual pp. 201–204; ellipsis |
| 10 | Poincaré, *Science and Method* (1913) | Min | Part | Pp. 486–522 = Book III only; ellipsis |
| 11 | Kelvin, *On Vortex Atoms* (1869) | OK | OK | Read 1867 |
| 12 | Compton, *Phys. Rev.* 14(1) (1919) | OK | OK | Ring electron |
| 13 | Allen, *Proc. Phys. Soc.* 31 (1919) | OK | OK | Ring electron |
| 14 | Hobson, *AJP* 81 (2013) | OK | Part | Contested view; published comment omitted |
| 15 | Lamb & Scully (1969) | OK | Part | 1968 report / 1969 chapter; scope hedged |
| 16 | Skyrme (1961) | OK | Part | Quote not in [16]; from [17] |
| 17 | Rañada & Trueba (2001) | Min | Part | Pp. 197–253; full chapter not retrieved |
| 18 | Maudlin (2019) | OK | Part | Generic ontology support |
| 19 | Allori (2013) | OK | Part | Generic ontology support |
| 20 | Lewis (2016) | OK | OK | Interpretation survey |
| 21 | Wüthrich, SEP (2022) | NF | NF | Actual entry: Myrvold, *Philosophical Issues in Quantum Theory* |
| 22 | Lazarovici & Reichert (2022) | Min | Part | Article 120, not 52(6):1–18 |
| 23 | Ladyman (1998) | OK | OK | Structural realism |
| 24 | Ladyman, SEP (2020) | OK | OK | Structural realism |
| 25 | Maudlin (2007) | OK | Part | Generic epistemology |
| 26 | Allori (2015) | Min | Part | Issue 3, not 2 |
| 27 | Williamson & van der Mark (1997) | OK | OK | Toroidal model; fringe venue |
| 28 | Consa (2018) | OK | OK | Toroidal electron |
| 29 | Consa (2025) | OK | OK | Formula correct; date Sept 2025; malformed citation |
| 30 | Witten (1985) | OK | OK | Skyrmions/QCD |
| 31 | Arrayás et al. (2017) | OK | OK | Knots in EM |
| 32 | Borexino (2015) | OK | OK | Lifetime bound, channel-specific |
| 33 | Huntemann et al. (2014) | OK | Dist | 10⁻¹⁸ claim vs ~10⁻¹⁶/yr on \(m_p/m_e\) |
| 34 | Volovik (2003) | OK | Part | Spectrum simplified/mass term omitted |
| 35 | Catillon et al. (2008) | Mis | Part | Duplicate Catillon; missing Spighel |
| 36 | Bauer (2014) | Min | Part | Missing arXiv:1409.0888; not a rebuttal |
| 37 | Soltau (2025) | OK | Part | Weak support for general claim |
| 38 | Peacock (1991) | Min | Part | Subtitle; content misapplied |
| 39 | Królikowski et al. (2001) | OK | OK | Nonlocal Kerr NLSE |
| 40 | Maupertuis (1746) | OK | OK | Least action |
| 41 | Landau & Lifshitz, *Classical Theory of Fields* | OK | OK | §32 |
| 42 | Errasti Díez et al. (2024) | Min | Part | Incomplete venue; now published |
| 43 | Schwinger Nobel lecture | OK | Dist | No brute-force uniqueness proof |
| 44 | Aharonov & Bohm (1959) | OK | OK | AB effect |
| 45 | Aharonov, Cohen & Rohrlich (2016) | OK | Part | Nonlocality; author’s interpretation |
| 46 | Landau & Lifshitz, *Mechanics* | OK | OK | Adiabatic invariant |
| 47 | Planck (1901) | OK | Dist | Energieelemente/h; title and “quanta” distortion |
| 48 | Akhmediev et al. (1998) | OK | Part | One laser system; illustrative |
| 49 | Shoenberg (1940) | Mis | Dist | Wrong title; supports London comparison |
| 50 | Pippard (1947) | OK | Part | Method paper, not a match test |
| 51 | Pippard (1950) | OK | Dist | Field dependence contrary to constant London |
| 52 | Pippard (1953) | OK | Dist | Explicitly doubts London |
| 53 | London (1950) | OK | OK | Book support |
| 54 | Heisenberg (1925) | OK | OK | Matrix mechanics |
| 55 | de Broglie (1924/1925) | OK | OK | Thesis/Annales |
| 56 | Schrödinger (1926) | OK | OK | First paper |
| 57 | Schrödinger (1926) | OK | OK | Second |
| 58 | Schrödinger (1926) | OK | OK | Third |
| 59 | Schrödinger (1926) | OK | OK | Fourth |
| 60 | Schrödinger (1926) | OK | OK | Equivalence |
| 61 | Dirac (1927) | OK | OK | Transition probabilities |
| 62 | Aharonov & Bohm (1961) | OK | Part | Energy–time critique, not direct line broadening |
| 63 | Busch (2008) | OK | Part | Review chapter, not AB |
| 64 | Soffer & Weinstein (1999) | OK | Dist | Nonlinear resonance/damping, not Rabi |
| 65 | Compton (1918) | OK | OK | Shapes |
| 66 | Compton (1919) | OK | OK | Shapes |
| 67 | Sadler & Mesham (1912) | OK | OK | Method overgeneralized in text |
| 68 | Gray (1913) | OK | OK | Radium γ-rays |
| 69 | Florance (1914) | OK | OK | Secondary γ radiation |
| 70 | Korpel (1996) | OK | Part | Illustrative analogy |
| 71 | Campion (2020) | Min | OK | Rows verified; undergraduate report |
| 72 | Knoll (2010) | OK | Part | Textbook, not experiment; row unverified |
| 73 | Karageorgis & Strauss (2007) | OK | Part | Narrower than generic soliton instability |
| 74 | Jaynes (1973) | OK | Part | No Compton argument |
| 75 | Kimble et al. (1977) | OK | OK | Antibunching |
| 76 | Marshall & Santos (1988) | OK | Unv | Closed access |
| 77 | Khrennikov (2010) | NF | NF | No matching record; see 2006 FPL |
| 78 | Khrennikov (ed.) (2014) | Min | OK | Edited volume |
| 79 | Bell (1982) | OK | OK | Pilot-wave quote |
| 80 | Bell (1987) | OK | OK | Quantum jumps |
| 81 | Bell (2004) | OK | OK | Reprint |
| 82 | Roberts & Grant (1971) | OK | Part | Constant real; not “NLSE δ” |

**Section 9 ledger totals:** M: 67 OK, 11 minor, 2 mismatch, 2 no record. C: 43 OK, 29 partial/weak, 7 distorted, 2 no record, 1 unverified.

---

## 10. Coverage, confidence, and remaining gaps

**Coverage**
- All assigned Critical/High findings and important Medium findings in audits 03, 04, 13, 14, 15 were read against the supplied PDF and, where applicable, recomputed.
- All ten first-wave `RED_TEAM` C rows were mapped to the underlying findings.
- All 82 references were checked for presence/citation and the metadata/claim ledger was reconciled.

**Confidence**
- **High:** arithmetic (Fig. 3 scaling; Table 1 bounds; Table 2 \(f_0\); Fig. 6 wavenumber positions); direct textual observations (placeholder, epigraph, table headers, PDF metadata); Pippard, Shoenberg, Planck, Khrennikov, Huntemann, and SEP metadata via Crossref/SEP.
- **Medium:** external claims where only abstracts or prior retrievals were available (Soffer–Weinstein, Schwinger lecture, AB 1961, Karageorgis–Strauss, `[17]` full chapter).
- **Low / unresolved:** `[76]` full text; direct Bohm §9.26; the exact primary provenance of Figures 4 and 5 (`13 FT-04`/`FT-05` identify likely sources only).

**Remaining gaps**
- The 2020 Campion report is verified via indexed extraction; direct PDF fetch was not repeated. Its incident-energy calibration is now flagged in `W3-EC-02`.
- [76] remains the only content-unverified reference affecting a load-bearing citation.
- The source of the Figure 4 historical scan and the exact NOAO/Kitt Peak identification of Figure 5 remain `[INFERENCE]`/`[UNVERIFIED]`.

**Bottom line for this pass:** The prior Critical/High register is reliable. Correct the metadata tally, the Figure 6 wording, and the `[35]/[36]` dispute phrasing; retain all substantive findings. `15-CIT2-01` remains withdrawn.
