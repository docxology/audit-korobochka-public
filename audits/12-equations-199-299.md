# Audit 12 — Numbered equations 199–256 (Sections 11.4.6–11.7.8 and Appendices A–C, pp. 72–99)

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo 18109461, DOI `10.5281/zenodo.18109461`, 104 pp., 31 Dec 2025. Local PDF: `sources/zenodo-18109461-draft.pdf`; text: `sources/zenodo-18109461-layout.txt`.
**Scope:** Every numbered display equation **199 through 256**, spanning §11.4.6–§11.7.8 (pp. 74–87), §12 (no numbered equations in this range), and Appendix C (pp. 93–97), plus the unnumbered mathematical claims of Appendices A and B (pp. 91–92). All page numbers are printed page numbers (= PDF page numbers).
**Method:** Rendered PDF page images and `pdftotext -layout`; independent algebra and dimensional checks; standalone Python 3 numerical checks (bisection/Lambert-W by root solve; no repository files modified). Existing first-wave audits `00`, `03`, `05`, `08`, and equation audits `10`, `11` were consulted to avoid duplication, not trusted as evidence; overlapping findings were independently re-derived.
**Conventions in force in the paper (and used here):** metric signature \((+,-,-,-)\); \(\partial_\mu=(c^{-1}\partial_t,\nabla)\), \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\); \(K^\mu=(\omega/c,\mathbf k)\) (p. 80); \(\psi=\sqrt{\rho}\,e^{i\phi}\) (Eqs. 43–46); lowercase \(j^\mu=\frac{i}{2}(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\) and \(J^\mu=(q\chi/m)j^\mu\) (Eqs. 47–48).
**Labels:** `[OBSERVED]` exact printed text/page; `[DERIVED]` independent algebra/calculation; `[INFERENCE]` judgment; `[UNVERIFIED]` not independently accessible.

---

## 1. Bottom line

**All 58 numbered equations 199–256 were extracted and audited.**

- **Status counts:** 35 **OK**; 12 **OK\*** (algebraically correct but with a qualified assumption/terminology issue); 4 **DEFECT**; 3 **INHERITS**; 3 **CONDITIONAL**; 1 **FIT**. Total **58**.
- **New findings (this pass):** **8** itemized findings, **1 Medium** and **7 Low**. None is Critical or High in isolation. The principal new mathematical defect is Eq. (213): the four-vector \(S^\mu=(\omega_0+\omega,\mathbf k)\) omits the \(1/c\) in its time component, contradicting the paper’s own \(K^\mu=(\omega/c,\mathbf k)\) definition; it propagates to Eqs. (214), (216), and (217), but not to the final Compton relation (232).
- **Other new defects:** the normalized current \(j^\mu\) is called the physical 4-current while the \(q\chi/m\) factor from (48) is absent (207–208); the expansion (208)–(209) omits derivatives of the mixing functions \(a_1,a_2\) unless they are spacetime constants; Eq. (217) is correct but the following prose conflates its \(S/2\) amplitude vector with the grating’s phase wavevector; Eq. (223) omits the factor \(1/2\) and the phase \(\zeta\) in the product-to-sum identity; Eq. (200)/(202) omit the \(1/\hbar\) conversion between \(\rho(\omega)\) and \(\rho(E_f)\) and call a rate a probability; the claim p. 84 that Eq. (235) has a pole at \(\omega_\gamma=\omega_0\) is false; Eq. (229) cites (223) where it means (222).
- **Compton derivation verdict:** the chain (204)–(233) is algebraically consistent once its ansatz and branch selection are granted; **Eq. (234) is the isolated consequential algebra error**, independently confirmed to be short by \(2\pi\) (first-wave 03-F-02). Eq. (238) is consistent with the correct, unreduced \(\lambda_C=h/(mc)\), confirming that (234), not (238), is the inconsistent step. Eq. (235) and (236) are algebraically correct.
- **Appendix C verdict:** the classical self-energy chain (239)–(243) and the CODATA ratio (244)–(245) are standard and numerically correct; (246), (249), (250), and (251) are dimensionally and asymptotically correct subject to model-dependent core-constant conventions. The toy ring calculation (252)–(256) is not an independent derivation of \(\alpha\): Eq. (253) inserts \(\alpha\) into the geometry, Eq. (255) fits \(\gamma=2\) and is then rejected by the paper, and Eq. (256)—while algebraically correct—has no real solution for the physical \(\gamma=1/(2\pi)\) at \(\delta=1.615\) (or \(7/4\)). The “minute sensitivity” claim is false (first-wave F-19/03-F-10, independently reproduced).
- **Appendix A/B verdict (known first-wave issues independently checked):** Appendix A states \(g^{(2)}(0)\ge 1\) correctly for a stationary positive classical intensity but then incorrectly claims classical interference can violate the bound; Appendix B’s “Bell’s theorem is not relevant” evasion and “demands nonlocal realism” overstatement do not constitute a mathematical response to Bell’s theorem.

**Coverage:** 58/58 numbered equations (complete row-by-row table below), all Appendix A/B mathematical claims, and all Appendix C equations. **Confidence:** high in equation transcription, algebra, and numerical arithmetic; medium in interpretive/severity judgments and in claims about unretrieved cited literature.

---

## 2. Audit checklist

| Check | Scope | Result |
|---|---|---|
| Complete extraction, one row per equation | 199–256 | **Pass:** 58 rows; all equation text transcribed from PDF images/layout. |
| Signs, factors, \(2\pi\), \(c\), \(\hbar\) | 199–256 | **Fail items:** 213 (\(\hbar\) not relevant but missing \(1/c\)); 223 (missing \(1/2,\zeta\)); 234 (missing \(2\pi\)); 247 (square-root scope). |
| Transition/Fermi/Thomson formulas | 199–203 | Eq. (199) signed convention; (200) rate not probability; (201) OK; (202) correct per \(\omega\) but needs \(1/\hbar\) for (200); (203) correct unpolarized Thomson. |
| Two-state current and mixing | 204–218 | Eq. (207) is normalized \(j\), not physical \(J\); Eq. (208)–(209) need constant \(a_1,a_2\) or extra derivative terms; Eq. (213) missing \(1/c\); Eq. (217) prose conflates amplitude and phase wavevectors; Eq. (218) identity correct. |
| Poynting/field mixing | 219–224 | Eqs. (219)–(222), (224) correct under branch selection; Eq. (223) missing factor/phase. |
| Dispersion/vector algebra | 225–233 | All algebra correct; Eq. (229) has wrong pointer (223 vs 222); Eq. (225) is standard dispersion, not an independent new derivation. |
| Compton wavelength conversion | 233–238 | Eq. (233), (235), (236), (238) correct; Eq. (234) short by \(2\pi\); Table 1 arithmetic reproduced; Table 2 \(f_0\) reproduced. |
| Table formulas and uncertainties | 237, Tables 1–2 | Arithmetic and mean/standard deviation reproduced; stated \(\pm3.9\) ignores stated \(\theta,f'\) errors and combines non-independent rows (known 03-F-04). |
| Classical self-energy | 239–245 | Standard thin-shell electrostatics; \(r_e=2.81794032\times10^{-15}\) m, \(U_{\rm em}=255.499\) keV \(=m_ec^2/2\); \(\alpha\) value reproduced. Thin-shell/Poincaré-stress assumptions are conditional. |
| Vortex/inductance analogy | 246–251 | Kelvin (246) and loop self-inductance (250) are standard asymptotic forms up to the stated core constant \(\delta\); \(E=mc^2\) in (247) has a square-root typo; (249)/(251) dimensionally correct. |
| Ring toy model / Lambert W | 252–256 | Algebra of (254)–(256) correct; model is under-specified/circular/fitted, Eq. (255) is a fit, Eq. (256) has no real solution for \(\gamma=1/(2\pi)\) at positive core constants; sensitivity claim false. |
| Appendix A mathematical claims | p. 91 | \(g^{(2)}(0)\ge1\) correct; subsequent interference escape false; PCSFT statement not independently verifiable from paper. |
| Appendix B mathematical claims | p. 92 | Bell theorem statement broadly correct with standard assumptions; “not relevant,” “no hidden variables,” and “demands nonlocal realism” are wrong/unsupported. |
| Independent numerical checks | all | Reproduced Table 1/2, Eq. (234), (240)–(245), (254)–(256), sensitivity/domain; results in §7. |
| New-error search beyond first wave | all | 8 new findings (EQ-01–EQ-08); none alters Eq. (232). |

---

## 3. Complete equation table (199–256)

**Status key:** **OK** = correct as printed under stated conventions; **OK\*** = algebraic content correct but with a documented caveat/assumption/terminology issue; **DEFECT** = direct algebra/sign/factor/statement error; **INHERITS** = follows algebraically from a defective preceding equation; **CONDITIONAL** = algebra conditional on an unjustified/model-dependent premise; **FIT** = numerical fit, not a prediction. Severity is given where an issue is present; “—” means none.

### 3.1 Equations 199–238 (pp. 74–87)

| # | Page | Equation as printed | Description | Provenance | Status | Severity | Evidence / check |
|---:|---:|---|---|---|---|---|---|
| 199 | 74 | \(\Delta E=E_f-E_i=\hbar\omega_f-\hbar\omega_i=\hbar\,\delta\omega\) | Transition energy/angular-frequency difference | Definition/standard (from \(E=\chi\omega=\hbar\omega\)) | OK | — | `[OBSERVED]` p. 74. Signed definition: for emission \(E_f<E_i\), \(\delta\omega<0\); emitted frequency is \(\lvert\delta\omega\rvert\). No algebra defect. |
| 200 | 75 | \(\Gamma_{i\to f}=\dfrac{2\pi}{\hbar}\left\lvert\langle f\rvert\hat H'\lvert i\rangle\right\rvert^2\rho(E_f)\) | Fermi golden rule | Standard perturbation result (assumed) | OK* | Low | `[OBSERVED]` p. 75. Factor \(2\pi/\hbar\) correct; \(\Gamma\) is a transition **rate**, not a dimensionless probability. Eq. (202) is a \(\rho(\omega)\), not the \(\rho(E_f)\) needed here without \(1/\hbar\); see EQ-06. |
| 201 | 75 | \(\langle f\rvert i\rangle=0\quad(f\ne i)\) | Orthogonality of stationary eigenstates | Standard/definition | OK | — | `[OBSERVED]` p. 75. Valid for an orthonormal eigenbasis; degenerate states may be chosen orthogonal. |
| 202 | 75 | \(\rho(\omega)=\dfrac{\omega^2V}{\pi^2c^3}\) | Free-space EM mode density in box | Standard mode count, two polarizations | OK* | Low | `[OBSERVED]` p. 75. \(2\cdot \frac{V}{(2\pi)^3}4\pi k^2dk=V\omega^2d\omega/(\pi^2c^3)\); correct as density per angular frequency. As an energy density, \(\rho(E)=\rho(\omega)/\hbar\); conversion not printed (EQ-06). |
| 203 | 77 | \(\dfrac{d\sigma}{d\Omega}=\frac12 r_e^2(1+\cos^2\theta)\) | Thomson differential cross-section | Standard, unpolarized | OK | — | `[OBSERVED]` p. 77. Standard nonrelativistic unpolarized Thomson formula; assumes pointlike free electron and \(\hbar\omega\ll m_ec^2\). |
| 204 | 80 | \(\psi_i=\sqrt{\rho_i}\,e^{-i\omega_0t}\) | Initial rest-frame wavefunction ansatz | Ansatz | OK | — | `[OBSERVED]` p. 80. Phase \(\phi_i=-\omega_0t\); density amplitude convention; no claimed exact solution during interaction. |
| 205 | 80 | \(\psi_f=\sqrt{\rho_f}\,e^{i(\mathbf k\cdot\mathbf x-\omega t)}\) | Final boosted wavefunction ansatz | Ansatz | OK | — | `[OBSERVED]` p. 80. Phase \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\); lowest-order plane-wave form. |
| 206 | 80 | \(\psi=a_1\psi_i+a_2\psi_f\) | Two-state interpolation | Ansatz | OK | — | `[OBSERVED]` p. 80. Normalization stated in prose; orthogonality/overlap of the two states is not discussed. |
| 207 | 80 | \(j^\mu=\dfrac{i}{2}\big[(a_1\psi_i+a_2\psi_f)\partial^\mu(a_1^*\psi_i^*+a_2^*\psi_f^*)-(a_1^*\psi_i^*+a_2^*\psi_f^*)\partial^\mu(a_1\psi_i+a_2\psi_f)\big]\) | Normalized current of interpolated state | Derived from (47)/(48) | OK* | Low | `[OBSERVED]` p. 80. This is \(j^\mu\) of (47), whereas (48) defines \(J^\mu=(q\chi/m)j^\mu\); text calls it “the 4-current (and thus both charge density…)” while omitting \(q\chi/m\). See EQ-02. |
| 208 | 81 | \(j^\mu=\lvert a_1\rvert^2j_i^\mu+\lvert a_2\rvert^2j_f^\mu+j_{if}^\mu\) | Decomposition into diagonal and cross-current | Derived from (207) | OK* | Low | `[OBSERVED]` p. 81. Exact if \(a_1,a_2\) are spacetime constants; if they vary, extra \(\partial^\mu a_i\) terms appear. Also inherits the \(j/J\) normalization caveat; see EQ-02/EQ-03. |
| 209 | 81 | \(j_{if}^\mu=-\operatorname{Im}\!\left[a_1a_2^*(\psi_i\partial^\mu\psi_f^*-\psi_f^*\partial^\mu\psi_i)\right]\) | Cross-current | Derived from (207) | OK* | Low | `[OBSERVED]` p. 81. Correct for constant \(a_1,a_2\); derivative terms omitted otherwise (EQ-03). |
| 210 | 81 | \(A=\psi_i\psi_f^*\!\left[\dfrac{\partial^\mu\rho_f}{2\rho_f}-\dfrac{\partial^\mu\rho_i}{2\rho_i}-i(\partial^\mu\phi_f+\partial^\mu\phi_i)\right]\) | Expanded overlap current kernel \(A\) | Derived algebra | OK | — | `[OBSERVED]` p. 81. With \(\partial^\mu\psi=\psi[\partial^\mu\rho/(2\rho)+i\partial^\mu\phi]\), expansion is exact. |
| 211 | 81 | \(\psi_i\psi_f^*=\sqrt{\rho_i\rho_f}\,e^{i(\phi_i-\phi_f)}=\sqrt{\rho_i\rho_f}\,e^{i\Phi},\quad \Phi\equiv\phi_i-\phi_f=(\omega-\omega_0)t-\mathbf k\cdot\mathbf x\) | Overlap phase factor | Derived | OK | — | `[OBSERVED]` p. 81. Correct with the stated \(\phi_i,\phi_f\). |
| 212 | 81 | \(R^\mu=\dfrac12\partial^\mu\ln\!\left(\dfrac{\rho_f}{\rho_i}\right)\) | Density-gradient four-vector | Definition | OK | — | `[OBSERVED]` p. 81. Correct and dimensionally \(L^{-1}\) with \(\partial^\mu\). |
| 213 | 81 | \(S^\mu=(\omega_0+\omega,\mathbf k)\) | Frequency/wavevector four-vector | Definition | **DEFECT** | **Medium** | `[OBSERVED]` p. 81. Should be \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\): p. 80 defines \(K^\mu=(\omega/c,\mathbf k)\); \(\partial^\mu\phi_f+\partial^\mu\phi_i=-((\omega_0+\omega)/c,\mathbf k)\). Missing \(1/c\) makes time and space components dimensionally incompatible. See EQ-01. |
| 214 | 81 | \(A=\sqrt{\rho_i\rho_f}\,e^{i\Phi}\left[R^\mu+iS^\mu\right]\) | Assembled \(A\) | Derived from (210)–(213) | **INHERITS** | Medium | `[OBSERVED]` p. 81. Algebra follows from (212)–(213); carries EQ-01’s missing \(1/c\) in the \(S^\mu\) term. |
| 215 | 81 | \(\zeta=\arg(a_1)-\arg(a_2)\) | Relative mixing phase | Definition | OK | — | `[OBSERVED]` p. 81. Definition; requires \(a_1,a_2\) nonzero. |
| 216 | 81 | \(j_{if}^\mu=-\lvert a_1\rvert\lvert a_2\rvert\sqrt{\rho_i\rho_f}\left[R^\mu\sin(\Phi+\zeta)+S^\mu\cos(\Phi+\zeta)\right]\) | Cross-current in amplitude/phase form | Derived from (209), (214) | **INHERITS** | Medium | `[OBSERVED]` p. 81. Sign and trigonometric structure check; inherits missing \(1/c\) in \(S^\mu\) (EQ-01) and constant-\(a_i\) assumption (EQ-03). |
| 217 | 81 | \(j_{if}^\mu\propto-\rho\left[\cos((\omega-\omega_0)t-\mathbf k\cdot\mathbf x+\zeta)\right]\left(\dfrac{\omega_0+\omega}{2},\dfrac{\mathbf k}{2}\right)\) | Mid-scatter current (halfway point) | Derived approximation using \(R^\mu\approx0\), \(\rho_i\approx\rho_f=\rho\), \(\lvert a_1\rvert^2=\lvert a_2\rvert^2=\frac12\) | **INHERITS** | Medium | `[OBSERVED]` p. 81. Amplitude vector should be \(((\omega_0+\omega)/(2c),\mathbf k/2)\) (EQ-01). The phase wavevector is full \(\mathbf k\), not \(\mathbf k/2\), despite prose p. 82; see EQ-04. |
| 218 | 82 | \(\dfrac{\omega_0+\omega}{2}=\omega_0+\dfrac{\Omega}{2}\) | Midpoint frequency identity | Identity | OK | — | `[OBSERVED]` p. 82; with \(\Omega\equiv\omega-\omega_0\), exact arithmetic. |
| 219 | 82 | \(\mathbf E=\mathbf E_0\cos(\mathbf k_\gamma\cdot\mathbf x-\omega_\gamma t)\) | Incident plane-wave electric field | Ansatz/assumed instantaneous section | OK | — | `[OBSERVED]` p. 82. Constant-amplitude plane wave; transversality \(\mathbf E_0\cdot\mathbf k_\gamma=0\) is implicit. |
| 220 | 82 | \(\dfrac{\partial u}{\partial t}+\nabla\cdot\mathbf S=-\mathbf E\cdot\mathbf J\) | Poynting energy-balance theorem | Standard Maxwell result | OK | — | `[OBSERVED]` p. 82. Correct sign for field energy density \(u\) and Poynting vector \(\mathbf S\); \(-\mathbf E\cdot\mathbf J\) is work done by field on charges. |
| 221 | 82 | \(-\mathbf E\cdot\mathbf J\propto(\mathbf E_0\cdot\mathbf k)\cos(\mathbf k_\gamma\cdot\mathbf x-\omega_\gamma t)\cos(\mathbf k\cdot\mathbf x-\Omega t-\zeta)\) | Field-current beat mixing | Derived from (217), (219)–(220) | OK | — | `[OBSERVED]` p. 82. Sign check: \(j_{if}\propto-\mathbf k\cos\); \(-\mathbf E\cdot\mathbf J\propto+(\mathbf E_0\cdot\mathbf k)\cos\cos\). Overall constant/substituted \(\rho\) absorbed in \(\propto\); correct. |
| 222 | 83 | \(\omega_\gamma-\omega'_\gamma=\Omega\equiv\omega-\omega_0\) | Beat/energy-transfer branch relation | Derived branch selection/energy conservation | OK | — | `[OBSERVED]` p. 83. Correct once the down-shifted branch is selected; selection is an input, as the paper concedes (“except for the energetic justification of branch selection”). |
| 223 | 83 | \(\cos(\mathbf k_\gamma\cdot\mathbf x-\omega_\gamma t)\cos(\mathbf k\cdot\mathbf x-\Omega t-\zeta)=\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t)+\cdots\) | Product-to-sum branch identification | Derived trigonometric identity | **DEFECT** | Low | `[OBSERVED]` p. 83. Exact identity has \(1/2\) and phase \(+\zeta\): \(\frac12\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t+\zeta)+\frac12\cos((\mathbf k_\gamma+\mathbf k)\cdot\mathbf x-(\omega_\gamma+\Omega)t-\zeta)\). The omitted factor/phase do not change \(\mathbf k'_\gamma,\omega'_\gamma\). See EQ-05. |
| 224 | 83 | \(\mathbf k'_\gamma=\mathbf k_\gamma-\mathbf k\) | Scattered photon wavevector | Derived from (223) branch | OK | — | `[OBSERVED]` p. 83. Correct standard momentum matching for the difference branch. |
| 225 | 83 | \(\omega^2=\omega_0^2+c^2\lvert\mathbf k\rvert^2\) | Electron dispersion relation | Previously derived; standard mass-shell | OK | — | `[OBSERVED]` p. 83. Correct for \(K^\mu=(\omega/c,\mathbf k)\). “Derived from Lorentz invariance alone” presupposes the rest-frame frequency/mass-shell identification and \(\chi=\hbar\); not an independent kinematic theorem. |
| 226 | 83 | \(\omega_\gamma=c\lvert\mathbf k_\gamma\rvert,\qquad\omega'_\gamma=c\lvert\mathbf k'_\gamma\rvert\) | Free-space photon dispersion | Standard/assumed | OK | — | `[OBSERVED]` p. 83. Correct in vacuum. Prose says “in a medium with speed \(c\)”; it should say vacuum (or medium with phase speed \(c\)), a wording slip only. |
| 227 | 83 | \(\mathbf k'_\gamma=\mathbf k_\gamma-\mathbf k\Rightarrow\lvert\mathbf k\rvert^2=\lvert\mathbf k_\gamma\rvert^2+\lvert\mathbf k'_\gamma\rvert^2-2\lvert\mathbf k_\gamma\rvert\lvert\mathbf k'_\gamma\rvert\cos\theta\) | Vector norm after momentum subtraction | Derived | OK | — | `[OBSERVED]` p. 83. Correct with \(\theta\) the angle between \(\mathbf k_\gamma\) and \(\mathbf k'_\gamma\). |
| 228 | 83 | \(\omega^2=\omega_0^2+c^2\!\left(\dfrac{\omega_\gamma^2}{c^2}+\dfrac{\omega_\gamma^{\prime2}}{c^2}-\dfrac{2}{c^2}\omega_\gamma\omega'_\gamma\cos\theta\right)\) | Substitute dispersions into (227) | Derived | OK | — | `[OBSERVED]` p. 83. Correct; the \(c^2\) prefactor cancels all \(1/c^2\) terms. |
| 229 | 83 | \(\omega=\omega_0+\omega_\gamma-\omega'_\gamma\) | Final electron frequency | Derived from (222) | OK* | Low | `[OBSERVED]` p. 83. Algebra correct; text says “via (223)” but should say (222) (EQ-08). |
| 230 | 84 | \((\omega_0+\omega_\gamma-\omega'_\gamma)^2=\omega_0^2+\left(\omega_\gamma^2+\omega_\gamma^{\prime2}-2\omega_\gamma\omega'_\gamma\cos\theta\right)\) | Substitute (229) into (228) | Derived | OK | — | `[OBSERVED]` p. 84. Correct after cancellation of \(c^2\). |
| 231 | 84 | \(\omega_0(\omega_\gamma-\omega'_\gamma)=\omega_\gamma\omega'_\gamma(1-\cos\theta)\) | Cancelled Compton relation | Derived | OK | — | `[OBSERVED]` p. 84. Expanding (230) and cancelling common terms gives this exactly. |
| 232 | 84 | \(\dfrac{1}{\omega'_\gamma}-\dfrac{1}{\omega_\gamma}=\dfrac{1}{\omega_0}(1-\cos\theta)\) | Frequency-domain Compton formula | Derived | OK | — | `[OBSERVED]` p. 84. Divide (231) by \(\omega_\gamma\omega'_\gamma\omega_0\); correct. |
| 233 | 84 | \(\lambda'_\gamma-\lambda_\gamma=\dfrac{2\pi c}{\omega_0}(1-\cos\theta)\) | Wavelength-domain Compton shift | Derived from (232) | OK | — | `[OBSERVED]` p. 84. Multiply by \(2\pi c\) and use \(\lambda=2\pi c/\omega\); correct. |
| 234 | 84 | \(\lambda'_\gamma-\lambda_\gamma=\dfrac{\chi}{mc}(1-\cos\theta)\) | Wavelength shift after \(E_0=mc^2=\chi\omega_0\) | Claimed equivalent to (233) | **DEFECT** | **High (known)** | `[OBSERVED]` p. 84. Substituting \(\omega_0=mc^2/\chi\) into (233) gives \(2\pi\chi/(mc)=h/(mc)\), not \(\chi/(mc)\). Short by \(2\pi\approx6.283\); independently confirmed (03-F-02). |
| 235 | 84 | \(\dfrac{\omega'_\gamma}{\omega_\gamma}=\dfrac{1}{1+\dfrac{\omega_\gamma}{\omega_0}(1-\cos\theta)}\) | Compton frequency transfer function | Derived from (232) | OK* | Low | `[OBSERVED]` p. 84. Formula correct. Accompanying claim of a “pole exactly at this frequency” is false: denominator \(\ge1\) for \(\omega_\gamma\ge0\), \(\theta\in[0,\pi]\); see EQ-07. |
| 236 | 84 | \(\omega_0=\dfrac{1-\cos\theta}{\dfrac{1}{\omega'_\gamma}-\dfrac{1}{\omega_\gamma}}\) | Extraction of rest frequency | Derived from (232) | OK | — | `[OBSERVED]` p. 84. Correct rearrangement; same form in \(f\) because \(2\pi\) cancels. |
| 237 | 85 | \(\bar f_0=\dfrac{122.1+128.2+120.8}{3}=123.7\pm3.9\ \text{EHz}\) | Mean extracted frequency and scatter | Computed from Table 1 via (236) | OK* | Medium | `[OBSERVED]` p. 85. Values: 122.146, 128.245, 120.796; mean 123.729, sample SD 3.969. Reported mean/scatter approximately reproduced; the \(\pm3.9\) ignores stated \(\theta,f'\) errors (±10.6, ±6.5 EHz) and two rows are not independent (known 03-F-04). |
| 238 | 87 | \(\omega_0=\dfrac{2\pi c}{\lambda_C}\) | Rest frequency from measured Compton wavelength | Definition/standard | OK | — | `[OBSERVED]` p. 87. Correct with the **unreduced** Compton wavelength \(\lambda_C=h/(mc)=2\pi\bar\lambda_C\). Eq. (238) therefore confirms that Eq. (234) is the inconsistent step. |

### 3.2 Equations 239–256 (Appendix C, pp. 94–97)

| # | Page | Equation as printed | Description | Provenance | Status | Severity | Evidence / check |
|---:|---:|---|---|---|---|---|---|
| 239 | 94 | \(J_\mu J^{\prime\mu}=c^2\rho(\mathbf x)\rho(\mathbf x')\) | Static timelike four-current product | Definition/assumed rigid model | OK | — | `[OBSERVED]` p. 94. With \(J^\mu=(c\rho,0)\) and \((+---)\), \(J_\mu J'^\mu=c^2\rho\rho'\); correct. |
| 240 | 94 | \(U_{\rm em}=\dfrac12\epsilon_0\int E^2d^3x=\dfrac12\epsilon_0\int_a^\infty E^2r^2dr\int_0^\pi\sin\theta\,d\theta\int_0^{2\pi}d\phi\) | Electrostatic self-energy | Standard thin-shell electrostatics | OK* | Low | `[OBSERVED]` p. 94. Correct for a spherical shell with \(E=0\) inside \(r=a\) and \(E=e/(4\pi\epsilon_0r^2)\) outside; shell assumption is not stated explicitly (known caveat). |
| 241 | 94 | \(=\dfrac12\epsilon_0\int_a^\infty\!\left(\dfrac{e}{4\pi\epsilon_0r^2}\right)^2r^2dr(2)(2\pi)=\dfrac{e^2}{8\pi\epsilon_0a}\) | Evaluation of shell self-energy | Derived from (240) | OK | — | `[OBSERVED]` p. 94. Angular integral \(4\pi\), \(\int_a^\infty r^{-2}dr=1/a\); gives \(e^2/(8\pi\epsilon_0a)\). Numerically \(255.499\) keV at \(a=r_e\). |
| 242 | 94 | \(E=mc^2=U_{\rm em}+U_{\rm stress},\qquad U_{\rm stress}=U_{\rm em}\) | Rest energy with Poincaré stress | Assumed constitutive stress closure | OK* | Low | `[OBSERVED]` p. 94. Algebra correct; equality \(U_{\rm stress}=U_{\rm em}\) is the standard Poincaré-stress assumption for a shell, not derived from the unknown soliton dynamics. |
| 243 | 94 | \(r_e=a=\dfrac{e^2}{4\pi\epsilon_0mc^2}\) | Classical electron radius | Derived from (241)–(242) | OK | — | `[OBSERVED]` p. 94. With \(mc^2=2U_{\rm em}\), correct; \(r_e=2.81794032\times10^{-15}\) m using CODATA inputs. |
| 244 | 94 | \(\bar\lambda_C=\dfrac{\hbar}{mc}\) | Reduced Compton wavelength (“Compton radius”) | Definition | OK | — | `[OBSERVED]` p. 94. Correct reduced wavelength; note Compton scattering directly measures \(\lambda_C=h/(mc)=2\pi\bar\lambda_C\), a factor \(2\pi\) distinction stated only by the bar notation. |
| 245 | 94 | \(\alpha=\dfrac{r_e}{\bar\lambda_C}=\dfrac{e^2}{4\pi\epsilon_0\hbar c}=0.0072973525643(11)\) | Fine-structure constant from radii/constants | Definition + CODATA 2022 | OK | — | `[OBSERVED]` p. 94. Ratio algebra exact: \(r_e/\bar\lambda_C=e^2/(4\pi\epsilon_0\hbar c)\); numerical value matches CODATA 2022 and our computation. |
| 246 | 95 | \(E_{\rm vortex}=\dfrac12\rho\Gamma^2R\left[\ln\!\left(\dfrac{8R}{a}\right)-\delta\right]\) | Thin vortex-ring energy | Standard Kelvin asymptotic formula, imported | OK* | Low | `[OBSERVED]` p. 95. Dimensions correct; \(\delta=7/4\) for Kelvin’s uniform-vorticity solid core. Other core models change \(\delta\) (e.g. hollow constant-volume 2; NLSE 1.615); formula is an analogy, not a derivation of the soliton. |
| 247 | 95 | \(E=mc^2=(\sqrt{mc})\cdot(\sqrt{mc})\) | Energy–mass square-root decomposition | Claimed identity | **DEFECT** | Low (known) | `[OBSERVED]` p. 95. As printed, product is \(mc\), not \(mc^2\), and the argument is dimensionally inconsistent. Following text “extracted from \(\sqrt m\)” shows intent was \((\sqrt m\,c)\cdot(\sqrt m\,c)\). Known 03-F-12. |
| 248 | 95 | \(E=\dfrac12LI^2\) | Inductor energy | Standard/assumed analogy | OK | — | `[OBSERVED]` p. 95. Standard magnetostatic energy; no derivation of inductance here. |
| 249 | 96 | \(U=\dfrac{\mu_0}{8\pi}\iint\dfrac{\mathbf J(\mathbf r)\cdot\mathbf J(\mathbf r')}{\lvert\mathbf r-\mathbf r'\rvert}d^3r\,d^3r'\) | Magnetostatic energy double integral | Standard Biot–Savart/Neumann form | OK | — | `[OBSERVED]` p. 96. Factor \(\mu_0/(8\pi)\) correct; dimensions energy. For a filament loop reduces to \(U=\frac12LI^2\) with \(L=\mu_0/(4\pi)\oint\oint d\mathbf l\cdot d\mathbf l'/r\). |
| 250 | 96 | \(E=\dfrac12\mu_0I^2R\left[\ln\!\left(\dfrac{8R}{a}\right)-\delta\right]\) | Thin single-turn loop inductance energy | Standard asymptotic, imported | OK* | Low | `[OBSERVED]` p. 96. Factor and log form correct. \(\delta\) is current-profile dependent: \(2\) for surface/superconducting current, \(7/4\) for uniform DC current; the paper later imports the NLSE/vortex value \(1.615\) without deriving that analogy (known caveat, independently checked). |
| 251 | 96 | \(m_{\rm pred}=\dfrac12\mu_0\left(\dfrac Ic\right)^2R\left[\ln\!\left(\dfrac{8R}{a}\right)-\delta\right]\) | Predicted mass from loop energy | Derived from (250) by \(m=E/c^2\) | OK | — | `[OBSERVED]` p. 96. Dimensions: \(\mu_0(I/c)^2R\) is kg; algebra exact. |
| 252 | 96 | \(I=\gamma\dfrac{ec}{R}\) | Charge-loop current scaling | Ansatz with fitted \(\gamma\) | OK | — | `[OBSERVED]` p. 96. Dimensionally current; for charge \(e\) uniformly smeared on a circle moving at \(c\), \(\gamma=1/(2\pi)\). \(\gamma\) is then treated as free. |
| 253 | 96 | \(R=\beta\bar\lambda_C,\qquad a=\kappa\alpha R\) | Geometric scaling ansatz | Assumed | **CONDITIONAL** | **High (known)** | `[OBSERVED]` p. 96. Inserts the measured \(\alpha\) into the core geometry: with \(\beta=\kappa=1\), \(a=\alpha\bar\lambda_C=r_e\) by (243)/(245). This is the first-wave circularity issue (00-F-19/05-F1), independently confirmed. |
| 254 | 96 | \(\dfrac{m_{\rm pred}}{m}=\dfrac{2\pi\alpha\gamma^2}{\beta}\left[\ln\!\left(\dfrac{8}{\kappa\alpha}\right)-\delta\right]\) | Toy ring mass ratio | Derived from (251)–(253) | **CONDITIONAL** | **High (known)** | `[OBSERVED]` p. 96. Algebra exact: prefactor \(2\pi\alpha\gamma^2/\beta\) follows from \(\mu_0e^2=4\pi\alpha\hbar/c\) and \(R=\beta\hbar/(mc)\). But \(\alpha\) appears in both prefactor and log because of (253); the model is under-specified/circular. |
| 255 | 97 | \(\dfrac{m_{\rm pred}}{m}=98.75\%\) | Numerical mass ratio for \(\beta=\kappa=1,\gamma=2,\delta=1.615\) | Fit/consistency check | **FIT** | Medium (known) | `[OBSERVED]` p. 97. Our calculation: \(98.7565\%\) (rounds to 98.76%). \(\gamma=2\) is chosen “an almost perfect fit” and is rejected two sentences later as impossible; not a prediction (03-F-10/05-F2). |
| 256 | 97 | \(\dfrac1\alpha=-\dfrac{2\pi\gamma^2}{\beta}W_{-1}\!\left(-\dfrac{\beta\kappa e^\delta}{16\pi\gamma^2}\right)\) | Lambert-W inversion for \(\alpha\) | Derived from (254) with \(m_{\rm pred}=m\) | **CONDITIONAL** | **High (known)** | `[OBSERVED]` p. 97. Algebra exact; real branch domain \([-1/e,0)\) stated correctly. For physical \(\gamma=1/(2\pi)\), \(\delta=1.615\): argument \(-3.9489<-1/e\), so no real solution; for \(\gamma=2\): \(1/\alpha=134.946\), not 137.036. Sensitivity to \(\delta\) is not minute (first-wave F-19, independently reproduced). |

---

## 4. Itemized new findings (this pass)

### EQ-01 — Medium — Eq. (213) and its descendants omit \(1/c\) in the time component of \(S^\mu\)

**Location:** p. 81 Eq. (213); inherits in (214), (216), (217). Contrast p. 80 \(K^\mu=(\omega/c,\mathbf k)\).
**Evidence.**
- `[OBSERVED]` p. 80: “That gives the scattered electron a \(K^\mu\) vector of \((\omega/c,\mathbf k)\). … its 4-vector \(K_i^\mu\) is \((\omega_0/c,\mathbf 0)\).”
- `[OBSERVED]` p. 81 Eq. (213): \(S^\mu=(\omega_0+\omega,\mathbf k)\).
- `[OBSERVED]` p. 81 Eq. (210): the bracket contains \(-i(\partial^\mu\phi_f+\partial^\mu\phi_i)\), with \(\phi_i=-\omega_0t\), \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\).
- Using \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\), \(\partial^\mu\phi_f+\partial^\mu\phi_i=(-(\omega_0+\omega)/c,-\mathbf k)\). Hence \(A=\sqrt{\rho_i\rho_f}e^{i\Phi}[R^\mu+iS^\mu]\) requires \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\).

**Analysis.** `[DERIVED]` The printed \(S^0=\omega_0+\omega\) has units \(\mathrm{s}^{-1}\), while \(S^i=k^i\) has units \(\mathrm{m}^{-1}\); the components cannot form a four-vector. It also contradicts the paper’s explicit \(K^\mu=(\omega/c,\mathbf k)\). The error is localized to the amplitude four-vector of the scattering current: Eq. (217) should carry \(((\omega_0+\omega)/(2c),\mathbf k/2)\). Equations (221)–(238) use only the phase \((\omega-\omega_0)t-\mathbf k\cdot\mathbf x\) and the photon/electron dispersion relations, so the final Compton relation (232) is unaffected.
**Correction.** Replace (213) by \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\), and replace the amplitude vector in (217) by \(((\omega_0+\omega)/(2c),\mathbf k/2)\). If natural units \(c=1\) are intended anywhere, state that convention explicitly and use it consistently with p. 80.

### EQ-02 — Low — Eq. (207)–(208): lowercase normalized \(j^\mu\) is called the physical 4-current; the \(q\chi/m\) factor of Eq. (48) is missing

**Location:** p. 80 Eq. (207), p. 81 Eq. (208) and surrounding prose; compare p. 31 Eqs. (47)–(48).
**Evidence.**
- `[OBSERVED]` p. 31 Eq. (48): \(J^\mu=\dfrac{q\chi}{m}j=\dfrac{q\chi}{2m}i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\).
- `[OBSERVED]` p. 80: “Equation (48) may now be used to calculate the 4-current (and thus both charge density and motion of the electron):” followed by Eq. (207) \(j^\mu=\frac{i}{2}[\cdots]\), i.e. the normalized \(j^\mu\) of Eq. (47), without \(q\chi/m\).
- `[OBSERVED]` p. 81: “where \(j_i^\mu\) and \(j_f^\mu\) are the equivalent 4-currents.”

**Analysis.** `[DERIVED]` Equation (207) is algebraically Eq. (47), not Eq. (48). With \(\lvert\psi\rvert^2\) a number density (\(\mathrm{L}^{-3}\)), \(j^\mu\) has dimensions \(\mathrm{L}^{-4}\), whereas a 4-current density has \(\mathrm{C\,L^{-3}}\) for the temporal component and \(\mathrm{C\,L^{-2}T^{-1}}\) for spatial components; the missing \(q\chi/m\) supplies the scale. The downstream derivation uses only phases and proportionality, so the final kinematics is unaffected, but the labels “4-current” and “charge density” are dimensionally misleading.
**Correction.** Either write \(J^\mu=(q\chi/m)\frac{i}{2}[\cdots]\) in (207) and carry the scale, or explicitly define lowercase \(j^\mu\) as the unnormalized current and stop calling it the physical 4-current/charge density. Do not cite (48) while displaying (47).

### EQ-03 — Low — Eq. (208)–(209): the decomposition omits derivatives of the mixing coefficients unless \(a_1,a_2\) are spacetime constants

**Location:** p. 80–81 Eqs. (206)–(209); p. 81 definition of \(j_{if}^\mu\).
**Evidence.**
- `[OBSERVED]` p. 80: “using complex mixing functions \(a_1\) and \(a_2\) that keep the transitional wavefunction \(\psi\) normalized.”
- `[OBSERVED]` p. 81 Eq. (208): \(j^\mu=\lvert a_1\rvert^2j_i^\mu+\lvert a_2\rvert^2j_f^\mu+j_{if}^\mu\); no \(\partial^\mu a_1\) or \(\partial^\mu a_2\) appears.

**Analysis.** `[DERIVED]` Differentiating \(\psi=a_1\psi_i+a_2\psi_f\) in Eq. (207) produces terms such as \(a_1\psi_i\psi_i^*\partial^\mu a_1^*\) and \(a_1\psi_i\psi_f^*\partial^\mu a_2^*\), in addition to the displayed diagonal and cross terms. For example, with \(a_2=0\), \(j^\mu=\lvert a_1\rvert^2j_i^\mu+\lvert\psi_i\rvert^2\operatorname{Im}(a_1^*\partial^\mu a_1)\). These vanish only if \(a_1,a_2\) are spacetime constants (or under a special common gauge/phase choice, which is not stated). Because the paper calls them “functions” and uses a transition surface, the omission is a real gap unless constancy is intended.
**Correction.** State explicitly that \(a_1,a_2\) are taken constant during the instantaneous interaction, or add the \(\partial^\mu a_i\) terms and show they vanish/are neglected in the midpoint approximation.

### EQ-04 — Low — Eq. (217) is correct, but the prose misidentifies the amplitude four-vector as the grating’s wavevector/frequency

**Location:** p. 81 Eq. (217); p. 82 sentence after Eq. (218).
**Evidence.**
- `[OBSERVED]` Eq. (217): \(j_{if}^\mu\propto-\rho[\cos((\omega-\omega_0)t-\mathbf k\cdot\mathbf x+\zeta)]\left(\frac{\omega_0+\omega}{2},\frac{\mathbf k}{2}\right)\).
- `[OBSERVED]` p. 82: “a density … with a beat frequency of \(\Omega\equiv\omega-\omega_0\), a \(\mathbf k\) vector halfway to the final wavenumber (and thus momentum), and a frequency which is mid-way as well since [Eq. 218]”; then “phase velocity \(v_{ph}=\Omega/\mathbf k\).”

**Analysis.** `[DERIVED]` The cosine’s phase gradient is \((\partial_t,\nabla)\arg =(\Omega,-\mathbf k)\): its wavevector is the **full** \(\mathbf k\) and its frequency is \(\Omega\). The quantities \((\omega_0+\omega)/2\) and \(\mathbf k/2\) are the **amplitude** four-current components \(S^\mu/2\), not the grating phase wavevector/frequency. If the grating wavevector were \(\mathbf k/2\), the phase velocity would be \(2\Omega/k\), contradicting the stated \(\Omega/k\). Eq. (221) and the final formula correctly use full \(\mathbf k\) and \(\Omega\), so this is an interpretive error, not a propagation into Eq. (232).
**Correction.** Distinguish the current amplitude \(S^\mu/2\) from the phase wavevector \((\Omega/c,\mathbf k)\) (or \((\Omega,\mathbf k)\) in the paper’s mixed notation); state that the grating wavevector is \(\mathbf k\) and the midpoint frequency belongs to the amplitude prefactor.

### EQ-05 — Low — Eq. (223) omits the factor \(1/2\) and phase \(\zeta\) from the product-to-sum identity

**Location:** p. 83 Eq. (223).
**Evidence.** `[OBSERVED]` Eq. (223): \(\cos(\mathbf k_\gamma\cdot\mathbf x-\omega_\gamma t)\cos(\mathbf k\cdot\mathbf x-\Omega t-\zeta)=\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t)+\cdots\).
**Analysis.** `[DERIVED]` With \(A=\mathbf k_\gamma\cdot\mathbf x-\omega_\gamma t\) and \(B=\mathbf k\cdot\mathbf x-\Omega t-\zeta\),
\[
\cos A\cos B=\tfrac12\cos(A-B)+\tfrac12\cos(A+B)
=\tfrac12\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t+\zeta)
+\tfrac12\cos((\mathbf k_\gamma+\mathbf k)\cdot\mathbf x-(\omega_\gamma+\Omega)t-\zeta).
\]
The printed branch omits \(\tfrac12\) and \(+\zeta\). Since only the frequency/wavevector labels of the branch are subsequently used, \(\mathbf k'_\gamma=\mathbf k_\gamma-\mathbf k\) and \(\omega'_\gamma=\omega_\gamma-\Omega\) are unaffected.
**Correction.** Print the full identity or write “\(\propto\)”/“contains the branch” and retain \(\zeta\); do not write an exact equality with the coefficient/phase dropped.

### EQ-06 — Low — Eq. (200)/(202): transition-rate terminology and \(\rho(\omega)\) versus \(\rho(E_f)\) conversion are conflated

**Location:** p. 75 Eqs. (200)–(202) and prose.
**Evidence.**
- `[OBSERVED]` p. 75: “the transition probability from state \(i\) to state \(f\) is calculated by applying” Eq. (200) \(\Gamma_{i\to f}=\frac{2\pi}{\hbar}\lvert\langle f\rvert\hat H'\lvert i\rangle\rvert^2\rho(E_f)\).
- `[OBSERVED]` p. 75 Eq. (202): \(\rho(\omega)=\omega^2V/(\pi^2c^3)\).

**Analysis.** `[DERIVED]` \(\Gamma\) in Fermi’s golden rule is a rate (probability per unit time), not a probability. Eq. (202) is the density of EM modes per unit angular frequency including two polarizations: \(2\cdot V/(2\pi)^3\cdot4\pi k^2dk\) with \(k=\omega/c\). To use it in (200), one must convert \(\rho(E)=\rho(\omega)\,d\omega/dE=\rho(\omega)/\hbar\). The paper never prints this conversion, so a reader combining (200) and (202) directly would be off by \(\hbar\). Neither equation is algebraically wrong in isolation.
**Correction.** Call \(\Gamma\) a transition rate; explicitly write \(\rho(E_f)=\rho(\omega_f)/\hbar=V\omega_f^2/(\pi^2c^3\hbar)\), or state that (202) is a per-\(\omega\) density not to be substituted directly into (200).

### EQ-07 — Low — The claimed pole of Eq. (235) at the electron frequency does not exist

**Location:** p. 84 Eq. (235) and the following paragraph.
**Evidence.**
- `[OBSERVED]` Eq. (235): \(\omega'_\gamma/\omega_\gamma=1/[1+(\omega_\gamma/\omega_0)(1-\cos\theta)]\).
- `[OBSERVED]` p. 84: “An experiment utilizing polychromatic gamma rays via synchrotron radiation could sweep this transfer function to produce a logarithmic chart with a pole exactly at this frequency.”

**Analysis.** `[DERIVED]` For physical \(\omega_\gamma\ge0\) and \(\theta\in[0,\pi]\), \(1-\cos\theta\ge0\), so the denominator is \(\ge1\). At \(\omega_\gamma=\omega_0\), the ratio is \(1/(2-\cos\theta)\), finite (between \(1/3\) and \(1\)); there is no pole. The rational function’s only finite zero of the denominator is \(\omega_\gamma=-\omega_0/(1-\cos\theta)<0\) (or none at \(\theta=0\)), on the negative real axis. Thus sweeping the transfer function does not produce a positive-frequency pole at \(\omega_0\).
**Correction.** Delete “pole”; describe the smooth roll-off with scale \(\omega_0/(1-\cos\theta)\). If a resonance/pole in a cross-section is intended, it must be derived (e.g. from a model of the interaction) and cannot be inferred from (235).

### EQ-08 — Low — Minor cross-reference/wording slips: Eq. (229) cites (223) instead of (222); Eq. (226) calls vacuum speed \(c\) a medium speed

**Location:** p. 83 above Eq. (229); p. 83 above Eq. (226).
**Evidence.**
- `[OBSERVED]` p. 83: “Now, eliminating the electron’s final frequency \(\omega\), which is not directly observed by the experiment, via (223):” followed by Eq. (229) \(\omega=\omega_0+\omega_\gamma-\omega'_\gamma\).
- `[OBSERVED]` p. 83: “In general, for any wave traveling in a medium with speed \(c\), the dispersion relation is fixed with the linear form:” followed by Eq. (226) \(\omega_\gamma=c\lvert\mathbf k_\gamma\rvert\).

**Analysis.** `[DERIVED]` The relation \(\Omega\equiv\omega-\omega_0=\omega_\gamma-\omega'_\gamma\) used to obtain (229) is Eq. (222), not (223) (which is the product-to-sum identity). Eq. (226) is the vacuum dispersion \(\omega=c\lvert\mathbf k\rvert\); saying “in a medium with speed \(c\)” is physically misleading (a medium has phase speed \(c/n\), and the paper has not introduced a medium index). Both are editorial/non-propagating.
**Correction.** Cite (222) before (229); state “in vacuum (speed \(c\))” before (226).

---

## 5. Known first-wave findings independently re-verified (not re-scored as new)

| Known issue | First-wave reference | Independent check in this pass |
|---|---|---|
| Eq. (234) missing \(2\pi\) | 03-experimental F-02 | Substituting \(\omega_0=mc^2/\chi\) into (233) gives \(2\pi\chi/(mc)=h/(mc)\); (234) gives \(\chi/(mc)=\bar\lambda_C\), short by \(2\pi\). Eq. (238) uses \(2\pi c/\lambda_C\), confirming (234) is the outlier. |
| Table 1/2 data provenance, \(\hbar\)-independence, uncertainty | 03 F-03, F-04; 00 F-15 | Recomputed 122.146, 128.245, 120.796 EHz; mean 123.729, sample SD 3.969. \(\theta=\pm5^\circ\) gives ±10.65 and ±6.45 EHz, far larger than the reported ±3.9. Table 2 \(123.559\) EHz = \(m_ec^2/h\) reproduced. |
| Eq. (247) square-root typo | 03 F-12 | \((\sqrt{mc})^2=mc\), not \(mc^2\); following text’s “\(\sqrt m\)” confirms intended \((\sqrt m\,c)^2\). |
| Appendix C circular \(\alpha\), 98.75% fit/rejection, false “minute” sensitivity, no real solution for \(\gamma=1/(2\pi)\) | 00 F-19; 03 F-10; 05 F1/F2 | Derived Eq. (254)–(256) algebra; \(m_{\rm pred}/m=0.9875646\); root \(1/\alpha=134.9456\) for \(\gamma=2,\delta=1.615\); \(\delta=1.5\to 1/\alpha=138.487\), \(\delta=2.0\to122.925\). For \(\gamma=1/(2\pi)\), W argument \(=-3.9489<-1/e\). |
| Eq. (240)–(243) thin-shell/Poincaré assumptions | 00 F-19 table; 03 note | Algebra checked: \(U_{\rm em}=e^2/(8\pi\epsilon_0a)=m_ec^2/2=255.499\) keV at \(r_e\); doubling via \(U_{\rm stress}=U_{\rm em}\) gives \(mc^2\). Shell/zero-field-inside assumption unstated. |
| Eq. (246)/(250) core-constant convention | 03 note | Kelvin formula verified with \(\delta=7/4\) for uniform solid core; loop formula \(\delta=2\) for surface current and \(7/4\) for uniform DC current. Paper imports \(\delta=1.615\) from NLSE without deriving the EM analogy. |
| Appendix A \(g^{(2)}(0)\) / PCSFT argument | 00 F-18; 03 F-11 | \(g^{(2)}(0)=1+\operatorname{Var}(I)/\langle I\rangle^2\ge1\) for positive stationary classical intensity; interference changes \(I(t)\), not its nonnegativity. No quantitative model or data reproduction is supplied. |
| Appendix B Bell/nonlocality evasion | 00 F-04; 08 A-03 | A continuous local field is itself a hidden-variable/beable ontology; Bell’s theorem applies unless nonlocal dynamics are supplied. Paper supplies no nonlocal kernel/no-signaling proof and its derived Lagrangian is local. |

---

## 6. Lorentz-invariance and derivation-status claims

| Claim | Page | Status | Evidence / analysis |
|---|---:|---|---|
| \(K^\mu=(\omega/c,\mathbf k)\) and \(K_i^\mu=(\omega_0/c,\mathbf 0)\) are four-vectors | 80 | **Correct definition** | Consistent with \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\) and \(\omega^2=\omega_0^2+c^2\lvert\mathbf k\rvert^2\). However \(S^\mu=(\omega_0+\omega,\mathbf k)\) in (213) violates this convention; see EQ-01. |
| “The following dispersion relation … was previously derived from Lorentz invariance alone” (Eq. 225) | 83 | **Qualified** | The mass-shell relation is Lorentz-covariant for \(K^\mu=(\omega/c,\mathbf k)\), but it also uses the rest-frame frequency \(\omega_0\) and the identification of \(E=\chi\omega\), \(\mathbf p=\chi\mathbf k\), and the mass shell. Lorentz invariance alone does not select the free electron dispersion without those inputs. |
| “This result was arrived at without invoking kinematics, only Lorentz invariance and the soliton’s conservation condition … energy or momentum was not even mentioned, only frequencies and wavenumbers” | 83 | **Overstated / `[INFERENCE]`** | `[OBSERVED]` p. 83. Equations (222)–(232) are the standard relativistic energy–momentum matching in wave variables: (222)/(229) impose energy conservation, (224)/\(\mathbf k'_\gamma=\mathbf k_\gamma-\mathbf k\) impose momentum matching, and (225)–(232) use the massless and massive dispersion relations. Expressing energy and momentum as \(\omega\) and \(\mathbf k\) is not an alternative to kinematics; the soliton ontology supplies an interpretation of those kinematic inputs (cf. known 00-F-15/03-F-01). |
| “Lorentz-invariant nonlocal operators lie completely outside [local instability] framework … intrinsic length scale through nonlocality … can prevent exponential growth or finite-time blow-up” | 86 | **`[INFERENCE]` / unsupported** | `[OBSERVED]` p. 86. The local stability theorems do assume local elliptic operators, so they do not directly apply; but no nonlocal operator, energy functional, or proof of stability is supplied. “Can prevent” is a conjecture, not a mathematical result. |
| “Lorentz invariance + charge/energy conservation produces Maxwell’s equations directly as Poincaré had proven long ago” | 88 | **Overstated** | `[OBSERVED]` p. 88. Lorentz covariance constrains the form of Maxwell’s equations; deriving them also requires the electromagnetic action/field-strength structure and source coupling. This is a foundational claim outside the equation range, but it should not be read as a derivation from kinematics alone. |
| Nonlocal field is Lorentz-invariant while Bell correlations are reproduced without signaling | 86, 92 | **Unsupported** | No nonlocal kernel or Lorentz-covariant dynamics is written; the only derived Lagrangian is local, and no no-signaling proof is supplied. Appendix B’s claim that the framework is nonlocal does not by itself establish Lorentz consistency. |

**Bottom line on Lorentz-invariance claims.** The paper’s kinematic equations (222)–(232) are consistent with special-relativistic wave kinematics; they are not an independent derivation of Compton kinematics from soliton ontology. The only direct four-vector inconsistency in this range is Eq. (213) (missing \(1/c\), EQ-01). The nonlocal-instability and Bell/no-signaling claims remain unformalized `[INFERENCE]`/`[UNVERIFIED]` assertions.

---

## 7. Appendix A and B mathematical claims (unnumbered)

| Claim | Page | Status | Evidence / analysis |
|---|---:|---|---|
| “Classical stochastic fields satisfy \(g^{(2)}(0)\ge1\) by the Cauchy–Schwarz inequality” | 91 | **Correct** (for stationary positive intensity) | For \(I(t)\ge0\), \(g^{(2)}(0)=\langle I^2\rangle/\langle I\rangle^2=1+\operatorname{Var}(I)/\langle I\rangle^2\ge1\). |
| “Antibunched light violates this bound” | 91 | **Correct as a statement about ideal intensity correlations** | Measured \(g^{(2)}(0)<1\) cannot arise from a stationary nonnegative classical intensity without detector conditioning/postselection/dead-time effects; the source/detector model is not supplied. |
| “Classical waves interfere, and interference can produce correlation functions violating these bounds … superposition of amplitude differs from superposition of intensity” | 91 | **DEFECT** (known F-18/F-11) | Interference changes \(I(t)=\lvert E(t)\rvert^2\) while keeping \(I(t)\ge0\); it cannot make the normalized second moment fall below 1. If a different correlation function is meant, it is undefined and no calculation is given. |
| “Detectors passively measure time-averaged intensity; accounting for detector discrete modes, antibunching emerges from source dynamics” | 91 | **Qualified / unsupported** | Detector dead time and source relaxation can affect measured click correlations, but no detector response model, stochastic-field calculation, or fit to antibunching data is presented. |
| “PCSFT reproduces both bunching and antibunching within classical signal theory” | 91 | **`[UNVERIFIED]` from paper; cited only** | No PCSFT equations or data are shown; cited [77,78] not independently read in this pass. The paper itself says PCSFT is incomplete. |
| “Bell’s theorem proves no local hidden-variable theories reproduce Hilbert-space correlations and entanglements” | 92 | **Correct with standard assumptions** | Bell inequalities rule out local realistic models satisfying measurement independence/free choice; the “entanglements” wording is loose but the core theorem statement is standard. |
| “There are no hidden variables beneath the field ontology for Bell’s theorem to constrain” | 92 | **DEFECT** (known F-04) | A continuous classical field configuration is an ontic beable/hidden-variable space. If its dynamics are local, Bell’s theorem constrains it; declaring it nonlocal does not remove the need for a nonlocal dynamics. |
| “Bell’s theorem does not refute nonlocal realistic theories but demands them instead” | 92 | **Overstatement / DEFECT** | Bell violations rule out local realism under standard assumptions; they do not uniquely demand nonlocal realism (nonrealist, measurement-dependent, superdeterministic alternatives remain). |
| “Bell’s theorem is not relevant here … continuous spacetime-filling ontic field, similar to QED but without quantization” | 92 | **DEFECT / evasion** (known F-04) | Relevance depends on dynamics, not on calling the field ontic. The paper’s derived Lagrangian is local, and no Lorentz-invariant nonlocal kernel or no-signaling proof is provided; “similar to QED without quantization” is not a model of entanglement correlations. |
| “Bell’s inequality fails to constrain Bohmian mechanics” | 92 | **Correct in the stated sense** | Bohmian mechanics is explicitly nonlocal, so the locality premise of Bell’s inequality does not apply. |
| “The only criticism of Bohmian mechanics is the pilot wave … which must ultimately violate Lorentz invariance” | 92 | **Overstatement** | Bohmian mechanics also faces preferred-foliation/no-signaling, contextuality, and empirical-equivalence issues; the paper’s own nonlocal field would face the same Lorentz/no-signaling problem. |
| “Bohm’s 1952 papers revealed the fatal flaw in von Neumann’s proof” | 92 | **Historically broadly correct, conceptually shortened** | Bell credited Bohm’s construction with exposing the restrictive assumptions of von Neumann’s no-go theorem; “invalid” is too strong—the theorem is valid under its assumptions, which are too restrictive for hidden variables. |

---

## 8. Standalone numerical and algebraic checks

All checks used Python 3 standard library (`math`), with Lambert \(W_{-1}\) obtained by bracketing bisection on \(we^w=x\), \(w\le-1\); no repository files or gates were touched. Values use CODATA 2022 inputs as printed in Table 2: \(c=299\,792\,458\ \mathrm{m\,s^{-1}}\), \(h=6.62607015\times10^{-34}\ \mathrm{J\,s}\), \(\hbar=h/(2\pi)\), \(e=1.602176634\times10^{-19}\ \mathrm C\), \(m_e=9.1093837139\times10^{-31}\ \mathrm{kg}\), \(\alpha=7.2973525643\times10^{-3}\).

| Check | Formula/input | Result |
|---|---|---|
| Eq. (234) factor | \(\omega_0=mc^2/\chi\), \(\chi=\hbar\) | Eq. (233): \(h/(m_ec)=2.426310235\times10^{-12}\) m; Eq. (234): \(\hbar/(m_ec)=3.861592674\times10^{-13}\) m; ratio \(2\pi\). |
| Table 1 row values | Eq. (236) with \(f,f',\theta\) | Cs-137 \(90^\circ\): 122.146 EHz; Cs-137 \(120^\circ\): 128.245 EHz; Tl-208 \(180^\circ\): 120.796 EHz. |
| Eq. (237) mean/SD | three values above | Mean 123.729 EHz; sample SD 3.969 EHz; population SD 3.240 EHz. Reported \(123.7\pm3.9\) approximates sample SD but ignores input errors. |
| Propagated errors | \(\partial f_0/\partial f'\) and \(\partial f_0/\partial\theta\) at stated ± values | Cs-137 \(90^\circ\): \(\sigma_{f'}=1.55\), \(\sigma_\theta=10.65\), quadrature 10.76 EHz; Cs-137 \(120^\circ\): \(\sigma_{f'}=1.41\), \(\sigma_\theta=6.45\), quadrature 6.61 EHz. |
| Table 2 \(f_0\) | \(m_ec^2/h\) | \(123.5589965\) EHz; matches \(123.559\). |
| Eq. (240)–(243) | \(\epsilon_0\) from \(\alpha\), \(r_e=e^2/(4\pi\epsilon_0m_ec^2)\) | \(r_e=2.817940320\times10^{-15}\) m; \(U_{\rm em}=e^2/(8\pi\epsilon_0r_e)=255\,499.5\) eV \(=m_ec^2/2\); total \(2U_{\rm em}=511\) keV. |
| Eq. (245) | \(r_e/\bar\lambda_C\), \(\bar\lambda_C=\hbar/(m_ec)\) | \(\bar\lambda_C=3.861592674\times10^{-13}\) m; ratio \(=7.2973525643\times10^{-3}\), matching printed CODATA value. |
| Eq. (254)/(255) | \(\alpha=7.2973525643\times10^{-3}\), \(\beta=\kappa=1\), \(\gamma=2\), \(\delta=1.615\) | \(m_{\rm pred}/m=0.987564586=98.7565\%\). |
| Eq. (256) root | \(W_{-1}(-e^{1.615}/(64\pi))\) | \(W_{-1}=-5.369312922\); \(1/\alpha=134.945552\), \(\alpha=7.410396144\times10^{-3}\) (+1.549% vs CODATA). |
| Sensitivity of Eq. (256) | Solve Eq. (254) for \(\alpha\) with fixed \(\gamma=2\) | \(\delta=1.5\to 1/\alpha=138.487\) (\(-1.05\%\) in \(\alpha\)); \(\delta=1.7\to132.314\) (+3.57%); \(\delta=2.0\to122.925\) (+11.48%). \(d\ln\alpha/d\delta=0.2281\) at \(\delta=1.615\). |
| Physical ring \(\gamma=1/(2\pi)\) | Argument of \(W_{-1}\) in (256) | \(-e^{1.615}/(16\pi\gamma^2)=-3.948894<-1/e=-0.367879\); outside domain; no real solution. Real branch requires \(\delta\le\ln(4/(\pi e))=-0.7584\), so \(\delta=1.615\) or \(7/4\) fail. |
| Line-broadening Fourier transform (p. 74) | \(w(t)=e^{-t/(2\tau)}e^{i\omega_0t}\), \(t\ge0\) | \(\lvert\tilde w(\omega)\rvert^2\propto[(\omega-\omega_0)^2+(1/2\tau)^2]^{-1}\): HWHM \(1/(2\tau)\), FWHM \(1/\tau\). The paper’s \(\Gamma\propto1/\tau\) is correct. |
| Eq. (223) identity | \(A=\mathbf k_\gamma x-\omega_\gamma t\), \(B=\mathbf kx-\Omega t-\zeta\) | Exact expansion has \(\frac12\cos(A-B)+\frac12\cos(A+B)\), with phases \(+\zeta\) and \(-\zeta\); printed equality lacks both. |
| Eq. (235) denominator | \(D=1+(\omega_\gamma/\omega_0)(1-\cos\theta)\) | \(D\ge1\) for all \(\omega_\gamma\ge0\), \(\theta\in[0,\pi]\); no positive-frequency pole. |
| Eq. (213) dimensions | \(K^\mu=(\omega/c,\mathbf k)\); \(\partial^\mu\phi\) | \(\partial_t\phi\sim\mathrm{s}^{-1}\), spatial \(\nabla\phi\sim\mathrm{m}^{-1}\); multiplying by \(1/c\) in time is mandatory. \(S^\mu=(\omega_0+\omega,\mathbf k)\) is dimensionally mixed. |

---

## 9. Coverage, confidence, and gaps

**Coverage statement.** Every numbered equation **199–256** has a row in §3 (58/58), with page, printed equation, description, provenance, status, severity where applicable, and evidence. Appendix A/B unnumbered mathematical claims are assessed in §7. Appendix C equations 239–256, including the self-energy, vortex/inductance analogy, ring ansatz, 98.75% fit, Lambert-W inversion, and \(\alpha\) circularity, are covered. Known first-wave overlaps are cross-referenced in §5 and not padded as new findings.

**Confidence.**
- **High** confidence in equation transcription and algebra: equation-bearing pages were inspected as rendered PDF images or exact PDF text; symbols, factors, and signs were independently checked.
- **High** confidence in the numerical checks in §7: arithmetic was reproduced with standard-library Python; CODATA inputs match the paper’s Table 2.
- **Medium-high** confidence in the new findings EQ-01–EQ-08: EQ-01, EQ-03, EQ-05, and EQ-06 are direct algebra/dimensional consequences; EQ-04 and EQ-07 depend on reading the prose claims charitably; EQ-02 depends on whether the author intended normalized \(j^\mu\) or physical \(J^\mu\).
- **Medium** confidence in severity labels and in the conceptual assessment of the soliton ontology; those are `[INFERENCE]` judgments, not mathematical proofs.

**Gaps and non-claims.**
- No independent full-text verification of historical/sociological citations [62,63,71,72,77,78,82] was performed; the audit confines itself to what the paper prints and to arithmetic/standard formulas.
- The Wheeler–Feynman action (80) was not re-derived from a microscopic model here; equation audit 10 checked its formal symmetric-Green-function prefactor. Appendix C (239)–(240) is assessed as standard thin-shell electrostatics, not as a derivation of the unknown soliton stress.
- The Kelvin vortex formula (246) and loop inductance formula (250) were checked against standard asymptotic forms and dimensions; no full numerical hydrodynamic/Neumann integration was performed. External convention checks used standard literature (`https://arxiv.org/abs/1204.1486`; vortex-core constants summarized in Sullivan et al. 2008 and standard fluid-dynamics references).
- Appendix A’s PCSFT claim and Appendix B’s historical claims about Bohm, Bell, and von Neumann were not exhaustively sourced; they are marked `[UNVERIFIED]`/`[INFERENCE]` where appropriate. No fabricated source or quotation is used.
- The paper’s broader claims that the Compton derivation is independent of standard kinematics, that \(\omega_0\) is measured independently of \(\hbar\), and that the toy ring model tests the origin of \(\alpha\) are evaluated in the first-wave audits (00-F-15/F-19, 03-F-02–F-10, 05-F1/F2); this audit confirms their equation-level basis and adds only the new algebra/notation findings above.
