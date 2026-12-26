# 45 — Wave-9 Source Closure and Claim-Completeness Verification

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 9 — final residual-gap and claim-completeness pass)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo 18109461; 104 pp.); the 4,199-row permissioned Bluesky mirror; public X captures.  
**Scope:** close the remaining source gaps (Figure 4, 3.6% formula, Peacock thesis, `[7]`), and verify that every abstract claim, numbered equation, section, and public claim has an audit mapping.  
**Evidence labels:** `[OBSERVED]` retrieved source or direct inspection; `[DERIVED]` independent check; `[UNVERIFIED]` inaccessible.

---

## 1. Bottom line

- **No new Critical, Major, Medium, or Minor finding.** Register remains **355 active rows: 16 Critical / 78 Major / 138 Medium / 123 Minor**.
- **G-03 closed:** Figure 4 is a direct copy of the graph on p. 820 of H. Kamerlingh Onnes, *Communications from the Physical Laboratory of the University of Leiden* No. **124c** (1911; KNAW Proc. 14 II, 818–821). Confirms existing `13-FT-04` (missing source citation, low-quality scan, decimal commas).
- **G-06 formula recovered:** the missing 3.6% image is \(E \approx \frac12 \rho \Gamma^2 R(\ln(8R/a)-C)\), a classical thin-core vortex-ring energy formula. No definitions/substitution are supplied; the 3.6% mass claim remains unreproducible and is already covered by `20-INV-13` / `W4-PUB-09` (Medium).
- **Peacock `[38]` body retrieved:** the thesis argues that **no-signalling proofs** are circular/question-begging; the paper's footnote applies this to collapse/causality more broadly. Confirms existing `15-CIT2-02` (Minor).
- **Bohm `[7]`:** first edition is Prentice-Hall 1951; the paper's 1955 citation is a later printing. No correction needed beyond bibliography style.
- **Inner-claim coverage:** all 8 abstract claims, 256/256 equations, 76/76 sections, and C-01–C-22 public claims have a verdict in the prior audits; the cross-reference scan finds no citation above `[82]` and no equation reference above Eq. (236).

---

## 2. Figure 4 exact provenance (closes G-03)

The graph on paper p. 63 is identical to the figure in:

> H. Kamerlingh Onnes, “Further experiments with liquid helium. G. On the electrical resistance of pure metals etc. VI. On the sudden change in the rate at which the resistance of mercury disappears,” *Communications from the Physical Laboratory of the University of Leiden* No. 124c; *Proceedings of the Royal Netherlands Academy of Arts and Sciences* 14 II, 818–821 (1911).

The figure is on printed p. 820 (the fourth PDF page of the KNAW scan, retrieved via the Internet Archive copy of `dwc.knaw.nl/DL/publications/PU00013242.pdf`). Exact URLs and SHA-256 hashes are recorded in [`sources/wave9-source-notes.md`](../sources/wave9-source-notes.md). It has the same axis range and hand annotations as the paper:

- x-axis: 4.00, 4.10, 4.20, 4.30, 4.40 (temperature scale in K, unlabelled);
- y-axis: 0.00–0.15 Ω in 0.025 steps (printed with decimal commas);
- handwritten “Hg” and “\(10^{-5}\Omega\)” annotations;
- a drop at 4.19–4.20 K.

The paper's p. 62 wording “a scan of the original result” is therefore accurate, and the missing reference is **Comm. Leiden No. 124c**. This resolves `G-03`; it does not add a row because **`13-FT-04`** already records the missing citation, low resolution, unlabelled axes, and Dutch decimal commas.

For historical context: Comm. 120b (April 1911) reported earlier mercury measurements without this graph; Comm. 124c (November 1911) is the paper reporting the abrupt disappearance. The caption “first observation of superconductivity” is a conventional description of the 1911 Leiden result, not a claim about a different experiment; no new finding.

---

## 3. The 3.6% formula image (closes G-06 as a recovery; finding remains `20-INV-13`)

The mirror post `3makfbzvzhk2c` is a reply in the thread ending at `3makfbtv2ns2c`. The public Bluesky API returns the parent posts with image URLs; the images were retrieved from the public CDN (hashes in [`sources/wave9-source-notes.md`](../sources/wave9-source-notes.md)):

- `bafkreidl6uyk53xhmwvk6xyeurifn7zxkosizu44sosgspwe2o2fvith74` — Hopf-fibration illustration;
- `bafkreibgsobts7vp57yztxrsv6ad44cp4fxkjiovlbzbh7h3lk32bzrt4e` — toroidal coil photo;
- `bafkreigtqygtp7fxmi4pdiqvtdolblfzcjiuatl6vv3bbbc5thydazrlmi` — formula
  \[
  E \approx \tfrac{1}{2}\,\rho\,\Gamma^2\,R\bigl(\ln(8R/a)-C\bigr);
  \]
- `bafkreidf2x5euz3w7jsjuziftsmrerekw4riajtw2qvvgypfska5zc5go4` — \(8/e^7 \simeq \alpha\).

The formula image is the standard thin-core **vortex-ring energy** form (with density \(\rho\), circulation \(\Gamma\), ring radius \(R\), core radius \(a\), and core constant \(C\); for a uniform core \(C=7/4\)). It is not the paper's Eq. (254), which is the toroidal inductance/capacitance model. The thread supplies no values or definitions for \(\rho,\Gamma,C\), says the outer \(R\) must be replaced by \(\lambda_C/(4\pi^2)\), and gives no substitution producing 3.6%. It therefore remains unreproducible.

The companion `8/e^7` post is the known numerical coincidence:

- \(8/e^7 = 0.007295055724\ldots\)
- CODATA \(\alpha = 0.0072973525643\ldots\)
- relative error \(-0.03147\%\) (matches “0.03%”).
- \(\ln(8/\alpha_{\rm CODATA}) = 6.999685\), rounded to 7; rearranging \(\ln(8/\alpha)=7\) gives \(\alpha=8e^{-7}\) as a tautology.

The paper's own evaluated mass ratio, Eq. (255), is 98.756% (1.24% low), not 3.6%; no 3.6% formula appears in the paper. Existing findings **`20-INV-13`** (Medium) and **`W4-PUB-09`** (duplicate cross-reference) cover the claim. G-06 is closed as a **source-recovery** item; the finding is unchanged.

---

## 4. Peacock `[38]` and Bohm `[7]` verification

- **Peacock (1991):** retrieved the cleaned 2019 PDF of Kent A. Peacock, *Peaceful Coexistence or Armed Truce? Quantum Nonlocality and the Spacetime View of the World* (PhD thesis, University of Toronto, 1991). The abstract and §2.6 argue that standard proofs of the no-signalling theorem are “essentially circular” or question-begging. The paper's footnote 16 at p. 29 says “standard line of argumentation inevitably leads to circular definitions or contradictions [38]” in a discussion of measurement collapse and causality. That is not the thesis's specific target (no-signalling proofs), so **`15-CIT2-02`** (Minor) is confirmed, not expanded.
- **Bohm `[7]`:** library catalogs confirm the first edition is Prentice-Hall 1951 (Prentice-Hall physics series); 1955 is a later printing. The paper's 1955 citation is a valid printing year; no finding.

---

## 5. Inner-claim completeness matrix

### 5.1 Abstract claims

| Abstract claim | Paper location | Audit findings | Verdict |
|---|---|---|---|
| “Through a process of elimination, the sole physically and logically permissible ontology … vortex-type solitons” | p. 1 | `B-01`, `B-02`, `A-01`, `E-02` | Eliminated alternatives incomplete; soliton not constructed; process not exhaustive. |
| Effective-mass kinematics; Planck and de Broglie relations derived | pp. 1, 23–26 | `A-02`, `A-09` | Conditional identities; \(\chi\) is defined, not derived; momentum averaging not proved. |
| \(\chi\) becomes a constant ratio via Lorentz invariance alone | pp. 1, 23–25 | `A-02` | \(\chi=E_0/\omega_0\) is a rest-frame ratio; identification \(\chi=\hbar\) is fitted. |
| Equation of motion for the soliton follows, Lorentz- and gauge-invariant | pp. 1, 33–38, 52–56 | `A-01`, `A-10`, `A-39` | No nonlinear soliton equation/solution; KG/Schrödinger are linear source-free kinematics. |
| “Most general second-order Lagrangian” plus constraints yields London and KG | pp. 1, 44–52 | `A-03`, `A-23`, `A-24`, `16-GAP-01` | Operator basis incomplete, field normalization wrong, uniqueness fails, signs/constraints defective. |
| Nonrelativistic limit recovers Schrödinger equation “without the introduction of quantum postulates” | pp. 1, 54–56 | `A-04`, `A-25`, `A-39` | Static electrostatic/positive-frequency assumptions; no Born rule/measurement/spin; hidden inputs. |
| Foundational experiments receive analysis; fresh treatment of Compton scattering | pp. 1, 58–87 | `A-31`, `A-32`, `A-33`, `D-06` | Blackbody restates Planck; Compton sign/factor errors; rest-frequency claim is a kinematic consistency check. |
| “The rest frequency of the electron proves measurable independently of \(\hbar\)” | pp. 1, 84–87 | `A-33`, `D-06` | Inversion is algebraically independent of \(\hbar\), but inputs/comparison use \(h,m_e,\hbar\); error bars understated. |

All eight abstract claims have existing findings; none is newly uncovered.

### 5.2 Structural completeness (checked by `checks/verify_wave9_sources.py`)

- **Equations:** 256/256 numbered equations present once; no missing/duplicate rows.
- **Sections:** 76/76 crosswalk rows (68 TOC entries + Appendix A/B/C, three Appendix C subheadings, Epilogue, References).
- **Public claims:** C-01–C-22 all have claim-register entries and audit-37 verdicts; C-18 is the public internal-circulation/envelope wording issue already assessed there (it is not an independent paper defect).
- **Cross-references:** maximum bracket citation index in the body is 82; maximum equation reference is 236; no out-of-range pointer found.
- **Claim count:** 355 active normalized rows = 16 Critical / 78 Major / 138 Medium / 123 Minor (raw row counts with overlap caveat).

---

## 6. Residual gaps (unchanged)

| ID | Status |
|---|---|
| G-01 | `[76]` Marshall & Santos (1988) full text closed-access; content of the specific source-relaxation claim `[UNVERIFIED]` |
| G-02 | dimension-6 operator list/code for the claimed 7/4/3 enumeration not supplied; `W7-OP-01` counterexample stands |
| G-07 | full X timeline/edit history inaccessible |
| G-08 | no soliton solution or nonlocal kernel supplied |
| G-09 | “one part in \(10^{18}\)” mass constancy unsupported by cited Huntemann bound; existing Major `00 F-12` |
| G-10 | some historical/philosophical secondary sources remain secondhand |
| G-11 | deleted X timeline material unavailable |
| G-12 | Campion `[71]` data rows still unretrieved (TCD PDF timeout) |

G-03, G-04, G-05, and G-06 are now resolved at the source-provenance level (G-06 formula recovered; the underlying 3.6% claim remains unverified under `20-INV-13`).

---

## 7. Verdict

**NO-GO unchanged.** No new finding; no count change. The accessible paper, equation, section, citation, and public-claim surfaces have been audited exhaustively; remaining uncertainty is confined to external access limits and author-supplied missing data.
