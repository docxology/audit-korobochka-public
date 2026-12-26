# Audit 25 — Third-Wave Red-Team Mathematical and Equation Validation

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104 pp., 31 Dec 2025.
**Audit date:** 2026-12-24.
**Scope:** all mathematical/equation findings in audits `02`, `11`, `12`, `16` (GAP-01–24), `21`, and `EQUATION_CROSSWALK`; independent re-derivation of flagged equations against the rendered PDF; residual search across all 256 numbered equations with emphasis on load-bearing derivations marked Correct/Conditional.
**Normalized severity:** **Critical | Major | Medium | Minor**. Prior `Critical` maps to **Critical**; prior `High` (and `High/Medium`, `Medium/High`) maps to **Major** unless independently corrected below; `Medium` maps to **Medium**; `Low` maps to **Minor**; `Low–Medium` is normalized to **Medium** (higher band). Corrections to these mappings are stated explicitly.
**Evidence labels:** `[OBSERVED]` rendered page or exact printed excerpt; `[DERIVED]` independent algebra/numeric check; `[INFERENCE]` judgment; `[UNVERIFIED]` not independently testable.
**Exclusions:** figure and citation findings are not re-litigated; withdrawn `15-CIT2-01` is not resurrected. Known prior findings listed in the task (Eq. 147, 234, 100/112/114/168/169/190, 198, 213, 223, 235, 247, 253–256 and the listed non-errors) are **validated or corrected**, not presented as new findings.

---

## 1. Bottom line

- **All 256 numbered equations were screened** through `EQUATION_CROSSWALK` and the source equation audits, with targeted rendered-PDF verification of the load-bearing pages and independent SymPy/mpmath checks. **No new Critical, Major, or Medium equation defect was found.**
- **Four new Minor findings** are recorded: `W3-MATH-01` (index height in Eqs. 112/113), `W3-MATH-02` (missing free index on \(A\) in Eqs. 210/214), `W3-MATH-03` (1D→3D promotion already at Eq. 62), `W3-MATH-04` (Eq. 255 rounding). They do not alter any prior severity conclusion.
- **The core prior mathematical findings stand:** the exact sign error in (147) and its inherited chain; the missing \(2\pi\) in (234); the \(A^2\) sign errors in (100)/(168)/(169)/(190); the Noether/compatibility sign errors in (112)/(114)/(115) with cancellation of the \(g_2\) condition; \(R_H\) vs \(R_\infty\) in (198); the missing \(1/c\) in (213); the dropped factor/phase in (223); the nonexistent pole claim for (235); the square-root typo in (247); and the circular/fitted status of (253)–(256).
- **Known non-errors are confirmed:** Eqs. (148)–(151) do **not** drop \(c\) factors; Eq. (232) is correct; the Euler–Heisenberg coefficient in Eq. (4) is correct; Eq. (5) checks numerically; Eqs. (254)–(256) are algebraically exact apart from the model's circularity/fit/domain failures.
- **Corrections to prior audits** include: Eq. (173) was incorrectly left as “OK/Correct” in audit 11 and the crosswalk (it is a Major defect, A-30); Eq. (102) was incorrectly marked “Correct” in audit 10 (it is a Minor typo); audit 10's claim that Eq. (104) omits \(1/\mu_0\) is a false positive; audit 21's SYM-04 is over-severity; SYM-05/Crosswalk Eq. 23 is over-stated as a direct contradiction; SYM-12 is a false positive as an *Eq. (166)* defect (the formula is standard \(u_\nu\); the radiance wording is prose and the Figure 3 scale is out of scope); audit 21 cites a dangling `SYM-22`; and the printed Eq. (255) value is a truncation relative to 98.7565%.
- **Validation-table tally (90 consolidated rows; duplicates grouped):** **68 Validated**, **6 Partially validated**, **15 Duplicate**, **1 False positive**; `SYM-13` (Figure 6) excluded as a figure finding. Unverified subclaims remain only where the paper supplies no list/code or no nonlocal model (exact dimension-6 enumeration; future completion).

---

## 2. Coverage and method

### 2.1 Coverage

- **Equation inventory:** all **256/256** rows of `EQUATION_CROSSWALK.md` were reviewed (Eqs. 1–67, 68–135, 136–198, 199–256), with particular attention to the ranges requested: Eqs. 4–5, 9–15, 23–33, 42–67, 75–99, 100–135, 136–198, and 199–256.
- **Rendered-PDF verification:** pages read/rendered from `sources/zenodo-18109461-draft.pdf` include pp. 18, 21, 24, 30, 32–35, 37–50, 54–56, 58–66, 69, 71–72, 75, 81–85, 87, and 94–97. Rendered crops were used to verify signs, index heights, and large parentheses in Eqs. (4)–(5), (23)–(28), (42)–(55), (56)–(67), (84), (99)–(102), (112)–(115), (136)–(155), (168)–(193), (194)–(198), (208)–(217), (230)–(235), (239)–(256).
- **Independent checks:** SymPy 1.14.0 and mpmath 1.3.0 in `/tmp/koro-venv`; plain-Python CODATA 2022 numerics. Checks included:
  - \(E_c=m^2c^3/(e\hbar)\), Eq. (4) coefficient conversion to \(2\alpha^2\varepsilon_0^2\hbar^3/(45m^4c^5)\), and Eq. (5) numerical identity;
  - \(k_\mu k^\mu\) for Eq. (23) with nonzero \(k_y,k_z\);
  - Eq. (147) expansion: coefficient \(-\omega_0^2-g_1\omega_0\phi-g_1^2\phi^2/4=-(\omega_0+g_1\phi/2)^2\), difference from printed form \(-2g_1\omega_0\phi\);
  - variation of \(L_{\text{int}}\) for Eqs. (100)/(168), Noether current for Eq. (112), corrected Eq. (115) \(g_3\) sign;
  - Eq. (99) and Eq. (127) algebra, Eq. (232) rearrangement, Eq. (234) factor, Eq. (238) consistency;
  - Eq. (198) numeric \(R_\infty\), Eq. (237) Table 1 rows/SD, Eq. (240)–(245) electrostatics and \(\alpha\);
  - Eqs. (254)–(256): 98.7565%, Lambert-\(W\) roots for \(\delta=1.5,1.615,2\), and the no-real-root condition for \(\gamma=1/(2\pi)\).
- **Not re-litigated:** figure-only findings (Fig. 2 worldtube, Fig. 3 scale, Fig. 6 labels) and citation/history findings. The mathematical components of GAP-10 (phase-surface velocity) and SYM-12 (the standard formula in Eq. 166) were checked and are noted below, but figure defects are outside this assignment.

### 2.2 Method notes

- Signs and factors were checked from **rendered equations**, not only `pdftotext -layout`; this matters for index heights (Eqs. 112–113 and 210–214) and large parentheses (Eqs. 142–152).
- Cross-references were checked within 136–198 and 199–256. No new wrong equation-number pointer was found; the known Eq. (229) pointer error stands.
- The paper's conventions were kept as stated where possible: metric \((+,-,-,-)\), \(\partial_\mu=(c^{-1}\partial_t,\nabla)\), \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\), \(A_\mu=(\phi/c,\mathbf A)\), \(A^\mu=(\phi/c,-\mathbf A)\), \(K^\mu=(\omega/c,\mathbf k)\), \(j^\mu=\rho\partial^\mu\theta\), \(J^\mu=(q\chi/m)j^\mu\).

---

## 3. Severity normalization and duplicate reconciliation

### 3.1 Mapping used in this report

| Prior label | Normalized label | Notes |
|---|---|---|
| Critical | **Critical** | central derivation/ontology claims |
| High; High/Medium; Medium/High | **Major** | unless independently corrected below |
| Medium | **Medium** | |
| Low–Medium | **Medium** | higher band per prior convention |
| Low | **Minor** | |

**Independent corrections to mappings:** `21-SYM-04` (Eqs. 9/247) is **Minor**, not High; `21-SYM-05` / Crosswalk Eq. (23) is **Medium**, not High; `21-SYM-12` is **not an Eq. (166) defect** (Minor prose terminology only; Figure 3 scale excluded).

### 3.2 Duplicate/reconciliation map

| Consolidated defect | IDs in prior audits | Treatment here |
|---|---|---|
| \(A^2\) sign in Maxwell/Proca | `02-F-02`, `11-EQ-05`, `21-SYM-03` (Maxwell part) | One **Major**; Eq. (169) inherits; spatial (179)/(191) correct |
| Eq. (147) sign chain | `02-F-03`, `11-EQ-04`, `21-SYM-01`; rows 147, 148, 150–156, 159, 195–197 | One **Major**; inherited rows are duplicates |
| Noether/compatibility signs | `02-F-07`, `10-EQ-04`, `21-SYM-03` (Noether part), row 115 | One **Medium**; \(g_2\) cancellation, \(g_3\) sign flips |
| Eq. (234) missing \(2\pi\) | `03-F-02`, `12` row 234, `21-SYM-02` | One **Major**; Eq. 238 confirms the correct branch |
| Eq. (198) \(R_H\) vs \(R_\infty\) | `03-F-08`, `11-EQ-06`, `21-SYM-11`, `16-GAP-17` | One **Medium**; GAP-17 adds two-unknown circularity and \(\chi=1.0005446\hbar\) |
| Eq. (213) missing \(1/c\) | `12-EQ-01`, `16-GAP-14`, `21-SYM-15`; rows 213, 214, 216, 217 | One **Medium**; propagates to descendants but not to (232) |
| Eq. (223) dropped \(1/2,\zeta\) | `12-EQ-05`, `21-SYM-15` (part), row 223 | One **Minor** |
| Eq. (235) “pole” claim | `12-EQ-07`, `16-GAP-16`, row 235 | One **Minor** |
| Eq. (139) spatial sign | `11-EQ-01`, `21-SYM-18`, row 139 | One **Minor** |
| Eq. (185) boundary coordinate | `11-EQ-08`, `21-SYM-16`, row 185 | One **Minor** |
| Eq. (57) Fourier normalization | `09-EQ-04`, `21-SYM-07` | One **Minor** |
| Eq. (9)/(247) radical typo | `09`, `12`, `21-SYM-04` | One **Minor** (repeated equation) |
| Eq. (102) middle-term typo | `10` row 102, `21-SYM-08` | One **Minor**; corrects audit 10 “Correct” |
| Eq. (100) normalization omission | `02-F-12`, `10` row 100, `21-SYM-09` | One **Medium** normalization part, secondary to Major sign error |
| Eqs. 207–208 current normalization | `12-EQ-02`, `16-GAP-13` (part) | One **Minor** |
| Eqs. 208–209 \(\partial a_i\) omission | `12-EQ-03`, `16-GAP-13` | One **Minor** (algebra) / **Medium** (normalization-mixing claim) |
| Eq. (188) carrier convention | `11-EQ-07`, `03-F-06`, `21-SYM-10` | One **Minor/Medium**; \(\rho_t\) charge-vs-number density is Medium |
| Eq. (23) local vs aggregate | `01-F-06`, `21-SYM-05`, Crosswalk row 23 | One **Medium** after correction (was High) |
| Eq. (173) decoherence drop | `03/08 A-30`; audit 11 row 173 and Crosswalk row 173 mislabelled | One **Major**; corrects prior status |

---

## 4. Validation tables

### 4.1 Audit 02 — Lagrangian and wave-equation findings

| ID | Finding (equations) | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| `02-F-01` | KG is input, not derived; “most general” Lagrangian not established (86, 88) | Critical → **Critical** | **Validated** | p.41 writes KG first, then asks “what Lagrangian would produce such dynamics?”; (88) is constructed by inspection; p.89 admits no soliton solution was produced. | High |
| `02-F-02` | \(A^2\) sign in (100)/(168)/(190); (169) inherits | High → **Major** | **Validated** | Variation of (97) with \(g_2=g_1^2/4\): \((1/\mu_0)\partial_\mu F^{\mu\nu}=\kappa g_1j^\nu-(\kappa/2)g_1^2A^\nu\rho\) (plus correct \(g_3\) sign); printed plus in (100)/(168)/(169)/(190) gives anti-screening; spatial (179)/(191) carry the physical minus and are consistent with the corrected covariance. | High |
| `02-F-03` | Eq. (147) sign error and (155) potential sign inconsistency | High → **Major** | **Validated** | Rendered p.55 expansion coefficient is \(-(\omega_0+g_1\phi/2)^2\), printed \(-(\omega_0-g_1\phi/2)^2\); SymPy difference \(-2g_1\omega_0\phi\). Corrected reduction gives \(V=-q\phi\), while (155) sets \(V=+q\phi\). | High |
| `02-F-04` | London derivation conditional/circular; imports phase rigidity, constant \(n_s\), \(E=0\), measured \(\lambda_L\) | High → **Major** | **Validated** | p.64–65 uses phase-locked condensate and Eq. (187) measured London relation; (184)+(187) give (188), and (175)+(188) give (189). Alternative route in §11.2.3 is only asserted. | High |
| `02-F-05` | “Maximal coupling”/dimension cutoff heuristic; missing dimension-6 operators | High → **Major** | **Validated** | p.44 calls order counting “mainly heuristic”; omitted gauge-invariant bilinears such as \(F_{\mu\nu}F^{\mu\nu}\lvert\psi\rvert^2\). Exact “7 monomials/4 terms/3 parameters” count remains `[UNVERIFIED]` (no list/code). | High |
| `02-F-06` | Global phase vs local gauge invariance; final \(L\) is minimal coupling | High → **Major** | **Validated** | p.45 uses global \(A\to A+\partial\lambda\)/phase argument; p.53 claims no minimal-coupling ansatz. With \(g_2=g_1^2/4,g_3=0\), kinetic+coupling is the standard \(D_\mu\psi\) form invariant under \(\psi\to e^{ig_1\lambda/2}\psi\), \(A_\mu\to A_\mu+\partial_\mu\lambda\). | High |
| `02-F-07` | Noether/compatibility signs in (112)/(114)/(115) | Medium → **Medium** | **Validated** | SymPy: \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho\); (113) should have minus, (114) positive RHS; \(g_2\) coefficient in (115) unchanged by cancellation, \(g_3\) sign flips (cf. 10-EQ-04). | High |
| `02-F-08` | Schrödinger derivation restricted to static electrostatic, single positive frequency, moderate potential; dropped \(A^2\) leading for magnetic fields | Medium → **Medium** | **Validated** | p.54 sets \(A^\mu=(\phi/c,0)\); n.38 discards negative-frequency KG; p.55 drops \(\partial_t^2\), \(g_1^2\phi^2/4\) terms. General magnetic minimal coupling requires \(q^2\mathbf A^2/(2m)\). | High |
| `02-F-09` | “Bilinear property” only for fixed external potential; \(L_{\text{int}}\) cubic/quartic | Medium → **Medium** | **Validated** | (97) contains \(A\psi^*\partial\psi\) (cubic) and \(A^2\lvert\psi\rvert^2\) (quartic); coupled Maxwell–KG is nonlinear; (158)–(159) linear only with prescribed \(\phi\). | High |
| `02-F-10` | Dimensional/power-counting heuristic; \([\psi]\), \([\kappa]\) inconsistent | Medium → **Medium** | **Validated** | (90) takes \([\psi]=1\) while (33)/(37) enforce \(\int\lvert\psi\rvert^2d^3x=1\); exact consequence sharpened by `16-GAP-01` (Critical). Treat F-10 as earlier Medium observation, GAP-01 as controlling. | High |
| `02-F-11` | “Unique non-dissipative second-order PDE” not proved; dispersion already encodes KG | Medium → **Medium** | **Validated** | p.42–44 exclusions are physical/phenomenological; assumed (86) already encodes \(E^2=p^2c^2+m^2c^4\); higher-derivative/nonlocal alternatives not excluded by Lorentz invariance alone. | Medium–High |
| `02-F-12` | Transcription/conceptual defects: (100) missing factors, (185) coordinate, p.45 gauge/gauge claim, p.40 local-Lagrangian claim | Low → **Minor** | **Validated** | (100) printed without \(1/\mu_0,\kappa\); (185) boundary \(z=0\) with \(e^{-x/\lambda_L}\); p.45 “gauge choice can remove” \(A^2\psi\) is not a gauge transformation on \(A\) alone; p.40 “no local Lagrangian” is contradicted by (82). | High |

### 4.2 Audit 11 — Equations 136–198

| ID | Finding (equations) | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| `11-EQ-01` | Eq. (139) spatial \(+ \nabla\) inconsistent with \(\partial^\mu\) and (140) | Low → **Minor** | **Validated** | Rendered p.54 prints \(D^\mu=(\partial^t-ig_1\phi/(2c),\nabla)\); with \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\), spatial must be \(-\nabla\). (140) uses the correct contraction. | High |
| `11-EQ-02` | Eq. (162) frequency differentiation paired with wavelength Wien law | Low → **Minor** | **Partially validated** | Eq. (162) \(\lambda_{\rm peak}=b/T\) is itself standard; the defect is the preceding sentence differentiating \(B(\nu,T)=\nu^3F(\nu/T)\) w.r.t. \(\nu\), which locates a frequency peak; \(B_\lambda\) is needed for \(b\). Formula correct, justification wrong. | High |
| `11-EQ-04` | Eq. (147) sign error | High → **Major** | **Duplicate** (of `02-F-03`; independently reconfirmed) | Same SymPy expansion; rendered p.55 confirms printed \(-(\omega_0-g_1\phi/2)^2\). | High |
| `11-EQ-05` | Eq. (168)/(169)/(190) \(A^2\) sign | High → **Major** | **Duplicate** (of `02-F-02`; reconfirmed) | Same variation; static scalar sector anti-screens for printed plus. | High |
| `11-EQ-06` | Eq. (198) yields \(R_\infty\), not \(R_H\) | Medium → **Medium** | **Validated** | With \(g_1=2e/\hbar,\chi=\hbar\), \(R=m_ee^4/(64\pi^3\varepsilon_0^2\hbar^3c)=1.0973731568\times10^7\); \(R_H=R_\infty m_r/m_e=1.096775834\times10^7\). | High |
| `11-EQ-07` | Carrier normalization ambiguity in (187)–(193) | Low → **Minor** | **Partially validated** | For Cooper pairs \(q=2e,m=2m_e\) with pair density, (175)+(188) give \(g_1=4e/\chi\), while hydrogen uses \(g_1=2e/\chi\); with electron values the factor-2 ambiguity remains in (192)/(193). Exact contradiction statement depends on fixing \(q,m,n_s\) convention. | Medium–High |
| `11-EQ-08` | Eq. (185) boundary \(z=0\) but \(e^{-x/\lambda_L}\) | Low → **Minor** | **Validated** | Rendered p.65 confirms; should be \(e^{-z/\lambda_L}\) or boundary \(x=0\). | High |

### 4.3 Audit 12 — Equations 199–256 and Appendix C

| ID | Finding (equations) | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| `12-EQ-01` | Eq. (213) and descendants omit \(1/c\) in \(S^0\) | Medium → **Medium** | **Validated** | p.81 prints \(S^\mu=(\omega_0+\omega,\mathbf k)\); with \(\phi_i=-\omega_0t\), \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\), \(\partial^\mu\phi_f+\partial^\mu\phi_i=(-(\omega_0+\omega)/c,-\mathbf k)\), so \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\); (217) needs \(/(2c)\). | High |
| `12-EQ-02` | (207)–(208) normalized \(j^\mu\) called physical 4-current; missing \(q\chi/m\) | Low → **Minor** | **Validated** | p.80 introduces (207) after citing (48), but (207) is (47); p.31 (48) is \(J^\mu=(q\chi/m)j^\mu\). Downstream uses only ratios/phases. | High |
| `12-EQ-03` | (208)–(209) omit \(\partial^\mu a_{1,2}\) unless constants | Low → **Minor** | **Validated** | Direct product rule on \(\psi=a_1\psi_i+a_2\psi_f\) yields terms like \(\lvert a_1\rvert^2j_i+\rho_i\mathrm{Im}(a_1^*\partial^\mu a_1)\); absent from (208). | High |
| `12-EQ-04` | Eq. (217) prose misidentifies amplitude vector as grating wavevector | Low → **Minor** | **Validated** | Cosine phase has frequency \(\Omega\) and full \(\mathbf k\); \((\omega_0+\omega)/2,\mathbf k/2\) are current amplitude components, not phase wavevector. (218) is correct. | High |
| `12-EQ-05` | Eq. (223) omits factor \(1/2\) and \(+\zeta\) | Low → **Minor** | **Validated** | Exact: \(\frac12\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t+\zeta)+\frac12\cos((\mathbf k_\gamma+\mathbf k)\cdot\mathbf x-(\omega_\gamma+\Omega)t-\zeta)\); branch labels unaffected. | High |
| `12-EQ-06` | (200)/(202) rate vs probability and \(\rho(\omega)\) vs \(\rho(E)\) conversion | Low → **Minor** | **Validated** | (200) \(\Gamma\) is a rate; (202) is \(V\omega^2/(\pi^2c^3)\), correct per angular frequency; needs \(\rho(E)=\rho(\omega)/\hbar\) in (200). | High |
| `12-EQ-07` | Eq. (235) claimed pole at \(\omega_\gamma=\omega_0\) | Low → **Minor** | **Validated** | Denominator \(1+(\omega_\gamma/\omega_0)(1-\cos\theta)\ge1\); at \(\omega_\gamma=\omega_0\), ratio \(1/(2-\cos\theta)\in[1/3,1]\); no positive pole. | High |
| `12-EQ-08` | Eq. (229) cites (223) vs (222); Eq. (226) “medium with speed \(c\)” | Low → **Minor** | **Validated** | p.83 text says “via (223)” but branch relation is (222); (226) is vacuum dispersion, prose should say vacuum. | High |
| Eq. (234) | Missing \(2\pi\) | High → **Major** | **Duplicate** (of `03-F-02`; reconfirmed) | (233) \(2\pi c/\omega_0\) with \(\omega_0=mc^2/\chi\) gives \(2\pi\chi/(mc)=h/(mc)\); (234) prints \(\chi/(mc)\). (238) uses standard \(\lambda_C=h/(mc)\). | High |
| Eq. (247) | Radical scope typo \((\sqrt{mc})^2=mc\) | Low → **Minor** | **Duplicate** (of Eq. 9 typo; audit 03-F-12) | Rendered p.95 literal product is \(mc\) (momentum); intended \((\sqrt m\,c)^2\). | High |
| Eq. (253) | \(R=\beta\bar\lambda_C,\ a=\kappa\alpha R\) inserts measured \(\alpha\) | Conditional High → **Major** | **Validated** | With \(\beta=\kappa=1\), \(a=\alpha\bar\lambda_C=r_e\) by (243)/(245): the fine-structure constant is an input, not derived. | High |
| Eq. (254) | Toy-ring mass ratio; algebra exact, model under-specified/circular | Conditional High → **Major** | **Validated** | Algebra \((2\pi\alpha\gamma^2/\beta)[\ln(8/(\kappa\alpha))-\delta]\) confirmed; \(\alpha\) appears in prefactor and log because of (253). | High |
| Eq. (255) | 98.75% for \(\beta=\kappa=1,\gamma=2,\delta=1.615\) | Fit Medium → **Medium** | **Partially validated** | Exact 98.7564586% (rounds to 98.76%; printed 98.75% is a truncation). \(\gamma=2\) is fitted then rejected; not a prediction. New Minor rounding `W3-MATH-04`. | High |
| Eq. (256) | Lambert-\(W\) inversion; algebra exact, model/domain failure | Conditional High → **Major** | **Validated** | Algebra exact; \(W_{-1}\) argument \(-e^{1.615}/(64\pi)\) for \(\gamma=2\); for \(\gamma=1/(2\pi)\) argument \(-3.94889<-1/e\), no real root; root for \(\gamma=2\) is \(1/\alpha=134.9456\) (+1.549%). Sensitivity false. | High |
| Eq. (237) | Mean/scatter and uncertainty | Qualified Medium → **Medium** | **Validated** | Row values 122.146, 128.245, 120.796 EHz; mean 123.729, sample SD 3.9685 (rounds 4.0; printed 3.9 is truncation); stated \(\theta=\pm5^\circ\) alone gives \(\pm10.7,\pm6.5\) EHz; rows not independent. | High |

### 4.4 Audit 16 — GAP-01–24

| ID | Finding | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| `16-GAP-01` | Field normalization/dimension basis inconsistent (\([\psi]=1\) vs physical \(M^{3/2}\)) | Critical → **Critical** | **Validated** | (33)/(37) give \(\int\lvert\psi\rvert^2d^3x=1\), so in natural units \([\psi]=M^{3/2}\); one-\(\psi\) monomials in (90)/(97) are dimension \(7/2\), not 3; \([\kappa]=M^{-1}\) and \(\kappa=\chi^2/(2m)\) works only with \(\chi\) dimensionless in natural units. Collapses the claimed dim-4 uniqueness proof. | High |
| `16-GAP-02` | No derivation of \(\psi\) or stress tensor from EM field; two energy densities | High → **Major** | **Validated** | (33) defines \(\rho\) from electromagnetic \(T^{00}\); (88) introduces independent scalar \(L_e\) with its own stress tensor; no equality/collective-coordinate derivation shown. | High |
| `16-GAP-03` | No antiparticle/positron sector; negative-frequency KG discarded | High → **Major** | **Validated** | (86)/(88) complex KG has both signs; n.38 discards negative “energy”; (42)/(48) has one charge sign; §4/§5.4 require pair creation/positron. | High |
| `16-GAP-04` | Scalar EFT is bosonic; no spin-1/2/Fermi–Dirac sector | High → **Major** | **Validated** | (88)/(127)/(134) scalar; no spinor/Clifford/topological spin construction; §1/§4 require spin and Finkelstein–Rubinstein mechanism without hypotheses. | High |
| `16-GAP-05` | Charge quantization/topology not derived; \(q\) free continuous | High → **Major** | **Validated** | \(\int\rho=1\) in (33) gives \(Q=q\int\rho=q\); (42)/(48) carry free \(q\); no map from winding number to \(q\); §11.3 is a placeholder. | High |
| `16-GAP-06` | Nonlinear Lorentz covariance/causality/unitarity/energy conditions unproved; nonlocal sector has no action | High → **Major** | **Validated** | Only local \(L=L_f+\kappa(L_e+L_{\rm int})\) is derived; (80) is abandoned; no kernel/no-signaling/unitarity proof. | High |
| `16-GAP-07` | Compton section phase convention reverses electron current sign | High → **Major** | **Validated** | (204) \(\psi_i=\sqrt{\rho_i}e^{-i\omega_0t}\) gives \(\theta_i=-\omega_0t\), \(J_i^0=(q\chi/m)\rho_i(-\omega_0/c)=-qc\rho_i=+\lvert e\rvert c\rho_i\) for \(q=-\lvert e\rvert\): positron-like density. Final Compton frequency shift is phase-kinematic and unaffected, but the current claim is inconsistent. | High |
| `16-GAP-08` | Born rule/measurement sign/normalization inconsistency; Bohmian hidden variables invoked and denied | Medium → **Medium** | **Validated** | \(\rho=\lvert\psi\rvert^2\ge0\), \(\int\rho=1\), but \(\rho_q=q\rho\) is negative and \(\int\rho_q=q=-\lvert e\rvert\), not a probability density; p.4 appeals to Bohmian mechanics while Appendix B denies hidden variables. | High |
| `16-GAP-09` | \(\theta_0\) “gauge” is global \(U(1)\) charge, not time translation/energy conservation | Medium → **Medium** | **Validated** | Constant phase shift is internal \(U(1)\); energy conservation follows from spacetime translations and \(T^{\mu\nu}\); multi-soliton relative phase tension remains. | High |
| `16-GAP-10` | Fig. 2 constant-phase surface vs worldtube; superluminal phase surface | Medium → **Medium** | **Validated** (math; figure aspect excluded) | Constant \(\theta=\gamma\omega_0t-\gamma\omega_0vx/c^2-k_yy-k_zz\) gives \(dx/dt=c^2/v\) for \(k_y=k_z=0\); superluminal for \(0<v<c\); rest frame \(v=0\) is spatially extended. Figure-only part excluded per scope. | High |
| `16-GAP-11` | Nonrel expansion fails in nuclear region invoked for Lamb shift/\(l=0\) | Medium → **Medium** | **Validated** | \(\lvert q\phi\rvert=1.714\) MeV \(=3.35m_ec^2\) at \(0.84\) fm; \(0.511\) MeV \(=1.00m_ec^2\) at \(r_e\); dropped \(A^2\) term is \(O(1)\) there. | High |
| `16-GAP-12` | Hydrogen uses external point proton, not two-soliton bound state; no quantitative Lamb shift; 2p statement false | Medium → **Medium** | **Validated** | (195)–(198) use fixed external \(\phi\); \(m_r\) omitted; no Lamb-shift calculation; 2p QED Lamb shift is nonzero (self-energy dominated). | High |
| `16-GAP-13` | Compton mixing not normalized at mid-scatter; current omits \(\partial a_{1,2}\) | Medium → **Medium** | **Partially validated** | Missing \(\partial a\) terms definitely valid (overlaps `12-EQ-03`). Normalization: \(\lvert a_1\rvert^2+\lvert a_2\rvert^2=1\) plus cross overlap \(2\mathrm{Re}(a_1a_2^*\int\psi_i^*\psi_f)\); requires orthogonality/phase cancellation not proved, though plane-wave states are orthogonal in infinite volume. | Medium–High |
| `16-GAP-14` | Compton \(S^\mu\) missing \(1/c\); Eq. (217) mixed units; \(\mathbf k/2\) vs cosine \(\mathbf k\) | Medium → **Medium** | **Duplicate** (of `12-EQ-01`/`12-EQ-04`; reconfirmed) | Same derivation; phase wavevector full \(\mathbf k\), amplitude vector \(S^\mu/2\). | High |
| `16-GAP-15` | Table 1 rows individually disagree with prediction; reported scatter not exact SD | Low–Medium → **Medium** | **Validated** | Predicted \(f'\) 69.732, 54.386, 56.279 EHz vs listed 69.28, 55.73, 55.13 (−0.65%, +2.47%, −2.04%); extracted SD 3.9685. | High |
| `16-GAP-16` | Eq. (235) no pole at \(\omega_0\) | Low → **Minor** | **Duplicate** (of `12-EQ-07`; reconfirmed) | Same denominator bound. | High |
| `16-GAP-17` | Eq. (198) one equation two unknowns; \(\chi=1.0005446\hbar\) if true \(R_H\) used | Medium → **Medium** | **Validated** | \(R_\infty/R_H=1.000544617\); fixing \(g_1=2e/\hbar\) and \(R_H\) gives \(\chi=1.000544617\hbar\), not a verification of both constants. Extends `11-EQ-06`. | High |
| `16-GAP-18` | \(A^2\lvert\psi\rvert^2\) makes photon massive inside soliton; Proca self-screening not solved | Medium → **Medium** | **Validated** (order of magnitude) | Corrected static equation \(\nabla^2\phi=\mu_0q^2\rho\phi/m\); for \(\rho\sim\bar\lambda_C^{-3}\), \(k_{\rm screen}\bar\lambda_C=\sqrt{4\pi\alpha}=0.3028\), screening length \(3.30\bar\lambda_C\approx1.28\) pm; conflicts with assumed pure Coulomb tail unless profile/renormalization specified. | Medium |
| `16-GAP-19` | Domain/boundary/regularization missing (\(\psi\) at \(\rho=0\), multivalued \(\theta\), distributional action) | Medium → **Medium** | **Validated** | (39) divides by \(\sqrt{\rho}\); (80) has \(\delta((x-x')^2)\) collision singularity; total-derivative steps (92)–(94)/(99) assume fall-off not stated. | High |
| `16-GAP-20` | No renormalization/EFT matching; QED critique applies to own UV completion | Medium → **Medium** | **Validated** | \(L_e+L_{\rm int}\) after canonical normalization is scalar QED plus higher-dimension operators; no matching/renormalization prescription; classical vs quantized status ambiguous. | Medium |
| `16-GAP-21` | “Radius proves infinite” vacuous | Low → **Minor** | **Validated** | Any point/compact charge has \(1/r^2\) Coulomb tail; field extent does not distinguish soliton from point/rigid models. | High |
| `16-GAP-22` | “Static E implies static B” false | Low → **Minor** | **Validated** | Maxwell allows static \(B\) with \(E=0\); Meissner \(B_{\rm bulk}=0\) is an additional empirical condition. Subsequent London algebra unaffected. | High |
| `16-GAP-23` | London assumes \(\nabla\times\nabla\theta=0\) while flux quantum needs multivalued \(\theta\) | Low → **Minor** | **Validated** | Eq. (181) sets \(\nabla\times(\rho_t\nabla\theta)=\rho_t\nabla\times\nabla\theta=0\); §11.3 placeholder invokes \(\oint\nabla\theta\cdot d\mathbf l=2\pi n\), requiring vortex core/\(\rho=0\). | High |
| `16-GAP-24` | Notation/unit collisions and index slips (\(\kappa,\gamma,\delta,f/\omega,D^\mu,\lambda_C/\bar\lambda_C\), rest-motion claim) | Low → **Minor** | **Validated** | p.50/p.65/p.96–97 sustain collisions (\(\kappa\) coupling vs core parameter; \(\gamma\) Lorentz vs ring; \(\delta\); \(f\) vs \(\omega\)); Eq. (139) sign already noted; \(\lambda_C\) vs \(\bar\lambda_C\) distinction matters for (234). | High |

### 4.5 Audit 21 — SYM-01–21 (SYM-13 figure excluded)

| ID | Finding | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| `21-SYM-01` | Eq. (147) sign | High → **Major** | **Duplicate** (of `02-F-03`) | Same SymPy expansion; confirmed. | High |
| `21-SYM-02` | Eq. (234) missing \(2\pi\) | High → **Major** | **Duplicate** (of `03-F-02`/audit 12) | Same; (233) vs (234) ratio \(2\pi\). | High |
| `21-SYM-03` | Signs in (100)/(112)/(115); cancellation | High → **Major** | **Duplicate** (of `02-F-02`/`02-F-07`; reconfirmed) | Same variation/Noether checks; g1/g3 signs in (100) correct, g2 wrong; (112) minus; (115) g3 flips. | High |
| `21-SYM-04` | Eqs. (9)/(247) dimensional typo | High → **Minor** (corrected) | **Partially validated** | Dimensional error is real: literal \((\sqrt{mc})^2=mc\) (momentum), intended \((\sqrt m\,c)^2\); but both occurrences are motivational/toy and obvious typos, not load-bearing. Audit 09/12 Low is appropriate; SYM-04 High is over-severity. | High |
| `21-SYM-05` | Eq. (23) vs (51)/(52) norm contradiction | High/Medium → **Medium** (corrected) | **Partially validated** | \(k_\mu k^\mu=\omega_0^2/c^2-k_y^2-k_z^2\), differing by \(-k_y^2-k_z^2\). But a local phase gradient in a nonlinear medium need not satisfy the free mass-shell; the cleaner defect is treating local \(k^\mu\) as aggregate \(K_i^\mu=(\omega_0/c,\mathbf 0)\) and silently dropping transverse components. “Contradicted High” is over-stated; Medium is the defensible normalized severity. | Medium–High |
| `21-SYM-06` | Phase-sign change and \(\omega\) redefinition (53)/(54)/(61)/(62)/(138)/(204) | Medium → **Medium** | **Validated** | §8 uses \(e^{+i\omega t}\); Fourier/Compton use \(e^{-i\omega t}\); (54) reuses \(\omega\) for \(\omega-\omega_0\). Algebra of each fixed convention is standard. | High |
| `21-SYM-07` | Eq. (57) missing \((2\pi)^{-2}\) | Low → **Minor** | **Validated** | Unnormalized (56) requires \((2\pi)^{-2}\) in (57); PDE derivations unaffected. | High |
| `21-SYM-08` | Eq. (102) middle expression duplicates \(F^{\mu\nu}\) | Low → **Minor** | **Validated** | Rendered p.48: \(\frac12(\partial_\mu\partial_\nu F^{\mu\nu}+\partial_\mu\partial_\nu F^{\mu\nu})\) should have \(F^{\nu\mu}\) in second term; final 0 correct. Corrects audit 10 row 102 “Correct.” | High |
| `21-SYM-09` | Eq. (100) omits \(1/\mu_0,\kappa\) vs (168) | Low/Medium → **Medium** | **Validated** | (100) definitely missing overall \(\mu_0\kappa\) relative to (168); (104) is correctly normalized as a current if Maxwell is \(\partial F=\mu_0J_M\) (see correction 3). | High |
| `21-SYM-10` | \(\rho_t\) charge density in (170) vs number density in (184)/(188) | Medium → **Medium** | **Validated** | (184) dimensionally requires \([\rho_t]=m^{-3}\); (170) defines it as charge density; (188) explicitly sets \(\rho_t=n_s\). Factor-\(q\) ambiguity affects coupling fit. | High |
| `21-SYM-11` | Eq. (198) \(R_\infty\) vs \(R_H\) | Medium → **Medium** | **Duplicate** (of `11-EQ-06`; reconfirmed) | Same numerical check. | High |
| `21-SYM-12` | Eq. (166) called spectral radiance; Fig. 3 scale | Medium → **Minor terminology only** (corrected) | **False positive** (as to Eq. 166) | Eq. (166) is the standard spectral energy density \(u_\nu\) and p.59 explicitly introduces \(B(\nu,T)\) as “spectral energy density”; the phrase “peak spectral radiance” is p.58 prose about the peak location. The Fig. 3 vertical scale is a real figure finding but excluded here. | High |
| `21-SYM-14` | Table 1 uncertainty/Table 2 \(m_e,\hbar\) provenance | Medium → **Medium** | **Validated** | Exact row values/SD verified; \(\pm3.9\) is scatter/truncation, not propagated error; Table 2 \(f_0=m_ec^2/h=123.559\) EHz uses \(m_e,\hbar\), and source MeV→Hz conversion uses \(h\), contrary to “independent of \(\hbar\)/mass.” | High |
| `21-SYM-15` | (213)/(217) missing \(1/c\); (223) phase/\(1/2\) | Low → **Minor** | **Duplicate** (of `12-EQ-01`/`12-EQ-05`) | Same; confirmed. | High |
| `21-SYM-16` | Eq. (185) coordinate | Low → **Minor** | **Duplicate** (of `11-EQ-08`) | Same. | High |
| `21-SYM-17` | Eq. (136) uses total \(E\) instead of \(E_0\) in \(O(v^2)\) term | Low → **Minor** | **Validated** | \(\gamma\approx1+v^2/(2c^2)\); coefficient is \(E_0\), so last equality should be \(E_0+E_0v^2/(2c^2)\); \(O(v^4)\) only, Eq. (137) unaffected. | High |
| `21-SYM-18` | Eq. (139) spatial sign | Low → **Minor** | **Duplicate** (of `11-EQ-01`) | Same. | High |
| `21-SYM-19` | Eq. (63) undefined operator; Eq. (84) free-index mismatch | Low → **Minor** | **Validated** | (63) \(\Box_{v_p(\mathbf x)}\) undefined; (84) first term free \(\mu\), second free \(\nu\); correct \(\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)=0\). | High |
| `21-SYM-20` | Eq. (60) undefined \(\beta,L\); Eq. (35) \(\theta_0=0\) | Low → **Minor** | **Validated** | (60) introduces \(\beta,L\) without definitions/dimensions; (35) equates \(\chi\theta=E_0\tau\) only for \(\theta_0=0\). | High |
| `21-SYM-21` | Public/mirror fine-structure claims | Medium → **Medium** | **Validated** | Root \(+1.5491\%\), not 1.2%; \(\delta\in[1.5,2]\) range \(-1.048\%\) to \(+11.480\%\), not \(-3\%/+7\%\); \(8/e^7\) is \(-0.031475\%\); “2 ppm” ambiguous absolute vs relative; W-domain failure confirmed. | High |

**Audit-21 report QA:** the bottom line references “SYM-21/22,” but only `SYM-21` is defined; `SYM-22` is a dangling reference.

### 4.6 Crosswalk-only equation defects (first-wave/09/10/01)

| Crosswalk row / equations | Finding | Prior → norm. | Verdict | Independent check / evidence | Conf. |
|---|---|---|---|---|---|
| 10, 13 | Linear-medium \(u,S\) for nonlinear EH; source term dropped from Poynting | High → **Major** | **Validated** | p.21 \(u=\frac12(E\cdot D+B\cdot H)\), \(S=E\times H\) is linear-medium; EH L is nonlinear; \(\partial_tu+\nabla\cdot S=0\) omits \(-J\cdot E\) despite (49). | High |
| 15 | Center-of-energy integral logarithmic divergence for Coulomb tail | Medium → **Medium** | **Validated** | \(T^{00}\sim r^{-4}\Rightarrow\int \lvert\mathbf x\rvert T^{00}d^3x\sim\int dr/r\); Eq. (16) inherits. | High |
| 23 | Rest-frame local \(k^\mu\) vs dispersion | High → **Medium** (corrected) | **Duplicate** (of `21-SYM-05`) | See above; local/aggregate conflation; no strict local mass-shell contradiction. | Medium–High |
| 31 | \(E=\chi\omega,\ p=\chi k\) from one-mode ratios | Medium → **Medium** | **Validated** | From (21)/(27) and (22)/(28) both sides scale identically; tautological for one mode; does not derive \(\chi\) or \(\hbar\). | High |
| 33 | \(\rho\propto T^{00}\) vs exact Coulomb flux at \(\bar\lambda_C\) | High → **Major** | **Validated** | With Coulomb \(T^{00}\sim r^{-4}\), energy outside \(\bar\lambda_C\) is \(\alpha m_ec^2/2=1.864\) keV \(=0.3649\%\) of rest energy; \(\rho\propto T^{00}\) assigns 0.365% of charge outside \(\bar\lambda_C\), conflicting with exact flux (6). | High |
| 37 | \(\psi=\sqrt\rho e^{i\theta}\) ansatz; claimed Lorentz invariance false | Medium → **Medium** | **Validated** | (33)/(37) define \(\rho,\theta\) in a preferred rest frame; \(T^{00}\) not scalar; no field equation solved to produce \(\psi\). | High |
| 40 | \(P_\mu=\partial_\mu S=\chi\partial_\mu\theta\) requires single-valued phase | Medium → **Medium** | **Validated** | Paper elsewhere emphasizes \(S^1\) topology/circulation; global gradient need not exist; \(\rho=0\) singular. | High |
| 63 | \(\Box_{v_p(\mathbf x)}\psi=0\) undefined | Medium → **Medium** | **Validated** | Position-dependent phase velocity inside d'Alembertian not defined; equivalence to Schrödinger asserted. | High |
| 65, 66, 67 | 1D \(\partial_x^2\) promoted to 3+1D \(\Box\) | Medium → **Medium** | **Validated** | (65)–(66) explicitly 1D; (67) replaces with \(\Box\) without justification; extends to (62) as new `W3-MATH-03`. | High |
| 103, 104 | Divergence/current inherited from (100) | Medium → **Medium** | **Validated** (inherited) | (103) algebraically follows printed (100); inherits wrong \(g_2\) sign and missing overall \(\mu_0\kappa\). (104) is correctly normalized as a current if \(\partial F=\mu_0J_M\); audit 10's “omits \(1/\mu_0\)” is a false positive (correction 3). | High |
| 148, 150–156, 159, 195–197 | Inherited sign chain from (147) | High → **Major** | **Duplicate** (of Eq. 147 finding) | Algebra follows printed (147); corrected (147) flips potential term. | High |
| 173 (+174–175, 189) | Decoherence drops positive \(N\kappa\mu_0g_1^2\phi\mathbb E[\psi^*\psi]/2\) term | High (A-30) → **Major** | **Validated**; prior audit 11/crosswalk status **corrected** | Rendered p.62 Eq. (173): second term set to zero; \(\lvert\psi\rvert^2\ge0\), random phases do not null it; only \(\phi=0\) or zero density would. (175) cancels common \(j_t^0\) only after this unjustified step; (189) inherits. | High |

**Other crosswalk Minor/Conditional rows checked (not re-scored above):** Eq. (8) nonrelativistic force law (Minor); Eq. (54) \(\omega\)-redefinition (Minor); Eq. (70) action-sign conflict with (35) (Minor); Eq. (84) free-index typo (Minor); Eq. (90) mixed-index \(F\) shorthand (Minor); Eqs. (116)–(118), (121) conditional gauge/steady-state steps (Minor); Eq. (120) unindexed \(\lambda\)/division (Minor); Eqs. (188), (192) carrier convention (Minor); Eqs. (209), (217) \(\partial a\)-term/prose caveats (Minor; covered by `12-EQ-03`/`12-EQ-04` and `W3-MATH-02`); Eqs. (240), (242) spherical-shell/Poincaré-stress assumptions (Minor); Eqs. (246), (250) core-constant \(\delta\) conventions (Minor). All were checked against the rendered pages and remain correctly labelled Low/Qualified/Conditional; none affects the Major/Medium conclusions.

---

## 5. Key prior findings and known non-errors

### 5.1 Eq. (147) and the c-factor non-error in (148)–(151)

**Rendered p.55, Eq. (147):**
\[
\left(\frac{\partial^2}{\partial t^2}-ig_1\phi\frac{\partial}{\partial t}-\frac{g_1^2\phi^2}{4}\right)\Psi e^{-i\omega_0t}
=\left[\frac{\partial^2\Psi}{\partial t^2}-i(2\omega_0+g_1\phi)\frac{\partial\Psi}{\partial t}
-\left(\omega_0-\frac{g_1\phi}{2}\right)^2\Psi\right]e^{-i\omega_0t}.
\]
`[DERIVED]` Expanding with SymPy:
\[
\left(\partial_t^2-ig_1\phi\partial_t-\tfrac14g_1^2\phi^2\right)\Psi e^{-i\omega_0t}
=e^{-i\omega_0t}\left[\ddot\Psi-i(2\omega_0+g_1\phi)\dot\Psi-\left(\omega_0+\tfrac12g_1\phi\right)^2\Psi\right].
\]
The printed \(\Psi\) coefficient is \(-\omega_0^2+\omega_0g_1\phi-\frac14g_1^2\phi^2\); the correct one is \(-\omega_0^2-\omega_0g_1\phi-\frac14g_1^2\phi^2\); difference \(-2g_1\omega_0\phi\). **Validated Major.**

**Non-error confirmed:** Eqs. (148), (150), (151) contain the correct \(1/c^2\) and \(\chi/(2m)=1/(2\omega_0)\) factors; no \(c\) factor is dropped. Eq. (151) multiplication by \(\chi/(2m)\) converts \(1/c^2\to1/(2\omega_0)\) using \(mc^2=\chi\omega_0\). The downstream potential sign in (155) is inconsistent with the stated \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) convention, as claimed.

### 5.2 Eq. (234), Eq. (232), and the Compton chain

- **Eq. (232)** `[OBSERVED]` p.84: \(\frac{1}{\omega'_\gamma}-\frac{1}{\omega_\gamma}=\frac{1}{\omega_0}(1-\cos\theta)\); `[DERIVED]` dividing (231) by \(\omega_\gamma\omega'_\gamma\omega_0\) gives this exactly. **Correct.**
- **Eq. (233)** \(\lambda'_\gamma-\lambda_\gamma=\frac{2\pi c}{\omega_0}(1-\cos\theta)\); substituting \(\omega_0=mc^2/\chi\) gives \(\frac{2\pi\chi}{mc}(1-\cos\theta)=\frac{h}{mc}(1-\cos\theta)=2.4263102\times10^{-12}\) m.
- **Eq. (234)** prints \(\frac{\chi}{mc}(1-\cos\theta)=3.8615927\times10^{-13}\) m (reduced Compton wavelength). **Validated Major; missing \(2\pi\).**
- **Eq. (238)** \(\omega_0=2\pi c/\lambda_C\) is consistent only with unreduced \(\lambda_C=h/(mc)\); using (234)'s \(\lambda_C\) would give \(2\pi\omega_0\). Confirms the error is localized to (234).

### 5.3 Maxwell/Proca and Noether signs: (100)/(112)/(114)/(168)/(169)/(190)

`[OBSERVED]` Eq. (97):
\[
L_{\text{int}}=g_1\frac{i}{2}A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)
+g_2A_\mu A^\mu\psi^*\psi+g_3(\partial_\mu A^\mu)\psi^*\psi.
\]
`[DERIVED]` Varying \(L_f+\kappa L_{\text{int}}\) with \(g_2=g_1^2/4\), \(g_3=0\):
\[
\frac{1}{\mu_0}\partial_\mu F^{\mu\nu}
=\kappa\left(g_1j^\nu-2g_2A^\nu\rho\right)
=\kappa g_1j^\nu-\frac{\kappa}{2}g_1^2A^\nu\rho.
\]
- Printed **Eqs. (100), (168), (169), (190)** have \(+2g_2\), \(+\frac{\kappa}{2}g_1^2\), and \(+\frac{q^2}{m}\rho A^\nu\): **wrong sign**. Static scalar sector would be anti-screened; corrected sign is required for screening/London. **Validated Major.**
- `g1` and `g3` signs in (100) are correct relative to (97); (100) omits overall \(1/\mu_0\) and \(\kappa\) (see SYM-09).
- **Noether current:** \(\Pi^\mu=\partial^\mu\psi^*+\frac{i}{2}g_1A^\mu\psi^*\), \(\Pi^{*\mu}=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi\); SymPy gives
\[
j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho.
\]
Printed (112) has \(+g_1A^\mu\rho\) (and, newly noted, \(\partial_\mu\) lower index). (113)/(114) follow printed sign; corrected conservation gives \(g_1\partial_\mu j^\mu=+\frac12g_1^2\partial_\mu(A^\mu\rho)\). The \(g_2\) coefficient in (115) is unchanged by cancellation; the \(g_3\) sign flips (`10-EQ-04`/SYM-03). **Validated Major for (100)/(112); Medium for (114)/(115).**
- **Spatial (179)/(191)** use the physical London minus sign and are consistent with the corrected covariant equation; they are not defective.

### 5.4 Eq. (198): \(R_\infty\), not \(R_H\)

`[OBSERVED]` p.71 Eq. (198): \(R_H=\frac{me^2g_1^2}{256\pi^3\epsilon_0^2c\chi}\). With \(g_1=2e/\hbar,\chi=\hbar\):
\[
R=\frac{m_ee^4}{64\pi^3\varepsilon_0^2\hbar^3c}=1.0973731568\times10^7\ \mathrm{m^{-1}}=R_\infty,
\]
whereas \(R_H=R_\infty m_r/m_e=1.096775834\times10^7\ \mathrm{m^{-1}}\). The paper's own p.68 says the Rydberg formula requires reduced mass. **Validated Medium.** Additionally (GAP-17), fixing \(g_1=2e/\hbar\) and the true \(R_H\) gives \(\chi=\hbar R_\infty/R_H=1.000544617\hbar\), not a verification of both parameters.

### 5.5 Eq. (213), (223), (235), (247)

- **Eq. (213)** p.81 prints \(S^\mu=(\omega_0+\omega,\mathbf k)\). With \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\), \(\phi_i=-\omega_0t\), \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\):
  \[
  \partial^\mu\phi_f+\partial^\mu\phi_i=\left(-\frac{\omega_0+\omega}{c},-\mathbf k\right),
  \]
  so Eq. (210)'s \(-i(\partial^\mu\phi_f+\partial^\mu\phi_i)\) requires \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\). **Validated Medium.**
- **Eq. (223)** exact product-to-sum includes \(\frac12\) and \(+\zeta\) in the difference branch; printed omits both. Frequency/wavevector labels unchanged. **Validated Minor.**
- **Eq. (235)** \(\omega'_\gamma/\omega_\gamma=1/[1+(\omega_\gamma/\omega_0)(1-\cos\theta)]\). For \(\omega_\gamma\ge0\), denominator \(\ge1\); at \(\omega_\gamma=\omega_0\), ratio \(=1/(2-\cos\theta)\in[1/3,1]\). The only finite pole is at negative \(\omega_\gamma\). **Validated Minor; “pole” claim false.**
- **Eq. (247)** literal \((\sqrt{mc})\cdot(\sqrt{mc})=mc\), a momentum; intended \((\sqrt m\,c)^2=mc^2\). **Validated Minor (same as Eq. 9).**

### 5.6 Eqs. (253)–(256): algebra correct, model circular/fitted

- **Eq. (253)** \(R=\beta\bar\lambda_C,\ a=\kappa\alpha R\). With \(\beta=\kappa=1\), \(a=\alpha\bar\lambda_C=r_e\) using (243)/(245): measured \(\alpha\) is inserted into the geometry. **Major circularity.**
- **Eq. (254)** \(m_{\rm pred}/m=\frac{2\pi\alpha\gamma^2}{\beta}[\ln(8/(\kappa\alpha))-\delta]\): algebra exact from (251)–(253). **Model under-specified/circular, not an algebra error.**
- **Eq. (255)** exact evaluation at \(\beta=\kappa=1,\gamma=2,\delta=1.615,\alpha=0.0072973525643\):
  \[
  \frac{m_{\rm pred}}{m}=0.987564585654=98.7564586\%.
  \]
  This rounds to **98.76%**, not the printed 98.75% (truncation; new Minor). \(\gamma=2\) is fitted and rejected in the next paragraph; not a prediction.
- **Eq. (256)** \(\frac1\alpha=-\frac{2\pi\gamma^2}{\beta}W_{-1}(-\frac{\beta\kappa e^\delta}{16\pi\gamma^2})\): algebra exact. For \(\gamma=2,\delta=1.615\), \(W_{-1}\) argument \(-0.025006663\), \(1/\alpha=134.945552\) (+1.549% vs CODATA). For physical \(\gamma=1/(2\pi)\), argument \(-3.94889<-1/e\): **no real root**. Sensitivity: \(\delta=1.5\to\alpha\) −1.048%; \(\delta=2\to+11.480%\), so “minute” is false. **Major model/domain failure; algebra correct.**

### 5.7 Eq. (4), Eq. (5), Eq. (232): known non-errors

- **Eq. (4)** p.18: \(\mathcal L=\varepsilon_0\mathcal F+\frac{\alpha}{90\pi}\frac{\varepsilon_0}{E_c^2}[4\mathcal F^2+7\mathcal G^2]+\cdots\), \(\mathcal F=\frac12(E^2-c^2B^2)\), \(\mathcal G=c\mathbf E\cdot\mathbf B\). `[DERIVED]` With \(E_c=m^2c^3/(e\hbar)\) and \(\alpha=e^2/(4\pi\varepsilon_0\hbar c)\), the coefficient equals \(2\alpha^2\varepsilon_0^2\hbar^3/(45m^4c^5)\); numeric CODATA ratio \(1.0000000013\) (rounding-limited). **Correct.**
- **Eq. (5)** \(eE_c\bar\lambda_c=m_ec^2\): numeric \(eE_c\bar\lambda_c/(m_ec^2)=1.000000000000000\). **Correct.**
- **Eq. (232)** algebra from (230)/(231) exact. **Correct.**

---

## 6. Corrections to prior audit reports

1. **Audit 11 row 173 and `EQUATION_CROSSWALK` row 173 (status “OK/Correct”): incorrect.** Eq. (173) is not generally correct: its second equality drops \(N\kappa\mu_0(g_1^2/2)\phi\mathbb E[\psi^*\psi]\), a positive-definite term for \(\phi\ne0\). Random phases/decoherence do not make \(|\psi|^2\) vanish. Normalized severity **Major** (A-30). Eqs. (174)–(175) are algebraically conditional on this step; (189) inherits via (175).
2. **Audit 10 row 102 (“Correct”; “intermediate display is schematic but valid”): incorrect.** The middle expression \(\frac12(\partial_\mu\partial_\nu F^{\mu\nu}+\partial_\mu\partial_\nu F^{\mu\nu})\) should use \(F^{\nu\mu}\) in the second term; final zero is correct. `21-SYM-08` is right: **Minor typo**.
3. **Audit 10 row 104 (“omits the \(1/\mu_0\) normalization implied by (95)”): false positive/imprecise.** Eq. (104) defines \(J_M^\mu=\kappa(\dots)\). With the paper's Maxwell convention \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\) (Eq. 49), a current correctly carries no \(1/\mu_0\); the missing overall \(\mu_0\kappa\) is in Eq. (100). The inherited \(g_2\) sign defect in (104) remains valid.
4. **Audit 10/21 transcriptions of (112)/(113):** the rendered PDF prints lower-index \(\partial_\mu\) with upper \(j_N^\mu,A^\mu\); prior audits transcribed \(\partial^\mu\). **New Minor `W3-MATH-01`.**
5. **Audit 10 row 100 / audit 02 F-12:** Eq. (100) omits overall \(1/\mu_0\) and \(\kappa\) relative to (168) — confirmed; keep as normalization part of the Major sign finding, not a separate Major.
6. **`21-SYM-04` severity:** Eqs. (9)/(247) dimensional typo is real but **Minor**, not High; audit 09/12 Low is the appropriate normalization.
7. **`21-SYM-05` / Crosswalk row 23 severity:** the norm identity is exact, but “Contradicted High” over-states a direct contradiction with (51). A local phase gradient in a nonlinear medium need not satisfy the free mass-shell; the real defect is unproved local-to-aggregate identification and dropping \(k_y,k_z\). Normalized **Medium**.
8. **`21-SYM-12` as an Eq. (166) defect:** false positive. Eq. (166) is standard spectral energy density \(u_\nu\), introduced as “spectral energy density \(B(\nu,T)\)” on p.59; “peak spectral radiance” on p.58 is prose about the peak location, not Eq. (166). The Figure 3 scale remains a figure finding (excluded here).
9. **Audit 21 dangling `SYM-22`:** bottom line cites “SYM-21/22” but only `SYM-21` exists. Report QA only.
10. **`21-SYM-21`/audit 12 Eq. (255):** audit 21 row 115 says “printed 98.75% correct”; exact is 98.7564586% → **98.76%** at two decimals. Printed 98.75% is a truncation. New Minor `W3-MATH-04`.
11. **Audit 11 Eq. (162) framing:** Eq. (162) itself is the correct Wien displacement law; the defect is the preceding derivation sentence differentiating \(B(\nu,T)\) instead of \(B_\lambda\). Treat as **Partially validated Minor** rather than a formula error.
12. **`11-EQ-07` carrier argument:** the ambiguity is real, but the exact factor depends on whether \(q,m,n_s\) denote electrons or pairs; state the convention before claiming a contradiction. **Partially validated Minor/Medium.**
13. **Crosswalk row 102 / 136 status caveat:** row 102 is a typo (`SYM-08`), row 136 has the \(E\)-vs-\(E_0\) slip (`SYM-17`); their initial “Correct” labels are only tenable as initial-classification snapshots, not as present status.
14. **Audit 21 `SYM-09` / Eq. (104):** SYM-09 is correct that (100) omits \(1/\mu_0,\kappa\); do not extend that statement to (104) (see correction 3).

---

## 7. New findings — W3-MATH

### W3-MATH-01 — **Minor** — Index-height inconsistency in Eqs. (112) and (113)

**Location:** p.50, Eqs. (112)–(113). **Confidence:** High.
**Evidence (`[OBSERVED]` rendered p.50):**
\[
j_N^\mu = i(\psi\partial_\mu\psi^*-\psi^*\partial_\mu\psi)+g_1A^\mu\rho \qquad (112)
\]
and (113) repeats \(\psi\partial_\mu\psi^*-\psi^*\partial_\mu\psi\).
**Analysis (`[DERIVED]`):** The left side \(j_N^\mu\) and \(A^\mu\) carry upper \(\mu\), while the derivative is printed with lower \(\mu\). Eq. (47) defines \(j^\mu=\frac i2(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\) with upper \(\partial^\mu\), and Eq. (111) has \(j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)\). The displayed identification \(g_1\frac i2(\psi\partial_\mu\psi^*-\psi^*\partial_\mu\psi)=g_1j^\mu\) in (113) is therefore not covariant as printed.
**Correction:** Replace \(\partial_\mu\) by \(\partial^\mu\) in (112) and (113). This does not change the sign finding (\(-g_1A^\mu\rho\)); it is a separate notation defect.

### W3-MATH-02 — **Minor** — Missing free index on \(A\) in Eqs. (210) and (214)

**Location:** p.81, Eqs. (210), (214), and the prose “define \(A=(\psi_i\partial^\mu\psi_f^*-\psi_f^*\partial^\mu\psi_i)\).” **Confidence:** High.
**Evidence (`[OBSERVED]` rendered p.81):**
\[
A=\psi_i\psi_f^*\left[\frac{\partial^\mu\rho_f}{2\rho_f}-\frac{\partial^\mu\rho_i}{2\rho_i}
-i(\partial^\mu\phi_f+\partial^\mu\phi_i)\right]\qquad (210)
\]
and
\[
A=\sqrt{\rho_i\rho_f}e^{i\Phi}\left[R^\mu+iS^\mu\right]\qquad (214).
\]
**Analysis (`[DERIVED]`):** The bracket in (210) and the vector in (214) carry a free \(\mu\); \(A\) is used as a four-vector component in (209)/(216) (\(j_{if}^\mu\)). As printed, \(A\) is dimensionless/scalar on the left and a vector component on the right. No numerical or sign error results when \(A\) is read as \(A^\mu\).
**Correction:** Write \(A^\mu\) in (210), (214), and the defining prose.

### W3-MATH-03 — **Minor** — 1D-to-3D promotion already at Eq. (62)

**Location:** p.34–35, Eqs. (56)–(62). **Confidence:** High.
**Evidence (`[OBSERVED]`):** §9.2 begins with the 1D flexural equation \(\eta_{tt}+\alpha\eta_{xxxx}=0\) (59) and its 1D Fourier transform (56)–(61); p.34 then invokes \(k^2\to-\nabla^2\), and Eq. (62) prints
\[
i\frac{\partial\psi}{\partial t}=-\frac{\chi}{2m}\nabla^2\psi .
\]
**Analysis (`[DERIVED]`):** The Fourier derivation used a single spatial coordinate \(x\); replacing \(k^2\) with the 3D Laplacian \(\nabla^2\) is an unstated 3D generalization. This is the same gap previously flagged for Eqs. (65)–(67) (`01-F-15`/`A-16`), but it occurs earlier, at (62). The algebra in 3D is standard once assumed.
**Correction:** State the 3D generalization explicitly at (62) (or retain \(\partial_x^2\) until a 3D ansatz is introduced), and cite the assumption in Eqs. (65)–(67).

### W3-MATH-04 — **Minor** — Eq. (255) numerical truncation

**Location:** p.97, Eq. (255). **Confidence:** High.
**Evidence (`[OBSERVED]`):** Eq. (255) prints \(m_{\rm pred}/m=98.75\%\). `[DERIVED]` With \(\beta=\kappa=1,\gamma=2,\delta=1.615,\alpha=0.0072973525643\):
\[
\frac{m_{\rm pred}}{m}=2\pi\alpha\gamma^2\left[\ln\frac{8}{\alpha}-\delta\right]
=0.987564585654=98.7564586\%.
\]
**Analysis:** To two decimal places this is **98.76%**, not 98.75%; the printed value is a truncation. The difference (0.0065 percentage points) has no effect on the paper's rejection of the toy-ring model or on the \(\alpha\) root.
**Correction:** Print 98.76% or state that 98.75% is a truncation. Prior audit 21's “printed 98.75% correct” should be adjusted.

---

## 8. Residual hunt and coverage notes

### 8.1 Ranges with no new defect found beyond those above

- **Eqs. 4–5:** coefficient and numerical identities correct. No new defect.
- **Eqs. 9–15:** Eq. (9) known typo; (10)/(13) known nonlinear/source defect; (11)-(12) definitions; (14) definition; (15) known divergence. No new defect.
- **Eqs. 23–33:** (23) local/aggregate issue; (24)–(30) standard boost algebra; (31) tautological identity; (32) standard wave equation; (33) Coulomb-tail inconsistency. No new defect.
- **Eqs. 42–67:** (42)–(49) current/Maxwell algebra verified; (50)–(55) dispersion verified; (56)/(57) normalization; (58)–(61) Fourier/flexural algebra verified; (62) 1D→3D new Minor; (63) undefined; (64)–(67) known 1D→3D and KG form. No new sign/factor defect in the verified algebra.
- **Eqs. 75–99:** formal partition (75)–(78), Maxwell action (79)–(85), KG Lagrangian (86)–(89), order counting (90)–(91), product-rule identities (92)–(94), duplicates (95)–(96), \(L_{\text{int}}\) (97), total \(L\) (98), \(F^2\) expansion (99) verified (SymPy). No new defect.
- **Eqs. 100–135:** sign/normalization findings (100), (103)/(104), (112)–(115); (101)–(102) minor; (105)–(111) variation/Noether algebra correct; (116)–(121) conditional/notation; (122)–(135) minimal-coupling chain verified including \(D_\mu D^\mu\) expansion. New Minor: index height in (112)/(113). No new factor error.
- **Eqs. 136–198:** (136) \(E\)-vs-\(E_0\) Minor; (139) spatial sign; (147) Major chain; (148)–(151) c factors correct; (152) \(\mathcal O\)-notation imprecise (already noted by audit 11); (153)–(159) algebra verified; (160)–(167) known blackbody/peak issues; (168)/(169) Major; (170)–(175) algebra but (173) Major and (175) conditional; (176)–(193) London/Proca algebra verified (with carrier/density caveats); (194)–(197) inherited; (198) Medium. No new Medium+.
- **Eqs. 199–256:** (199)–(206) standard/ansatz; (207)–(209) normalization/\(\partial a\); (210)/(214) new Minor index; (211)–(212) correct; (213) Medium; (215)–(221) correct (given 213); (222)–(238) Compton algebra with known 223/229/234/235 issues; (239)–(245) standard/numerically correct; (246)–(252) conditional/analogy; (253)–(256) model/circular, algebra exact; (255) new Minor rounding. No new Medium+.

### 8.2 Cross-reference and domain checks

- Cross-references in 136–198 checked: 147/148→144; 151→150; 155→134/135; 156→154; 157–159→156/62; 168→121/100; 173→169; 181→42; 184→183; 188→184/187; 189→175/188; 190→168; 191→179/189; 192→42; 195–197→156; 198→197. All point to intended relations.
- Cross-references in 199–256: the known slip is Eq. (229)'s “via (223)” for (222); no new wrong pointer found.
- Domain/boundary issues: Eq. (15) center-of-energy; Eq. (63) undefined operator; Eqs. (62)/(65)–(67) 1D→3D; Eq. (120) division by possibly zero \(A^\nu\rho\); Eq. (185) boundary coordinate; Eq. (212) requires \(\rho_i,\rho_f\ne0\); Eq. (213) four-vector units; Eq. (223) branch phase; Eq. (235) positive-frequency domain; Eq. (256) Lambert-\(W\) real-domain failure. All known or new Minor as noted.
- **No new factor-of-\(2\pi\), \(c\), or \(\hbar\) error** was found in the load-bearing equations beyond Eq. (234), Eq. (213), Eq. (223)'s phase factor, and the known normalization omissions. Equations (148)–(151) retain all \(c\) factors; Eq. (232) is exact; Eq. (4) EH coefficient is exact.

### 8.3 Status ledger notes relative to `EQUATION_CROSSWALK`

`EQUATION_CROSSWALK` correctly contains 256/256 equations and its tallies sum to 256. Its status column is an initial-classification snapshot. Recommended overrides for any future consolidated ledger:
- Row 102: Correct → **Minor typo** (middle \(F^{\mu\nu}\) vs \(F^{\nu\mu}\)).
- Row 136: Correct → **Minor** (\(E\) vs \(E_0\)).
- Row 139: Error/Minor (already).
- Row 173: Correct → **Major error/contradiction**; rows 174–175 conditional; 189 conditional/inherited.
- Row 23: Contradicted High → **Medium** (local/aggregate conflation).
- Rows 9, 247: Typo/Error Low → **Minor** (consistent).
- Row 166: Correct (formula standard \(u_\nu\)); **not** a radiance formula defect.
- Row 255: Fit Medium; note numerical truncation.
This report does **not** alter the published crosswalk tallies; it records the overrides for downstream report consistency.

---

## 9. Confidence and remaining gaps

**Confidence.**
- **High** for arithmetic, local algebra, signs, index/definition checks, page/equation mapping, and numerical evaluations (SymPy/mpmath outputs reproduced).
- **High** for the key Major findings: (147), (234), (100)/(112)/(114)/(168)/(169)/(190), (198), (213), (223), (235), (247), (253)–(256) model status, Eq. (173) drop, and the four new Minor findings.
- **Medium** for derivation-status/severity judgments that depend on the paper's intended conventions (e.g., Eq. 23 local vs aggregate; Eq. 104 current normalization; carrier \(q,m,n_s\) convention; GAP-13 normalization overlap; GAP-18 screening profile).
- **Medium–High** for audit-16 foundational GAPs 02–07/19–20: these identify missing derivations/consistency conditions rather than proving no future completion exists.

**Gaps / not done.**
- No author LaTeX/source was available; exact typography was read from rendered PDF pages and `pdftotext -layout` cross-checks.
- The claimed dimension-6 enumeration (“7 monomials / 4 terms / 3 parameters”) remains `[UNVERIFIED]`; the incompleteness of the basis and the omitted gauge-invariant operators are `[DERIVED]/[OBSERVED]`.
- No full independent re-derivation of the Schrödinger eigenvalue solutions leading to (198) was attempted; the final coefficient was checked algebraically against \(R_\infty\) and numerically against CODATA.
- Figure-only findings (Figure 2 worldtube, Figure 3 vertical scale, Figure 6 Balmer labels) and citation/history findings were not re-litigated, per scope; `SYM-13` is therefore excluded from the verdict tally.
- Public-claim timestamps/logs and external literature were not re-searched; numerical checks used the supplied PDF and CODATA inputs.
- The unspecified nonlinear/nonlocal \(\Phi\) action and soliton solution remain absent from the artifact; stability, unitarity, energy conditions, and the UV completion cannot be settled from the available equations and are recorded as gaps, not as new findings.

**Summary.** The third-wave pass finds **no new Critical/Major/Medium equation defect** and **no false positive among the core prior high-severity algebra findings**. It adds four Minor residual items (`W3-MATH-01`–`04`) and corrects several report-level classifications and one prior false-positive normalization claim. The prior mathematical NO-GO basis remains intact.
