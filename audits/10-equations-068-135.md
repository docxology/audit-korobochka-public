# Audit 10 — Numbered equations 68–135 (Sections 10.1–10.4, pp. 37–53)

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo 18109461 (DOI 10.5281/zenodo.18109461), pp. 37–53.
**Scope:** Every numbered equation 68 through 135. Equations are transcribed from the 104-page PDF; page numbers below are printed pages (= PDF pages).
**Method:** Direct reading of the PDF pages (rendered images and `pdftotext -layout`), independent algebra, and standalone SymPy 1.14 checks in an ephemeral venv. No repository gates, tests, linters, or git commands were run. Evidence labels: `[OBSERVED]` directly seen/quoted; `[DERIVED]` independent calculation/logic; `[INFERENCE]` judgment; `[UNVERIFIED]` inaccessible.
**Conventions in force:** The paper uses metric signature \((+,-,-,-)\) (seen explicitly in Eq. (88)), \(A^\mu=(\phi/c,\mathbf A)\)-type four-potentials, and \(\rho=\psi^*\psi\). \(j^\mu\) is defined by Eq. (47) as \(j^\mu=\frac{i}{2}(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)=\rho\partial^\mu\theta\).

---

## 1. Bottom line

**The equation set 68–135 is mostly algebraically sound, but it contains one consequential sign error in the coupled Maxwell equation, a compensating sign error in the Noether current, a free-index typo in the free Maxwell equation, and an undefined division/index step in the compatibility argument.** The final coupled Klein–Gordon form (134) is the standard minimally coupled complex-scalar equation once the paper’s own \(g_2=g_1^2/4\), \(g_3=0\) are imposed; it is not an independent consequence of the claimed uniqueness argument because the KG kinetic/mass structure was inserted by inspection at (86)/(88).

Key results:

- **Confirmed independently (new or refined):** Eqs. (73), (80) (prefactor), (92)–(94), (99), and the entire \(D_\mu D^\mu\) chain (123)–(135) are algebraically correct as printed (modulo the conventions and the caveats below).
- **New defects found in this pass:** Eq. (84) free-index mismatch; Eq. (90) mixed-index shorthand; Eq. (120) scalar/vector index and division defect; a sign nuance in the corrected compatibility relation (115); and the formal coincidence-point divergence of the Wheeler–Feynman action (80).
- **Confirmed from the first wave, independently rederived:** Eq. (100) has the wrong sign for the \(2g_2A^\nu\rho\) term relative to the stated \(L_{\text{int}}\); Eqs. (112)–(114) have the opposite sign for the \(g_1A^\mu\rho\) Noether term. The two errors cancel in Eq. (115) for the \(g_2\) coefficient, but the corrected \(g_3\) sign is not the printed one (immaterial after (117) sets \(g_3=0\)).
- **Derivation status:** (86)/(88) and the KG structure are assumed/reverse-engineered (first-wave F-01), not derived from Lorentz invariance plus a most-general Lagrangian. The coupling chain (97)–(134) is derived conditionally from that assumed free Lagrangian.

### Status summary for Eqs. 68–135

| Status | Count |
|---|---:|
| Correct | 48 |
| Conditional | 5 |
| Error | 4 |
| Contradicted | 4 |
| Typo | 3 |
| Undefined | 2 |
| Duplicate (algebraically correct) | 2 |
| **Total** | **68** |

Counts are from the row-by-row table in §2; "Duplicate" entries (95, 96) are also algebraically correct. The three "Typo" rows are (84), (102), and (120); "Undefined" rows are the conceptual (75)/(76); "Conditional" rows are (90), (116), (117), (118), and (121). The four "Error" rows are (100), (112), (113), and (114); "Contradicted" rows are (70) (against 35), (103) and (104) (inherited from 100), and (115) (inherited; see EQ-04). Eq. (102) corrected to typo in Wave 3; exact row status is authoritative.

### Explicit sign audit for the requested equations

| Eq. | Printed sign / structure | Independent result |
|---:|---|---|
| (100) | \(+2g_2A^\nu\rho\); \(+g_1j^\nu\); \(+g_3\partial^\nu\rho\) | `[DERIVED]` The \(g_2\) term has the **wrong sign**; the correct variation of (97) gives \(-2g_2A^\nu\rho\). The \(g_1\) and \(g_3\) signs are correct relative to (97), but \(1/(\mu_0)\) and \(\kappa\) are missing in this schematic equation. |
| (112) | \(i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+g_1A^\mu\rho\) | `[DERIVED]` The first term is correct; the \(A\rho\) term has the **wrong sign**, should be \(-g_1A^\mu\rho\). |
| (114) | \(g_1\partial_\mu j^\mu=-\frac12g_1^2\partial_\mu(A^\mu\rho)\) | `[DERIVED]` With the corrected (112), the RHS is **positive**: \(g_1\partial_\mu j^\mu=+\frac12g_1^2\partial_\mu(A^\mu\rho)\). |
| (115) | \((2g_2-\frac12g_1^2)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\) | `[DERIVED]` Internally follows from printed (103)+(114); the \(g_2\) coefficient is the same after correcting both sign errors, but the \(g_3\) term changes sign. Final \(g_2=\frac14g_1^2\) survives only because the two sign errors cancel; the derivation as printed is not sign-consistent. |
| (127) | \(\partial_\mu\partial^\mu\psi+\frac{m^2c^2}{\chi^2}\psi-ig_1A^\mu\partial_\mu\psi-\frac{g_1^2}{4}A_\mu A^\mu\psi-\frac{ig_1}{2}\psi\partial_\mu A^\mu=0\) | `[DERIVED]` Exact sign-for-sign match with the expansion of \(D_\mu D^\mu\psi\) for \(D^\mu=\partial^\mu-i\frac{g_1}{2}A^\mu\). No sign defect. |
| (134) | \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\) | `[DERIVED]` Algebraically correct standard minimally coupled scalar KG equation with the paper’s \(D^\mu=\partial^\mu-\frac{iq}{\hbar}A^\mu\). Its \(D\)-sign implies \(V=-q\phi\) in the nonrelativistic limit, opposite to Eq. (155) (F-03); the equation is internally consistent only with one of the two charge conventions. |

---

## 2. Complete equation table (68–135)

### 2.1 Equations 68–91 (pp. 37–44)

| Eq. | Page | Equation as printed | Description | Derivation status | Status | Severity | Evidence / independent check |
|---:|---:|---|---|---|---|---|---|
| 68 | 37 | \(S=\int_0^T L\,dt=\int_0^T (K-V)\,dt\) | Action as time integral of \(K-V\) | Definition | Correct | — | `[OBSERVED]` p. 37. Standard definition; consistent with (74). |
| 69 | 37 | \(\frac{d}{dt}\left(\frac{\partial L}{\partial \dot q_i}\right)=\frac{\partial L}{\partial q_i}\) | Euler–Lagrange equation for generalized coordinates | Definition/standard | Correct | — | `[OBSERVED]` p. 37; standard. |
| 70 | 38 | \(S=-\alpha\int_a^b ds=-\alpha c\int_a^b d\tau=\int_a^b L\,dt\) | Covariant free-particle action | Assumed (point particle) | Contradicted (vs 35) | Low | `[OBSERVED]` p. 38. Standard sign for \(L=-mc^2\sqrt{1-v^2/c^2}\), but conflicts with the positive sign \(S=+mc^2\int d\tau=\chi\theta\) in (35). Cross-ref 01-F-08. |
| 71 | 38 | \(dt=\gamma d\tau\) | Time dilation | Standard | Correct | — | `[OBSERVED]` p. 38. |
| 72 | 38 | \(L=-\alpha c\frac{1}{\gamma}=-\alpha c\sqrt{1-\frac{v^2}{c^2}}\) | Free-particle Lagrangian from (70) | Derived | Correct | — | `[OBSERVED]` p. 38. From \(L\,dt=-\alpha c\,d\tau\), \(dt=\gamma d\tau\). |
| 73 | 38 | \(L=T\approx-\alpha c\left(1-\frac{1}{2}\frac{v^2}{c^2}\right)=-\alpha c+\frac{\alpha v^2}{2c}\) | Nonrelativistic expansion; \(\alpha=mc\) | Derived | Correct | — | `[OBSERVED]` p. 38. SymPy series gives \(mv^2/2-mc^2+O(v^4)\) for \(\alpha=mc\). |
| 74 | 38 | \(L=-mc^2\sqrt{1-\frac{v^2}{c^2}}\) | Free-particle Lagrangian after fixing \(\alpha=mc\) | Derived | Correct | — | `[OBSERVED]` p. 38. SymPy series confirms \(-mc^2+mv^2/2+O(v^4)\); standard. |
| 75 | 39 | \(\Phi^{\mu\nu}=F^{\mu\nu}+\sum_i S_e[\psi_i]\) | Conceptual partition of unified field; \(S_e\) undefined | Definition/illustrative | Undefined | Low | `[OBSERVED]` p. 39. Text calls it "merely illustrative"; \(S_e[\psi_i]\) has no mathematical definition here. |
| 76 | 39 | \(L[\Phi]\approx L_f[F^{\mu\nu}]\oplus L_e[S_e[\psi]]\oplus L_i[F^{\mu\nu}\otimes S_e[\psi]]\oplus(\text{higher orders})\) | Conceptual operator split | Definition/illustrative | Undefined | Low | `[OBSERVED]` p. 39. \(\oplus\) and the decomposition are not defined mathematically; used only as motivation. |
| 77 | 39 | \(B(a_1x_1+a_2x_2,y)=a_1B(x_1,y)+a_2B(x_2,y)\) | Bilinearity in first argument | Definition | Correct | — | `[OBSERVED]` p. 39. |
| 78 | 39 | \(B(x,a_1y_1+a_2y_2)=a_1B(x,y_1)+a_2B(x,y_2)\) | Bilinearity in second argument | Definition | Correct | — | `[OBSERVED]` p. 39. |
| 79 | 40 | \(L_{f,\text{sourced}}=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}-A_\mu J^\mu\) | Sourced Maxwell Lagrangian | Standard/assumed | Correct | — | `[OBSERVED]` p. 40. With \((+,-,-,-)\), variation gives \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\), matching (49). |
| 80 | 40 | \(S_f=-\frac{\mu_0}{8\pi}\iint d^4x\,J_\mu(x)\delta((x-x')^2)J^\mu(x')\,d^4x'\) | Wheeler–Feynman nonlocal action | Assumed/formal | Correct (formal) | Low | `[OBSERVED]` p. 40. `[DERIVED]` Symmetric massless Green function \(G_{\rm sym}=\frac{1}{4\pi}\delta(x^2)\) gives on-shell \(-\frac{\mu_0}{2}\int J G_{\rm sym}J=-\frac{\mu_0}{8\pi}\int J\delta J\); prefactor correct. Formal collision-point divergence; see EQ-05. |
| 81 | 40 | \(S_f=\sum_{i,j}J_\mu(x_i)K_{ij}J^\mu(x_j)\) | Discrete matrix version of (80) | Derived/schematic | Correct | — | `[OBSERVED]` p. 40. Schematic discretization; diagonal \(i=j\) and measure weights are not specified (cf. EQ-05). |
| 82 | 41 | \(L_f=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) | Free Maxwell Lagrangian | Standard | Correct | — | `[OBSERVED]` p. 41; duplicate of (95). |
| 83 | 41 | \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\) | Field strength | Definition | Correct | — | `[OBSERVED]` p. 41. |
| 84 | 41 | \(\Box A^\mu-\partial^\nu(\partial_\mu A^\mu)=0\) | Free Maxwell equation in terms of \(A\) (gauge-fixed form omitted) | Derived | Typo | Low | `[OBSERVED]` p. 41. Free-index mismatch: first term free \(\mu\), second free \(\nu\). Correct: \(\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)=0\). See EQ-01. |
| 85 | 41 | \(\Box A^\mu=0\) | Maxwell equation in Lorenz gauge \(\partial_\mu A^\mu=0\) | Derived | Correct | — | `[OBSERVED]` p. 41. |
| 86 | 41 | \(\Box\psi+\frac{m^2c^2}{\chi^2}\psi=\partial^\mu\partial_\mu\psi+\frac{m^2c^2}{\chi^2}\psi=0\) | Free Klein–Gordon equation | Assumed/known | Correct | — | `[OBSERVED]` p. 41. Standard KG with \((+,-,-,-)\); but it is an input, then reverse-engineered into (88) (F-01). |
| 87 | 41 | \(\partial_\mu\left(\frac{\partial L}{\partial(\partial_\mu\psi)}\right)-\frac{\partial L}{\partial\psi}=0\) | Euler–Lagrange equation for complex scalar | Definition/standard | Correct | — | `[OBSERVED]` p. 41; standard. |
| 88 | 42 | \(L_e=\partial^\mu\psi^*\partial_\mu\psi-\frac{m^2c^2}{\chi^2}\psi^*\psi=\frac{1}{c^2}\lvert\partial_t\psi\rvert^2-\lvert\nabla\psi\rvert^2-\frac{m^2c^2}{\chi^2}\lvert\psi\rvert^2\) | Free complex-scalar Lagrangian | Constructed to reproduce (86) | Correct (assumed) | — | `[OBSERVED]` p. 42. Variation gives (86); real and standard. Derivation status: reverse-engineered from (86) (F-01). |
| 89 | 42 | \(\frac{\partial L}{\partial\psi^*}=-\frac{m^2c^2}{\chi^2}\psi,\quad\frac{\partial L}{\partial(\partial_\mu\psi^*)}=\partial^\mu\psi\) | Derivatives of \(L_e\) | Derived | Correct | — | `[OBSERVED]` p. 42. |
| 90 | 44 | \([A^\mu]:1,\ [\psi]:1,\ [\partial_\mu]:1,\ [F=\partial_\mu A^\nu-\partial_\nu A^\mu]:2\) | Dimensional-order counting scheme | Heuristic | Conditional | Low | `[OBSERVED]` p. 44; the text calls the procedure "mainly heuristic." The \(F\) shorthand mixes index heights and \(L\) is called "units of energy" while the counts are monomial order; see EQ-02 and F-05/F-11. |
| 91 | 44 | \(L'=\kappa_1L_f+\kappa_2L_e\) | Sum of decoupled Maxwell and KG Lagrangians | Definition | Correct | — | `[OBSERVED]` p. 44. |

### 2.2 Equations 92–121 (pp. 46–51)

| Eq. | Page | Equation as printed | Description | Derivation status | Status | Severity | Evidence / independent check |
|---:|---:|---|---|---|---|---|---|
| 92 | 46 | \(A^\mu(\psi^*\partial_\mu\psi+\psi\partial_\mu\psi^*)=A^\mu\partial_\mu(\psi^*\psi)\) | Product-rule identity | Derived | Correct | — | `[OBSERVED]` p. 46. |
| 93 | 46 | \(A^\mu\partial_\mu(\psi^*\psi)+(\partial_\mu A^\mu)\psi\psi^*=\partial_\mu(A^\mu\psi\psi^*)\) | Product-rule identity | Derived | Correct | — | `[OBSERVED]` p. 46. |
| 94 | 47 | \(A^\mu(\psi^*\partial_\mu\psi+\psi\partial_\mu\psi^*)=\partial_\mu(A^\mu\psi\psi^*)-(\partial_\mu A^\mu)\psi\psi^*\) | Rearrangement of (93) | Derived | Correct | — | `[OBSERVED]` p. 47; `[DERIVED]` follows from (92)–(93). |
| 95 | 47 | \(L_f=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) | Free Maxwell Lagrangian (restated) | Standard | Duplicate (of 82) | — | `[OBSERVED]` p. 47. Correct. |
| 96 | 47 | \(L_e=\partial^\mu\psi^*\partial_\mu\psi-\frac{m^2c^2}{\chi^2}\psi^*\psi\) | Free KG Lagrangian (restated) | Constructed | Duplicate (of 88) | — | `[OBSERVED]` p. 47. Correct. |
| 97 | 47 | \(L_{\text{int}}=g_1\frac{i}{2}A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)+g_2A_\mu A^\mu\psi^*\psi+g_3(\partial_\mu A^\mu)\psi^*\psi\) | Leading mixed interaction | Constructed from monomial list | Correct | — | `[OBSERVED]` p. 47. `[DERIVED]` First term is Hermitian for real \(A\); it equals \(-g_1A^\mu j_\mu\) with \(j^\mu\) of (47). |
| 98 | 47 | \(L=L_f+\kappa(L_e+L_{\text{int}})\) | Total Lagrangian | Definition | Correct | — | `[OBSERVED]` p. 47. |
| 99 | 47 | \(L_f=-\frac{1}{2\mu_0}[(\partial_\mu A_\nu)(\partial^\mu A^\nu)-(\partial_\mu A^\mu)(\partial_\nu A^\nu)]-\frac{1}{2\mu_0}[\partial^\nu(A_\nu\partial_\mu A^\mu)-\partial_\mu(A_\nu\partial^\nu A^\mu)]\) | \(F^2\) rewritten via \(A\) and a total derivative | Derived | Correct | — | `[OBSERVED]` p. 47. `[DERIVED]` SymPy check in 1+1D: printed expression minus \(-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) simplifies to 0 exactly, not merely up to a total derivative. |
| 100 | 48 | \(\partial_\mu F^{\mu\nu}=g_1j^\nu+2g_2A^\nu\psi^*\psi+g_3\partial^\nu(\psi^*\psi)=g_1j^\nu+2g_2A^\nu\rho+g_3\partial^\nu\rho\) | Coupled Maxwell/Proca equation | Derived (wrong sign) | Error | High | `[OBSERVED]` p. 48. `[DERIVED]` Variation of (97) gives \(-2g_2A^\nu\rho\), not \(+2g_2\); also missing \(1/\mu_0\) and \(\kappa\) in this schematic form (F-02; F-12). \(g_1\) and \(g_3\) signs are consistent with \(L_{\text{int}}\). |
| 101 | 48 | \(F^{\mu\nu}+F^{\nu\mu}=0\) | Antisymmetry of \(F\) | Definition | Correct | — | `[OBSERVED]` p. 48. |
| 102 | 48 | \(\partial_\mu\partial_\nu F^{\mu\nu}=\frac{1}{2}(\partial_\mu\partial_\nu F^{\mu\nu}+\partial_\mu\partial_\nu F^{\mu\nu})=\frac{1}{2}\partial_\mu\partial_\nu(F^{\mu\nu}+F^{\nu\mu})=0\) | Divergence of antisymmetric tensor vanishes | Derived | Typo | Low | `[OBSERVED]` p. 48. Final zero is correct by antisymmetry, but the middle expression duplicates \(F^{\mu\nu}\) where the second term must be \(F^{\nu\mu}\); corrected by W3-MATH / `21-SYM-08`. |
| 103 | 48 | \(g_1\partial_\mu j^\mu+2g_2\partial_\mu(A^\mu\rho)+g_3\Box\rho=0\) | Divergence of (100) | Derived (inherited) | Contradicted | Medium | `[OBSERVED]` p. 48. As the divergence of printed (100) it is algebraically consistent; the correct sign from (97) is \(-2g_2\partial_\mu(A^\mu\rho)\). |
| 104 | 48 | \(J_M^\mu=\kappa(g_1j^\mu+2g_2A^\mu\rho+g_3\partial^\mu\rho)\) | Maxwell current density | Definition (inherited) | Contradicted | Medium | `[OBSERVED]` p. 48. Inherits the \(g_2\) sign. The additional claim that (104) omits \(1/\mu_0\) is a W3 false positive: the paper's convention \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\) means a current correctly carries no \(1/\mu_0\); the missing overall \(\mu_0\kappa\) is in Eq. (100). |
| 105 | 49 | \(\delta\psi=(e^{i\alpha}-1)\psi=i\alpha\psi+O(\alpha^2),\quad\delta\psi^*=(e^{-i\alpha}-1)\psi^*=-i\alpha\psi^*+O(\alpha^2)\) | Small global phase variations | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 106 | 49 | \(\delta(\partial^\mu\psi)=\partial^\mu(\delta\psi)=i\alpha\partial^\mu\psi+O(\alpha^2),\quad\delta(\partial^\mu\psi^*)=\partial^\mu(\delta\psi^*)=-i\alpha\partial^\mu\psi^*+O(\alpha^2)\) | Variations of derivatives | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 107 | 49 | \(0=\delta L=\frac{\partial L}{\partial\psi}\delta\psi+\frac{\partial L}{\partial\psi^*}\delta\psi^*+\frac{\partial L}{\partial(\partial_\mu\psi)}\delta(\partial_\mu\psi)+\frac{\partial L}{\partial(\partial_\mu\psi^*)}\delta(\partial_\mu\psi^*)\) | Chain-rule variation | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 108 | 49 | \(\Pi^\mu=\frac{\partial L}{\partial(\partial_\mu\psi)},\quad\Pi^{*\mu}=\frac{\partial L}{\partial(\partial_\mu\psi^*)}\) | Canonical momenta | Definition | Correct | — | `[OBSERVED]` p. 49. |
| 109 | 49 | \(\Pi^\mu\partial_\mu(\delta\psi)=\partial_\mu(\Pi^\mu\delta\psi)-\partial_\mu(\Pi^\mu)\delta\psi\) | Product rule | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 110 | 49 | \(\delta L=\left(\frac{\partial L}{\partial\psi}-\partial_\mu\Pi^\mu\right)\delta\psi+\left(\frac{\partial L}{\partial\psi^*}-\partial_\mu\Pi^{*\mu}\right)\delta\psi^*+\partial_\mu(\Pi^\mu\delta\psi+\Pi^{*\mu}\delta\psi^*)\) | Variation rewritten as E-L terms plus boundary term | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 111 | 49 | \(\partial_\mu(\Pi^\mu\delta\psi+\Pi^{*\mu}\delta\psi^*)=0\Rightarrow j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)\) | Noether current definition from phase symmetry | Derived | Correct | — | `[OBSERVED]` p. 49. |
| 112 | 50 | \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+g_1A^\mu\rho\) | Noether current with total momenta | Derived (wrong sign) | Error | High | `[OBSERVED]` p. 50. `[DERIVED]` \(\Pi^\mu=\partial^\mu\psi^*+\frac{i}{2}g_1A^\mu\psi^*\), \(\Pi^{*\mu}=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi\) give \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho\). SymPy confirms coefficient \(-g_1\) (F-07). |
| 113 | 50 | \(\frac{g_1}{2}j_N^\mu=g_1\frac{i}{2}(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+\frac{1}{2}g_1^2A^\mu\rho=g_1j^\mu+\frac{1}{2}g_1^2A^\mu\rho\) | Rescaled Noether current | Derived (inherited) | Error | Medium | `[OBSERVED]` p. 50. Algebra from printed (112) is correct, but corrected current gives \(g_1j^\mu-\frac{1}{2}g_1^2A^\mu\rho\). |
| 114 | 50 | \(\partial_\mu\left(\frac{g_1}{2}j_N^\mu\right)=g_1\partial_\mu j^\mu+\frac{1}{2}g_1^2\partial_\mu(A^\mu\rho)=0\Rightarrow g_1\partial_\mu j^\mu=-\frac{1}{2}g_1^2\partial_\mu(A^\mu\rho)\) | Conservation of rescaled Noether current | Derived (inherited) | Error | Medium | `[OBSERVED]` p. 50. With the corrected (112)/(113), this becomes \(g_1\partial_\mu j^\mu=+\frac{1}{2}g_1^2\partial_\mu(A^\mu\rho)\). |
| 115 | 50 | \(\left(2g_2-\frac{1}{2}g_1^2\right)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\) | Combined continuity condition | Derived (inherited) | Contradicted | Low | `[OBSERVED]` p. 50. Follows from printed (103)+(114); with both sign corrections the coefficient of \(\partial_\nu(A^\nu\rho)\) is unchanged, but the \(g_3\Box\rho\) term changes sign. See EQ-04. Final \(g_2\) unaffected since \(g_3=0\). |
| 116 | 50 | \(\Box\rho=0\) | Condition when \(A^\nu=0\) in compact support and \(g_3\neq0\) | Conditional | Conditional | Low | `[OBSERVED]` p. 50. Valid conditional on \(g_3\neq0\) and \(A=0\); then \(g_3\Box\rho=0\). |
| 117 | 51 | \(g_3=0\) | Elimination of \(g_3\) by steady-state localization | Physical inference | Conditional | Low | `[OBSERVED]` p. 51. \(\Box\rho=0\) admits wave solutions; the conclusion uses a steady-state and zero-boundary assumption. As a physical choice, \(g_3=0\) is allowed. |
| 118 | 51 | \(\left(2g_2-\frac{1}{2}g_1^2\right)\partial_\nu(A^\nu\rho)=0\) | Condition after \(g_3=0\) | Derived | Conditional | Low | `[OBSERVED]` p. 51. Conditional on (115) and \(g_3=0\). |
| 119 | 51 | \(\partial_\nu(A^\nu\rho)=(\partial_\nu A^\nu)\rho+A^\nu\partial_\nu\rho=0\) | Product rule for the divergence | Derived | Correct | — | `[OBSERVED]` p. 51. |
| 120 | 51 | \(\frac{\partial_\nu A^\nu}{A^\nu}=-\frac{\partial_\nu\rho}{\rho}=\lambda\) | Rearranged into log-derivative "spaces" | Physical inference | Typo | Low | `[OBSERVED]` p. 51. Free \(\nu\) on both left terms, unindexed scalar \(\lambda\); division requires \(A^\nu\neq0\), \(\rho\neq0\). The argument needs only a component-wise relation or direct \(\partial_\nu(A^\nu\rho)=0\). See EQ-03. |
| 121 | 51 | \(g_2=\frac{1}{4}g_1^2,\quad g_3=0\) | Minimal-coupling condition | Derived/physical | Conditional | Low | `[OBSERVED]` p. 51. The coefficient follows if the \(A\cdot\partial\) condition is eliminated; the *reason* (gauge invariance) is a physical assumption (F-06). Final standard minimal coupling. |

### 2.3 Equations 122–135 (pp. 52–53)

| Eq. | Page | Equation as printed | Description | Derivation status | Status | Severity | Evidence / independent check |
|---:|---:|---|---|---|---|---|---|
| 122 | 52 | \(\frac{\partial L}{\partial\psi^*}=\partial_\mu\left(\frac{\partial L}{\partial(\partial_\mu\psi^*)}\right)\) | Euler–Lagrange equation for \(\psi^*\) | Derived | Correct | — | `[OBSERVED]` p. 52. |
| 123 | 52 | \(\frac{\partial L}{\partial\psi^*}=-\frac{m^2c^2}{\chi^2}\psi+g_1\frac{i}{2}A^\mu\partial_\mu\psi+\frac{1}{4}g_1^2A_\mu A^\mu\psi\) | Non-derivative variation | Derived | Correct | — | `[OBSERVED]` p. 52. With \(g_2=\frac14g_1^2\), \(g_3=0\); \(\kappa\) has been divided out. |
| 124 | 52 | \(\frac{\partial L}{\partial(\partial_\mu\psi^*)}=g^{\alpha\mu}\partial_\alpha\psi-\frac{i}{2}g_1A^\mu\psi=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi\) | Derivative-sector variation | Derived | Correct | — | `[OBSERVED]` p. 52. |
| 125 | 52 | \(\partial_\mu\left(\frac{\partial L}{\partial(\partial_\mu\psi^*)}\right)=\partial_\mu\partial^\mu\psi-\frac{i}{2}g_1A^\mu\partial_\mu\psi-\frac{i}{2}g_1\psi\partial_\mu A^\mu\) | Divergence of (124) | Derived | Correct | — | `[OBSERVED]` p. 52. |
| 126 | 52 | \(-\frac{m^2c^2}{\chi^2}\psi+g_1\frac{i}{2}A^\mu\partial_\mu\psi+\frac{1}{4}g_1^2A_\mu A^\mu\psi-\partial_\mu\partial^\mu\psi+\frac{i}{2}g_1A^\mu\partial_\mu\psi+\frac{i}{2}g_1\psi\partial_\mu A^\mu=0\) | Full coupled equation from (122) | Derived | Correct | — | `[OBSERVED]` p. 52. Two equal \(\frac{i}{2}g_1A^\mu\partial_\mu\psi\) terms combine to \(ig_1A^\mu\partial_\mu\psi\). |
| 127 | 52 | \(\partial_\mu\partial^\mu\psi+\frac{m^2c^2}{\chi^2}\psi-ig_1A^\mu\partial_\mu\psi-\frac{g_1^2}{4}A_\mu A^\mu\psi-\frac{ig_1}{2}\psi\partial_\mu A^\mu=0\) | Compact coupled KG equation | Derived | Correct | — | `[OBSERVED]` p. 52. `[DERIVED]` SymPy expansion of \(D_\mu D^\mu\psi\) with \(D^\mu=\partial^\mu-i\frac{g_1}{2}A^\mu\) equals this expression exactly. |
| 128 | 53 | \(\partial_\mu\partial^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi-\frac{2qi}{\hbar}A^\mu\partial_\mu\psi-\frac{q^2}{\hbar^2}A_\mu A^\mu\psi-\frac{iq}{\hbar}\psi\partial_\mu A^\mu=0\) | (127) with \(\chi=\hbar\), \(g_1=2q/\hbar\) | Derived | Correct | — | `[OBSERVED]` p. 53. Algebra correct. Substitution is early relative to the experimental determination (presentation issue, F-12). |
| 129 | 53 | \(\partial_\mu(A^\mu\psi)=\psi\partial_\mu A^\mu+A^\mu\partial_\mu\psi\) | Product rule | Derived | Correct | — | `[OBSERVED]` p. 53. |
| 130 | 53 | \(\partial_\mu\partial^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi-\frac{iq}{\hbar}A^\mu\partial_\mu\psi-\frac{q^2}{\hbar^2}A_\mu A^\mu\psi-\left(\frac{iq}{\hbar}A^\mu\partial_\mu\psi+\frac{iq}{\hbar}\psi\partial_\mu A^\mu\right)=0\) | Split of the cross term | Derived | Correct | — | `[OBSERVED]` p. 53. Equals (128): the coefficient \(2qi/\hbar\) is split into \(iq/\hbar\) outside and \(iq/\hbar\) inside the bracket. |
| 131 | 53 | \(\partial_\mu\partial^\mu\psi-\frac{iq}{\hbar}\partial_\mu(A^\mu\psi)-\frac{iq}{\hbar}A^\mu\partial_\mu\psi-\frac{q^2}{\hbar^2}A_\mu A^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\) | Product-rule rewrite | Derived | Correct | — | `[OBSERVED]` p. 53. |
| 132 | 53 | \(\partial_\mu\left(\partial^\mu\psi-\frac{iq}{\hbar}A^\mu\psi\right)-\frac{iq}{\hbar}A_\mu\left(\partial^\mu\psi-\frac{iq}{\hbar}A^\mu\psi\right)+\frac{m^2c^2}{\hbar^2}\psi=0\) | Grouping with \(D^\mu\) | Derived | Correct | — | `[OBSERVED]` p. 53. Expand: first bracket begins with \(\partial^2\psi\), second supplies \(-iq A\cdot\partial\psi/\hbar-q^2A^2\psi/\hbar^2\). |
| 133 | 53 | \(\partial_\mu D^\mu\psi-\frac{iq}{\hbar}A_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=\left(\partial_\mu-\frac{iq}{\hbar}A_\mu\right)D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\) | Covariant grouping | Derived | Correct | — | `[OBSERVED]` p. 53; \(D^\mu=\partial^\mu-\frac{iq}{\hbar}A^\mu\). |
| 134 | 53 | \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\) | Coupled Klein–Gordon equation | Derived (conditional) | Correct | — | `[OBSERVED]` p. 53. Algebraically standard minimal coupling; its \(D\) sign gives \(V=-q\phi\) in the nonrel limit, opposite to (155) (F-03). |
| 135 | 53 | \(D^\mu\equiv\partial^\mu-i\frac{g_1}{2}A^\mu\) | Undetermined-coupling definition of \(D\) | Definition | Correct | — | `[OBSERVED]` p. 53. Equals (134)'s definition when \(g_1/2=q/\hbar\). |

---

## 3. New findings (EQ series)

### EQ-01 — Low — Eq. (84): free-index mismatch in the gauge-unfixed Maxwell equation

**Evidence.**
- `[OBSERVED]` p. 41, Eq. (84): \(\Box A^\mu-\partial^\nu(\partial_\mu A^\mu)=0\).
- `[OBSERVED]` p. 41, immediately above: "A solution to this Lagrangian that still contains gauge freedoms is:" followed by (84), and below: "the Lorenz gauge \(\partial_\mu A^\mu=0\) ... reduces to (85) \(\Box A^\mu=0\)."

**Analysis.** `[DERIVED]` The first term carries free index \(\mu\); the second carries free index \(\nu\) because \(\mu\) is contracted in \(\partial_\mu A^\mu\). A tensor equation cannot equate a \(\mu\)-component to a \(\nu\)-component. The correct equation from \(\partial_\mu F^{\mu\nu}=0\) is \(\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)=0\) (or the same with all indices \(\mu\)). Eq. (85) is correctly indexed, so this is a local typo, not a propagation.

**Correction.** Replace (84) by \(\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)=0\).

---

### EQ-02 — Low — Eq. (90): mixed-index shorthand for \(F\)

**Evidence.**
- `[OBSERVED]` p. 44, Eq. (90): "\([F=\partial_\mu A^\nu-\partial_\nu A^\mu]:2\)" (with \([A^\mu]:1\), \([\psi]:1\), \([\partial_\mu]:1\)).
- `[OBSERVED]` p. 41, Eq. (83): \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\).

**Analysis.** `[DERIVED]` The right side \(\partial_\mu A^\nu-\partial_\nu A^\mu\) has one lower and one upper index (\(F^\nu{}_{\mu}\)-like), not the standard \(F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu\) nor \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\). For the order count this is harmless (both types are order 2), but the notation is internally inconsistent with (83) and with the tensor conventions used in (95)/(99)/(100).

**Correction.** Write \(F^{\mu\nu}=\partial^\mu A^\nu-\partial^\nu A^\mu\) (or \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\)), keeping index heights consistent with the variation.

---

### EQ-03 — Low — Eq. (120): unindexed \(\lambda\) and division by possibly zero fields

**Evidence.**
- `[OBSERVED]` p. 51, Eq. (119): \(\partial_\nu(A^\nu\rho)=(\partial_\nu A^\nu)\rho+A^\nu\partial_\nu\rho=0\).
- `[OBSERVED]` p. 51, Eq. (120): \(\frac{\partial_\nu A^\nu}{A^\nu}=-\frac{\partial_\nu\rho}{\rho}=\lambda\).

**Analysis.** `[DERIVED]` (119) is a scalar identity. Dividing by \(A^\nu\rho\) is not a scalar operation: it produces an object with free index \(\nu\) on both quotients, while \(\lambda\) is written as an unindexed scalar. The equation is therefore not covariant as displayed and also assumes \(A^\nu\neq0\) and \(\rho\neq0\). Moreover, the inference from \(\partial_\nu(A^\nu\rho)=0\) to "separate solution spaces" requires an additional proportionality assumption, not just algebra. The paper's gauge-elimination conclusion can be reached without (120): if \(\partial_\nu(A^\nu\rho)=0\) must hold for arbitrary gauge, then the coefficient \(2g_2-\frac12g_1^2\) in (118) must vanish (or the condition must be treated as a physical restriction on the fields, which is the point at issue).

**Correction.** Replace (120) with a component-wise statement valid where \(A^\nu\rho\neq0\), e.g. \(\partial_\nu\ln\rho=-\partial_\nu\ln A^\nu\), or drop it and use a direct argument about the coefficient in (118). If \(\lambda\) is intended to be a vector, write \(\lambda_\nu\).

---

### EQ-04 — Low (erratum to the first-wave cross-reference) — The \(g_3\) sign in the corrected compatibility relation flips

**Evidence.**
- `[OBSERVED]` p. 48, Eq. (100): \(+2g_2A^\nu\rho\).
- `[OBSERVED]` p. 50, Eq. (112): \(+g_1A^\mu\rho\); Eq. (114): \(g_1\partial_\mu j^\mu=-\frac12g_1^2\partial_\mu(A^\mu\rho)\); Eq. (115): \((2g_2-\frac12g_1^2)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\).

**Analysis.** `[DERIVED]` We independently rederived the variation of the stated \(L\) (95)+(97) and the total Noether momenta:
\[
\Pi^\mu=\partial^\mu\psi^*+\frac{i}{2}g_1A^\mu\psi^*,\qquad
\Pi^{*\mu}=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi,
\]
\[
j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)
=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho.
\]
The correct Maxwell equation is \(\partial_\mu F^{\mu\nu}=g_1j^\nu-2g_2A^\nu\rho+g_3\partial^\nu\rho\) (up to the overall \(\mu_0\kappa\) normalization), so the corrected continuity equation is
\[
g_1\partial_\mu j^\mu-2g_2\partial_\mu(A^\mu\rho)+g_3\Box\rho=0.
\]
The corrected Noether conservation gives \(g_1\partial_\mu j^\mu=+\frac12g_1^2\partial_\mu(A^\mu\rho)\). Substituting:
\[
\left(\frac12g_1^2-2g_2\right)\partial_\mu(A^\mu\rho)+g_3\Box\rho=0
\quad\Longrightarrow\quad
\left(2g_2-\frac12g_1^2\right)\partial_\mu(A^\mu\rho)-g_3\Box\rho=0.
\]
Thus the \(g_2\) coefficient is the same as printed, but the relative sign of \(g_3\Box\rho\) is opposite. The first-wave F-07 statement that the corrected consistency condition is "up to an overall sign, the same condition ... \(+g_3\Box\rho=0\)" is imprecise. Since the paper sets \(g_3=0\) at (117), the final \(g_2=\frac14g_1^2\) is unaffected.

**Correction.** When revising the derivation, write the corrected (103), (112), (114), and (115); keep the \(g_3\) sign as derived from \(L_{\text{int}}\) (\(+g_3\) in the Maxwell equation, hence \(-g_3\Box\rho\) after the corrected substitution). This does not change the final parameter values.

---

### EQ-05 — Low — Eq. (80) is a formal distributional action; the coincidence-point divergence is not regulated

**Evidence.**
- `[OBSERVED]` p. 40, Eq. (80): \(S_f=-\frac{\mu_0}{8\pi}\iint d^4x\,J_\mu(x)\delta((x-x')^2)J^\mu(x')\,d^4x'\).
- `[OBSERVED]` p. 40: "A non-causal kernel yields what may be the most beautiful and symmetrical expression in all of physics"; p. 40 Eq. (81) includes the diagonal \(i=j\) term.

**Analysis.** `[DERIVED]` The prefactor is correct for the symmetric (half-retarded + half-advanced) massless Green function: \(G_{\rm sym}(x)=\frac{1}{4\pi}\delta(x^2)\), and the on-shell quadratic action is \(-\frac{\mu_0}{2}\int J_\mu G_{\rm sym}J^\mu=-\frac{\mu_0}{8\pi}\int J_\mu\delta(x^2)J^\mu\). This confirms the numerical coefficient that the first wave left unverified. However, \(\delta((x-x')^2)\) has support on the light cone and is singular at \(x=x'\); the product \(J_\mu(x)\delta(x-x')^2J^\mu(x')\) is not a well-defined distribution for a point current without a self-energy subtraction/regularization. The double sum (81) explicitly contains \(i=j\). The paper later abandons (80) for the local \(A_\mu\)-based route, so this is a formal motivation rather than a load-bearing equation.

**Correction.** Label (80)–(81) as formal classical actions with a stated self-energy/regularization prescription (or as heuristic motivation only); do not present the double integral as finite for point currents.

---

## 4. Already covered by the first wave (cross-reference, not re-scored as new)

The following are pre-existing first-wave findings; I independently verified the ones marked "verified":

- **F-01 (Critical):** Free KG Lagrangian (86)/(88) is reverse-engineered from an assumed KG equation; (95)/(96) merely restate it. Verified: varying (88) returns (86), but the logical direction is assumed, not derived from the stated "most general" principle. Affects rows 86, 88, 95, 96, 122–135.
- **F-02 (High):** Wrong sign of the \(A^2\) term in (100)/(168)/(190). Verified directly from (97); correct term is \(-2g_2A^\nu\rho\). Affects rows 100, 103, 104, 115 and downstream.
- **F-03 (High):** Nonrelativistic expansion sign in (147); (134)'s \(D\) sign gives \(V=-q\phi\), opposite to (155). Verified by expanding \(D_0^2 e^{-i\omega_0t}\Psi\): coefficient is \(-(\omega_0+g_1\phi/2)^2\), not \(-(\omega_0-g_1\phi/2)^2\). Affects row 134 (outside our equation range is (147)/(155)).
- **F-05 / F-11 (High/Medium):** "Maximal coupling"/uniqueness claim relies on a heuristic dimension-4 cutoff and unspecified dim-6/parity assumptions; omitted gauge-invariant operators. Affects rows 90, 97, 121.
- **F-06 (High):** Global \(\theta_0\) phase symmetry is conflated with local electromagnetic gauge invariance; \(g_2=\frac14g_1^2\) is exactly minimal coupling. The paper's "no minimal coupling ansatz" claim is therefore misleading. Affects rows 97, 115, 121, 134.
- **F-07 (Medium):** Sign errors in (112)–(115). Verified (112) coefficient is \(-g_1\); refines the \(g_3\)-sign nuance as EQ-04.
- **F-12 (Low):** (100) omits \(1/\mu_0\) and \(\kappa\); (128) substitutes \(\chi=\hbar\), \(g_1=2q/\hbar\) before the experimental determination. Verified; the latter is acknowledged by the author as "the temptation ... proves irresistible."
- **01-F-08 (Medium):** Eq. (35) positive action vs Eq. (70) negative action; phase/Fourier sign convention. Affects rows 70 and 74.
- **01 (unverified in prior pass):** Prefactor of the Wheeler–Feynman action (80) and its discretization (81) were left unverified in the first-wave kinematics audit. This pass independently verifies the prefactor and notes the formal divergence (EQ-05).

---

## 5. Independent checks performed

Standalone Python/SymPy 1.14 in `/tmp/korbvenv` (no repository tools or gates):

1. **Eq. (72)–(74):** series expansion of \(L=-mc^2\sqrt{1-v^2/c^2}\): result \(mv^2/2-mc^2+O(v^4)\); confirms \(\alpha=mc\) and the sign convention.
2. **Eq. (99):** full 1+1D component expansion with \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\) and \((+,-)\) metric; printed expression minus \(-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) simplifies identically to 0 (not just up to boundary terms).
3. **Eq. (127):** symbolic expansion of \(D_\mu D^\mu\psi\) with \(D^\mu=\partial^\mu-i\frac{g_1}{2}A^\mu\) in 1+1D; difference from printed (127) is 0.
4. **Eq. (100) sign:** variation of the stated \(L_{\text{int}}\) w.r.t. \(A_\nu\). The integrated-by-parts coefficient contains \(+2g_2A^\nu\rho\) on the variation side, hence \(-2g_2A^\nu\rho\) on the equation side; confirms the sign error. The \(g_3\) term gives \(-g_3\partial^\nu\rho\) on the variation side, hence \(+g_3\partial^\nu\rho\) on the equation side, confirming that the printed \(g_3\) sign in (100) is correct.
5. **Eq. (112) sign:** SymPy evaluation of \(i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)\) with the full momenta from (97) gives \(-g_1A^\mu\rho\) for the \(A\rho\) term; confirms the sign error.
6. **Eq. (115) correction:** symbolic substitution of the corrected Maxwell continuity and corrected Noether conservation gives \((2g_2-\frac12g_1^2)\partial_\nu(A^\nu\rho)-g_3\Box\rho=0\); hence EQ-04.
7. **Eq. (80) prefactor:** analytic derivation via the symmetric Green function \(G_{\rm sym}=\frac{1}{4\pi}\delta(x^2)\) and on-shell quadratic action gives \(-\mu_0/(8\pi)\); matches the printed prefactor.
8. **Eq. (134) sign of potential:** expansion of \(D_0^2 e^{-i\omega_0t}\Psi\) gives \(-(\omega_0+g_1\phi/2)^2\Psi/c^2\), confirming the first-wave F-03 sign discrepancy with (155), which is outside this equation range.

---

## 6. Coverage, confidence, gaps

- **Coverage:** All 68 numbered equations (68–135) are transcribed and individually assessed; the table has one row per number. The surrounding text pp. 37–53 was read for context, including the monomial enumeration, the compatibility argument, and the KG derivation.
- **Confidence:** **High** on the algebraic status of (68)–(135), the sign errors in (100)/(112)–(114), the correctness of (99)/(127)–(135), the Eq. (84) index typo, and the Eq. (120) index/division issue. Confidence is **medium** on the physical inference steps (117), (121) because their validity depends on the paper's unstated steady-state and gauge-invariance premises.
- **Gaps:** The formal Wheeler–Feynman action (80) is analyzed at the level of its classical distributional structure; a full UV regularization/self-energy calculation is not performed. The claimed dimension-6 enumeration in §10.3.4 is outside the assigned equation list and was not re-enumerated here. Nonstandard conventions for \(A^\mu\) index placement (e.g., whether \(A_0=\phi/c\) with upper/lower signs) can shift individual signs; the audit uses the paper's own (88) metric and its explicit definitions in (47)/(135). The charge-sign conflict with (155) is cross-referenced but the Schrödinger reduction itself (136–156) is outside this equation range.

---

## 7. Final tally, coverage, and confidence

**Status counts (68 rows):** Correct 48; Conditional 5 (90, 116, 117, 118, 121); Error 4 (100, 112, 113, 114); Contradicted 4 (70, 103, 104, 115); Typo 3 (84, 102, 120); Undefined 2 (75, 76); Duplicate 2 (95, 96).

**New findings:** EQ-01 Eq. (84) free-index typo (Low); EQ-02 Eq. (90) mixed-index \(F\) shorthand (Low); EQ-03 Eq. (120) unindexed \(\lambda\) / invalid division (Low); EQ-04 \(g_3\) sign in the corrected (115) (Low, erratum to first-wave wording); EQ-05 formal coincidence-point divergence in (80) (Low).

**Coverage:** All numbered equations 68–135 (pp. 37–53) have one row each; surrounding text on monomial selection, compatibility, and the KG derivation was read. The prior-wave findings F-01, F-02, F-03, F-05, F-06, F-07, F-12, and 01-F-08 were cross-checked and independently rederived where algebraic.

**Confidence:** High for the algebraic statuses, the sign errors in (100)/(112)–(114), and the correctness of (99)/(127)–(135); medium for the physical-inference rows (117, 121) because they depend on the paper's unstated steady-state/gauge assumptions. Remaining gaps: no full UV regularization of (80), no independent re-enumeration of the dimension-6 operators in §10.3.4 (outside the assigned equation range), and the charge-sign conflict with the nonrelativistic reduction (136–156) is cross-referenced rather than re-derived here.
