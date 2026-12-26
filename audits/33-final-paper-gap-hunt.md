# 33 — Final Paper-Wide Red-Team Gap Hunt

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 4, final paper-wide gap hunt)
**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104-page PDF; public claims C-01–C-22 and the third-party Bluesky mirror are context only.
**Scope:** Full paper-wide gap hunt across all 104 pages: §§1–12, Figures 1–8 and Tables 1–2, Appendices A–C, Epilogue, and references [1]–[82]. Compared against [`VALIDATED_ISSUE_REGISTER.md`](../VALIDATED_ISSUE_REGISTER.md) and audits [`00`](00-foundations-ontology.md)–[`30`](30-redteam-provenance-validation.md), plus concurrent final audits [`32`](32-final-major-validation.md), [`34`](34-final-mirror-gap-hunt.md), and [`37`](37-final-public-claim-audit.md).
**Primary verification:** page-split `pdftotext -layout` rendering of all pages; visual renders of pp. 33, 40, 55, 84, and 96; independent arithmetic/dimension checks; Rydberg's 1889 Lund scan; Pickering-series history (`arXiv:2402.14734`); companion audit evidence for Compton 1923, Pippard 1953, and Dirac/Kragh.
**Evidence labels:** `[OBSERVED]`, `[DERIVED]`, `[INFERENCE]`, `[UNVERIFIED]`.

**Overall verdict:** **NO-GO unchanged.** No new Critical, Major, or Medium artifact finding was identified. Seven new `W4-PAPER` Minor IDs are recorded below: **three independent new defects** (`W4-PAPER-01`, `-04`, `-05`) and **four material extensions/complements** of existing rows (`W4-PAPER-02`, `-03`, `-06`, `-07`). Six prior load-bearing findings were rechecked directly with no regression.

---

## 1. Summary counts

| Class | Critical | Major | Medium | Minor | Total |
|---|---:|---:|---:|---:|---:|
| New independent findings | 0 | 0 | 0 | 3 | **3** |
| New material extensions / complements | 0 | 0 | 0 | 4 | **4** |
| **New `W4-PAPER` IDs** | **0** | **0** | **0** | **7** | **7** |
| Prior rows rechecked in this pass | 2 | 3 | 1 | 0 | **6** |

If Main elects to register every `W4-PAPER` ID as a separate row, the raw register would move from 323 to **330 active rows** (16 Critical / 78 Major / 126 Medium / 110 Minor); this would **over-count** because four IDs are explicit extensions of existing findings. The independent new count is **3 Minor**. The six prior rechecks were all **Validated**; no prior finding was withdrawn, superseded, or downgraded in this pass.

---

## 2. New findings (`W4-PAPER`)

| ID | Severity | Confidence | Location | Short finding | Relationship to prior rows |
|---|---|---|---|---|---|
| **W4-PAPER-01** | **Minor** | High | §11.4.1 pp. 67–68 | Rydberg 1888/1889 is credited with analyzing hydrogen, He⁺, and Li²⁺ “all of these [having] only one orbiting electron”; He⁺ (Pickering series) was reported in 1896 and identified as ionized helium in 1913. | Corrects `14-HIS-14`/`HC-14` and `HC-54` “accurate” chronology. New historical error. |
| **W4-PAPER-02** | **Minor** | High | §11.1 p. 59, Eq. (164) | A 3D cube is invoked, but the mode condition printed is the 1D string formula \( \nu_n = n c/(2L) \), not the 3D cavity spectrum \( \nu=(c/2L)\sqrt{n_x^2+n_y^2+n_z^2} \). | Concrete extension of `A-32` / `03-F-01` (“no 3D mode density”). |
| **W4-PAPER-03** | **Minor** | High | §5.5 p. 19; §11.7.7 p. 85; §12 p. 89 | “That very same experiment” is said to demonstrate robustness at impacts exceeding \(m_ec^2\); the historical 1923 Compton experiment used Mo Kα (~17.5 keV), while the >511 keV rows are modern Cs-137 (662 keV) and Tl-208 (2.614 MeV) data. | Extends `B-14` / `03-F-03/F-04` and sharpens `14-HIS-08`. |
| **W4-PAPER-04** | **Minor** | High | §11.4.8 p. 75 | The claim that box volume \(V\) is “arbitrarily chosen and obviously cannot represent the actual medium” misunderstands normalization: \(V\) cancels between \(\lvert M\rvert^2\propto V^{-1}\) and \(\rho(E)\propto V\). | New conceptual error; distinct from `12-EQ-06` (\( \rho(\omega) \) vs \( \rho(E) \)). |
| **W4-PAPER-05** | **Minor** | High (uncited); Medium (source identity) | p. 76 n. 56 | The long direct quotation beginning “Most physicists are very satisfied…” is attributed to Dirac in the text but has no reference, page, lecture, or bibliographic entry. | New citation gap; extends `15-CIT2-07` and `C-09` quotation checks. |
| **W4-PAPER-06** | **Minor** | High | pp. 6, 67–70; refs pp. 100–104 | Primary sources for Balmer, Rydberg, Haas, Kramers, Sommerfeld, and Pauli are discussed but absent from [1]–[82]. | Material extension of `15-CIT2-10`’s missing-primary-source list. |
| **W4-PAPER-07** | **Minor** | Medium–High | §10.3.3 pp. 50–51, Eq. (115) | “The two differential operators are linearly independent” does not follow for \(\partial_\nu(A^\nu\rho)\) and \(\Box\rho\); the elimination \(g_3=0\) rests on an additional steady-state/compact-support argument and is not a theorem from linear independence. | Logical extension of `02-F-06` / `10-EQ-04`; no final algebra change. |

### W4-PAPER-01 — Minor — Rydberg is anachronistically credited with analyzing He⁺ and Li²⁺

**Location:** §11.4.1 pp. 67–68.  
**Evidence:** `[OBSERVED]` p. 67–68:

> “Three years later, the Swedish physicist Johannes Rydberg generalized Balmer’s work, studying hydrogen, singly ionized helium, and doubly ionized lithium—all of these have only one orbiting electron.”

`[OBSERVED]` Rydberg’s 1889 memoir (*Recherches sur la constitution des spectres d’émission des éléments chimiques*, Lund scan) tabulates neutral-element series (e.g., Li I lines and neutral alkali series); it does not contain an analysis of the He⁺ or Li²⁺ hydrogenic spectra. `[OBSERVED]` The Pickering series was reported in 1896 and identified as ionized helium only by Bohr in 1913 (McEachern & Friedrich, `arXiv:2402.14734`, abstract/history).  
**Analysis:** `[INFERENCE]` The “hydrogen, singly ionized helium, and doubly ionized lithium” grouping retrojects the later hydrogen-like-ion generalization onto Rydberg’s 1888/1889 work. Rydberg’s formula is universal when a reduced-mass/nuclear-charge factor is added, but that is a later synthesis, not a set of spectra he analyzed. This is a historical error in the narrative, not a defect in Eq. (194).  
**Correction:** Replace the sentence with: “Rydberg generalized Balmer’s formula to general series; the hydrogenic He⁺ and Li²⁺ spectra (the Pickering series for He⁺) were identified later, with Bohr using He⁺ in 1913 to test his model.”  
**Prior-status correction:** Audit 14 `HC-14` and `HC-54` marked “Rydberg 1888” as accurate in broad outline; this detail was not checked and should be corrected to “partly inaccurate / anachronistic.”

### W4-PAPER-02 — Minor — 1D string mode formula is used for a claimed 3D cube spectrum

**Location:** §11.1 p. 59, Eq. (164).  
**Evidence:** `[OBSERVED]` p. 59: “Planck used a cube approximation with lengths \(L\) without loss of generality that sets up a fundamental frequency \(f_0\). At the boundary of the system … there is this restriction on modes:” Eq. (164), \(\nu_n=n\cdot f_0=n\cdot c/(2L)\). The paragraph immediately before calls the setup “a string in one dimension,” and the paper’s footnote 43 later invokes the 3D shell count.  
**Analysis:** `[DERIVED]` For a reflecting 3D cube, the normal-mode frequencies are

\[
\nu_{n_xn_yn_z}=\frac{c}{2L}\sqrt{n_x^2+n_y^2+n_z^2},
\]

not integer multiples of \(c/(2L)\); Eq. (164) is the 1D string spectrum only. A 3D density of states \(8\pi\nu^2/c^3\) (as needed for Eq. 166) does not follow from Eq. (164) alone. This is a concrete mathematical error inside the already-existing `A-32`/`03-F-01` finding that §11.1 restates rather than derives the Planck law.  
**Correction:** Present the 3D mode count explicitly (or label Eq. 164 as a 1D analogy only) before writing Eq. (166); do not claim the cube mode condition is Eq. (164).  
**Severity rationale:** Minor as an extension of an existing Major section defect; not an independent Major row.

### W4-PAPER-03 — Minor — “That very same experiment” high-energy robustness is misattributed to Compton 1923

**Location:** §5.5 p. 19; §11.7 pp. 78–85; §12 p. 89.  
**Evidence:** `[OBSERVED]` p. 19: “A historical analysis of the experiment demonstrating said measurement appears later in the paper … That very same experiment demonstrates the robustness even with energy impacts exceeding the equivalent mass-energy of the electron.” `[OBSERVED]` Table 1 p. 85 lists Cs-137 \(f=160.07\) EHz (662 keV) and Tl-208 \(f=632.06\) EHz (2.614 MeV), with sources [71] (Campion 2020 lab report) and [72] (Knoll textbook). `[OBSERVED]` Compton’s 1923 apparatus used Mo Kα x-rays at ~17.5 keV (see audit 14 `HC-21`, `HC-69`), well below \(m_ec^2=511\) keV.  
**Analysis:** `[DERIVED]` Only the modern Cs-137 and Tl-208 rows exceed \(m_ec^2\); the 1923 wavelength-shift experiment does not. Thus “that very same experiment” cannot support “energy impacts exceeding the equivalent mass-energy.” The conclusion p. 89 (“Compton’s scattering experiment provided the definitive test”) repeats the conflation. `[DERIVED]` This does not invalidate the modern-data consistency check; it corrects the historical attribution and the claimed scope of the 1923 experiment.  
**Correction:** State: “Modern gamma-ray Compton data (Cs-137 and Tl-208) extend the test to photon energies above \(m_ec^2\); Compton’s 1923 Mo Kα experiment established the wavelength shift at ~17.5 keV but did not reach \(m_ec^2\).” Remove “that very same experiment” and “Compton’s experiment” as the support for the >511 keV robustness claim.  
**Relationship:** Extends `B-14`/`A-10` and `14-HIS-08`; audit 00’s F-15 discussion already noted the 662/2614 keV energies but did not identify the historical misattribution.

### W4-PAPER-04 — Minor — Quantization-volume \(V\) criticism is invalid: \(V\) cancels in physical rates

**Location:** §11.4.8 p. 75.  
**Evidence:** `[OBSERVED]` p. 75: “The first problem with Dirac’s equation is that the volume \(V\) is arbitrarily chosen and obviously cannot represent the actual medium it models.” The appendix preceding this sentence has just written \(\rho(\omega)=\omega^2V/(\pi^2c^3)\) (Eq. 202).  
**Analysis:** `[DERIVED]` In standard box normalization, a field mode carries \(V^{-1/2}\); a one-body matrix element therefore scales as \(V^{-1/2}\), so \(|\langle f|H'|i\rangle|^2\propto V^{-1}\), while the density of final states \(\rho(E)\propto V\). Their product \(|\langle f|H'|i\rangle|^2\rho(E)\) is \(V\)-independent, and the \(V\to\infty\) continuum limit is well defined. \(V\) is a normalization artifact, not a claim that the quantization box is the physical medium. The same reasoning applies to the photon mode density in Eq. (202).  
**Correction:** Remove or qualify the “arbitrary \(V\)” objection; state that \(V\) cancels in physical transition rates and that the continuum limit is standard. If a finite-volume/physical-medium issue is intended, specify the finite-size density-of-states correction and compare it with the free-space result.  
**Relationship:** New conceptual error; does not duplicate `12-EQ-06` (which concerns \(\rho(\omega)\) versus \(\rho(E)\) and rate-versus-probability wording).

### W4-PAPER-05 — Minor — Footnote 56 quotations Dirac without any source

**Location:** p. 76 n. 56.  
**Evidence:** `[OBSERVED]` n. 56 begins “To quote Dirac himself, ‘Most physicists are very satisfied with the situation…’”; no reference number, lecture, page, editor, or bibliography entry is supplied. The reference list [1]–[82] contains no Dirac lecture/interview beyond [61] (the 1927 emission/absorption paper).  
**Analysis:** `[OBSERVED]` The passage is documented as a 1975 Dirac remark in Kragh, *Dirac: A Scientific Biography* (CUP, 1990), p. 184; the paper gives neither Kragh nor a primary transcript. `[UNVERIFIED]` The exact original venue/wording was not independently located here beyond the secondary quotation, so the defect is safely stated as an uncited direct quotation and missing provenance, not as a proven misquotation.  
**Correction:** Add the actual source and page (e.g., Kragh 1990, p. 184, or the original Dirac lecture/interview if available), or paraphrase and label the quotation secondary.  
**Relationship:** New citation gap; extends `15-CIT2-07` (Schrödinger anecdotes) and `C-09` (quotation verification).

### W4-PAPER-06 — Minor — Missing primary references for the Balmer–Rydberg–Haas–Kramers–Sommerfeld–Pauli historical claims

**Location:** pp. 6, 67–70; reference list pp. 100–104.  
**Evidence:** `[OBSERVED]` The paper makes specific historical attributions: Haas first explained the Rydberg formula in 1910 (p. 69); Kramers obtained only relative intensities (p. 69 n. 53); Pauli solved hydrogen with matrix mechanics and declined intensities (pp. 6, 69–70); Sommerfeld added elliptical orbits (pp. 6, 69); Balmer (1885) and Rydberg (1888) discovered the spectroscopic pattern (pp. 6, 67–69). None of Balmer, Rydberg, Haas, Kramers, Sommerfeld, or Pauli appears in [1]–[82].  
**Analysis:** `[OBSERVED]` These are specific, checkable historical and technical claims, not generic background. The existing missing-primary-source finding `15-CIT2-10` lists Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan, and Bohr but does not include this set.  
**Correction:** Add primary citations with pages: Balmer (1885), Rydberg (1888/1889), Haas (1910), Sommerfeld (1916), Kramers (1919), and Pauli, *Z. Phys.* 36:336 (1926), plus the He⁺/Pickering history if retained.  
**Relationship:** Material extension of `15-CIT2-10`; not a duplicate of `W4-PAPER-01` (which concerns the content of the Rydberg claim).

### W4-PAPER-07 — Minor — “Linearly independent” operators do not by themselves force \(g_3=0\) and \(g_2=g_1^2/4\)

**Location:** §10.3.3 pp. 50–51, Eq. (115).  
**Evidence:** `[OBSERVED]` p. 50, after Eq. (115), \((2g_2-\tfrac12g_1^2)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\): “The two differential operators are linearly independent, which implies that they need to be satisfied individually.” The subsequent \(g_3\) argument (pp. 50–51) considers “no field in some compact support \(A^\nu=0\)” and a steady state, then reduces \(\Box\rho=0\) to \(\delta\rho=0\) and invokes zero boundary data.  
**Analysis:** `[DERIVED]` \(\partial_\nu(A^\nu\rho)\) and \(\Box\rho\) are not independent for arbitrary \(A,\rho\); a nonzero linear combination can vanish without each term vanishing. The printed step therefore does not prove \(g_3=0\) or \(g_2=g_1^2/4\). The later conclusion can be recovered only by adding assumptions: a steady static configuration, compact support and zero boundary conditions (for the harmonic argument), and gauge invariance of the full current (the actual reason \(g_2\) must take the minimal-coupling value). The final \(g_2=\tfrac14g_1^2\) happens to be the standard minimal-coupling value, so this is a logical gap rather than an algebra error.  
**Correction:** Label the static compact-support step as a physical restriction, not a consequence of linear independence; derive \(g_3=0\) and \(g_2=g_1^2/4\) either from stated invariance requirements or explicitly list them as assumptions.  
**Relationship:** Material logical extension of `02-F-06` and `10-EQ-04`; does not change the final coupling values.

---

## 3. Recheck of prior findings (no regression)

All six rows below were rechecked directly against the rendered PDF, arithmetic, or primary literature; none relies only on the earlier report. Verdict labels follow the register.

| ID / finding | Prior normalized severity | Verdict | Confidence | Direct evidence | Notes |
|---|---|---|---|---|---|
| **A-20** (`02-F-03`, Eq. 147) | **Major** | **Validated** | High | Rendered p. 55 Eq. (147) prints \( -(\omega_0-g_1\phi/2)^2 \); expanding the operator \( (\partial_t-ig_1\phi/2)^2\Psi e^{-i\omega_0t} \) gives \( -(\omega_0+g_1\phi/2)^2 \), with linear term \(-i(2\omega_0+g_1\phi)\partial_t\). | Sign error stands; Eq. (148)–(155) inherit it. |
| **A-30** (`11-EQ-…`, Eq. 173) | **Major** | **Validated** | High | Rendered p. 62 Eq. (173) writes the ensemble average equal to \( \kappa\mu_0g_1 c j_t^0 \) while dropping \( N\kappa\mu_0 (g_1^2/2)\phi\,\mathbb E[\psi^*\psi] \), which is nonnegative for \( \phi>0 \). Text p. 62 claims random phases cause “overall cancellation of \(\lvert\psi\rvert^2\).” | The second equality is invalid; (174)–(175) conditional. |
| **A-31** (`03-F-02`, Eq. 234) | **Major** | **Validated** | High | Rendered p. 84 Eq. (234) prints \( (\chi/mc)(1-\cos\theta) \). From Eq. (233), \( 2\pi c/\omega_0 = 2\pi\chi/(mc)=h/(mc) \), not \( \chi/(mc) \). | Short by \(2\pi\); Eq. (238) confirms the correct relation. |
| **16-GAP-01** | **Critical** | **Validated** | High | Eqs. (33), (37): \(\int\lvert\psi\rvert^2d^3x=1\) fixes \([\psi]=3/2\) in natural units, while p. 43–44 Eq. (90) sets \([\psi]=1\); the “dimension-3” one-\(\psi\) list \(A^2\psi, A\partial\psi, (\partial A)\psi\) is dimension \(7/2\). | Collapses the dimension-4 operator-basis uniqueness proof; no new correction. |
| **A-35** (`11-EQ-06` / `16-GAP-17`, Eq. 198) | **Medium** | **Validated** | High | With \(g_1=2e/\hbar,\ \chi=\hbar\), Eq. (198) yields \(R_\infty=1.0973731568\times10^7\,\mathrm{m^{-1}}\), not \(R_H=1.096775834\times10^7\,\mathrm{m^{-1}}\); missing reduced-mass factor \(m_e m_p/(m_e+m_p)\). | Also one equation for two unknowns; no regression. |
| **C-01** (Pippard/London) | **Critical** | **Validated** | High | p. 65: penetration depth “measured experimentally and determined to match the London equations [49, 50, 51, 52]”; Pippard 1953 abstract (DOI `10.1098/rspa.1953.0040`) says the result “throws doubt on the phenomenological theory of F. and H. London.” | [49] title defect and [50]–[52] mischaracterization stand. |

**No false positives reversed; no prior severity changed.** The known non-errors listed in prior syntheses (Eqs. 148–151 \(c\) factors; Eq. 232; Eqs. 4–5; Eqs. 254–256 algebra; Eq. 255 rounding; Fig. 6 line positions on hidden \(1/\lambda\) scale; citation tally; mirror counts; CIRG) were not resurrected and should remain unchanged.

---

## 4. Corrections and extensions to prior reports

These are audit/register refinements, not artifact findings, except where they map to a `W4-PAPER` row above.

| # | Prior report / row | Prior statement | Correction / extension | Basis |
|---:|---|---|---|---|
| 1 | Audit 14 `HC-14`, `HC-54` | Rydberg 1888/1889 chronology “accurate” | **Partly inaccurate:** Rydberg did not analyze He⁺ or Li²⁺ as hydrogenic ions; Pickering series 1896/Bohr 1913. See `W4-PAPER-01`. | Rydberg 1889 Lund scan; `arXiv:2402.14734`. |
| 2 | Audit 00 F-15 and audit 03 F-04 | Robustness at 662/2614 keV noted, but attribution not clarified | Clarify that those energies are modern Cs-137/Tl-208 data, **not** Compton 1923’s ~17.5 keV Mo Kα; see `W4-PAPER-03`. | Table 1 p. 85; `14-HIS-08`; `HC-69`. |
| 3 | Audit 15 `15-CIT2-10` / audit 04–27 reference ledger | Missing-primary list: Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan, Bohr | Add **Balmer, Rydberg, Haas, Kramers, Sommerfeld, Pauli**; also footnote 56’s Dirac quotation has no source. See `W4-PAPER-05/06`. | Reference list [1]–[82]; pp. 67–70, 76 n. 56. |
| 4 | Audit 14 `HC-29` | Bohm’s “Ehrenfest in reverse” passage marked `[UNVERIFIED]` | **Closed:** a Reed/Wheeler essay on Ehrenfest’s theorem explicitly says Bohm, *Quantum Theory* §9.26, uses Ehrenfest’s theorem “backwards” to infer the Schrödinger equation’s structure. The paper’s attribution is supported; no defect. | D. Wheeler, “Ehrenfest’s Theorem” essay (Reed), p. 1, quoting Bohm §9.26. |
| 5 | Audit 12 `EQ-06` / audit 03 F-01 | No discussion of quantization-volume arbitrariness | **New complement:** box volume \(V\) cancels in rates; the p. 75 criticism is wrong. See `W4-PAPER-04`. | Standard normalization algebra; Eq. (202). |
| 6 | Audit 10 `EQ-04` / audit 02 F-06 | \(g_3\) sign and minimal-coupling reasoning not fully rigorous | **Extended:** the “linearly independent operators” step is unjustified; \(g_3=0\) relies on steady-state/compact-support and gauge assumptions. See `W4-PAPER-07`. | p. 50–51 Eq. (115)–(117). |

**No correction to the known withdrawn/false-positive list:** `15-CIT2-01` remains withdrawn; the Eq. (166) false-positive status remains; Eq. (104) “\(1/\mu_0\)” false positive remains; the \(g=1\) subclaim caveat remains; `18-ME`/`17-MP` corrections are unchanged.

---

## 5. Coverage statement

| Area | What was checked in this pass | Residual gaps / limitations |
|---|---|---|
| §§1–2 (pp. 1–14) | Full text; all historical/factual claims compared with audit 14 and audit 00; Rydberg/Compton/dates spot-checked against primary/secondary sources. | Some 19th-century biographical anecdotes remain `[INFERENCE]`; full primary texts of every cited history not re-opened. |
| §§3–7 (pp. 15–26) | Full text; equations 1–31 compared with `EQUATION_CROSSWALK`/audit 25; no new equation defect; title/abstract/novelty claims compared with audits 00/07/26. | Exact existence/excitation spectrum of the unknown nonlocal soliton cannot be decided from the artifact. |
| §§8–10 (pp. 27–57) | Full text; equations 32–159 cross-checked against audits 09–11 and 16; rendered pp. 33, 40, 55; dimension/operator-basis and compatibility logic checked. | No independent re-derivation of all 256 equations; audit 25’s symbolic checks relied upon for routine algebra. |
| §11.1–11.2 (pp. 58–66) | Full text; equations 160–193; blackbody mode-counting flaw; superconductivity derivation; Pippard/Onnes citations. | Original Campion/Knoll lab data not present; Figure 4 provenance remains `[INFERENCE]`. |
| §11.3–11.4 (pp. 66–76) | Placeholder §11.3; hydrogen, line-broadening, transition-probability and quantization-volume arguments; historical claims against audit 14. | No full quantum-optics re-derivation; [76] content remains inaccessible; PCSFT [77] is incomplete/closed. |
| §11.5–11.7 (pp. 76–87) | Photoelectric, Thomson, and Compton derivations; equations 199–238; rendered p. 84; Table 1/2 values, error propagation, historical attribution. | 1923 Compton paper apparatus anisotropy not independently OCR-verified here; original lab data unavailable. |
| §12, Appendices A–C, Epilogue (pp. 88–99) | Full text; equations 239–256; Kelvin/Lambert-W algebra; Rydberg, Dirac epigraph/footnote, Bell/Bohm, photon/antibunching arguments; rendered p. 96. | Appendix A’s broad claims and PCSFT are not experimentally settled; Appendix C’s favored Hopfion remains unconstructed. |
| Figures 1–8 and Tables 1–2 | Captions, axis labels, table values, and references compared with audit 13/27; no new figure finding beyond 13-FT/27. | Not every raster re-OCR’d; Figure 5/4 provenance partly `[UNVERIFIED]`; Figure 3/6 corrections remain as in audit 27. |
| References [1]–[82] | Full list read; checked against audits 04/15/27; new missing-primary and footnote-56 gaps recorded. | Some works not re-retrieved in full; [76] closed access; no claim of a complete literature survey. |
| Public/mirror context | Used only for cross-reference to register and audits 34/37; no new public-claim finding attempted. | X timeline (`~328K` posts) login-walled and not read; mirror is third-party permissioned and selective (~1.3%); absence from mirror is not absence from X. |

**Overall coverage:** All 104 pages and all section/appendix prose were read in page-split rendering; all 256 numbered equations were compared against the existing equation crosswalk and audit 25, with targeted visual renders where text extraction could drop factors. The pass was intentionally paper-wide and gap-focused; it did not duplicate the dedicated equation-by-equation, mirror, or public-claim audits except to recheck six load-bearing rows.

---

## 6. Limitations and confidence

- **High confidence** on the textual/historical findings `W4-PAPER-01`–`-03` and `-06`: each rests on a direct page quotation and an independent primary/secondary source or explicit arithmetic.
- **High confidence** that `W4-PAPER-04` misstates box-normalization practice; `V` cancellation is standard textbook algebra.
- **Medium–High confidence** on `W4-PAPER-05`: the omission of a source is `[OBSERVED]`; the exact original lecture wording is secondary (`Kragh 1990`).
- **Medium–High confidence** on `W4-PAPER-07`: it is a logical gap in the printed argument, not a claim that the final minimal-coupling values are wrong.
- **Not inferred:** no personal identity, protected trait, location, mental state, or intent is inferred; no operational weapons/jailbreak content is included. Some mirror claims were relied on only through existing audits, not treated as independent proof.
- **Main residual uncertainty:** the paper’s central object—the nonlinear nonlocal restoring force and an explicit soliton solution—remains unspecified. This report records missing derivations and historical/calculational gaps; it cannot settle whether some future nonlocal completion could exist.

---

## 7. Final verdict

**NO-GO unchanged.** The paper-wide gap hunt found **no new Critical, Major, or Medium defect**. The seven new `W4-PAPER` items are Minor: three independent (`-01`, `-04`, `-05`) and four material extensions of existing findings (`-02`, `-03`, `-06`, `-07`). The six rechecked prior findings remain Validated, including the Critical operator-normalization defect (`16-GAP-01`) and the Pippard/London contradiction (`C-01`), and the Major equation defects Eq. (147), Eq. (173), Eq. (234) and the Medium Eq. (198) \(R_\infty/R_H\) issue. The core conclusions of the register—no constructed soliton, unspecified nonlocal sector, no Born rule/spin/statistics/antiparticles, and a public fine-structure claim contradicted by Appendix C—stand without regression.
