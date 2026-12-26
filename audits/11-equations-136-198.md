# Equations 136–198 Audit — Sections 10.5–11.4.4 (pp. 54–72)

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo 18109461 (DOI 10.5281/zenodo.18109461), 104 pp., 31 Dec 2025.
**Scope:** Every numbered display equation from **(136)** through **(198)**, spanning §10.5 (pp. 54–56), §10.6 (p. 56), §11.1 (pp. 59–60), §11.2 (pp. 61–66), §11.3 (p. 67, no numbered equations), §11.4.1 (p. 69), and §11.4.4 (p. 71).
**Sources used:** `sources/zenodo-18109461-draft.pdf` (104 pp.; rendered pages 54–71 at 130 dpi and read directly), `sources/zenodo-18109461-layout.txt` (cross-checked), earlier audits (`02-lagrangian-qm.md`, `03-experimental-claims.md`, `08-adversarial-narrative.md`) for known/duplicate findings.

**Labels:** `[OBSERVED]` exact printed text/page; `[DERIVED]` independent algebra or calculation; `[INFERENCE]` judgment. All line references are to PDF/printed page numbers (which coincide).

---

## Bottom line

All **63** numbered equations (136–198) were extracted and checked. **40 pass**, **8 are directly defective**, **12 inherit the sign error in (147)** (or the source sign convention affected by it), and **3 are non-defective but carry interpretive/heuristic caveats**. No Critical finding was found in this equation range. Two **new** low-severity issues are identified: the spatial sign in (139) and the frequency-versus-wavelength peak mismatch in (162). Every high-severity defect in this range is already represented in the first-wave audit (notably F-02, F-03, F-08); those were independently re-derived here, not merely copied.

The high-severity core issues are: (i) the exact sign error in (147), which propagates through (148), (150)–(156), (159), and (195)–(197); (ii) the sign of the \(A^2|\psi|^2\) term in the covariant Maxwell equations (168), (169), and (190); and (iii) the use of \(R_H\) for a formula that evaluates to \(R_\infty\) in (198). The spatial Maxwell/London equations (179), (191), (192), (193) are mutually consistent and were independently confirmed to have the correct screening sign.

---

## Audit checklist (aspects covered)

| Check | Scope | Result |
|---|---|---|
| Relativistic energy expansion | (136)–(137) | Pass; standard \(v^2/c^2\) expansion, factors correct. |
| Demodulation ansatz / phase convention | (138), (145)–(147), (196) | Pass except sign in (147). Sign \(e^{-i\omega_0t}\) and Fourier \(\partial_t\to-i\omega\) are mutually consistent. |
| Electrostatic \(D^\mu\), product, KG | (139)–(141) | (139) spatial sign is inconsistent with (140); (140)–(141) correct. |
| KG \(\to\) Schrödinger reduction, factors | (142)–(156) | Factors \(1/c^2\), \(1/(2\omega_0)\), \(1/2\) and \(\chi\) all check out. No dropped \(c\) factors in (148)–(151). Sign defect in (147) propagates. |
| \(g_1/\chi/\kappa\) factors, charge and potential signs | (154)–(156), (175), (188)–(190) | (154)–(156) internal algebra correct; (147) source flips the potential relative to the stated \(D_\mu=\partial_\mu-iqA_\mu/\hbar\). (175)/(188)/(189) algebra correct. |
| Operator definitions and source coupling | (157)–(159) | Definition algebra correct; (159) inherits the (147) potential sign. |
| Wien/Planck/equipartition | (160)–(167) | (160), (161), (164)–(167) correct; (162) mixes \(\nu\)-peak and \(\lambda\)-peak; (163) heuristic (known). |
| Maxwell/Proca sign and factors | (168)–(169), (178), (190) | Covariant \(A^2\) sign wrong (known F-02); (169) inherits; (178) correct. |
| London/Meissner chain | (179)–(189), (191)–(193) | Algebra and screening sign correct; (185) coordinate typo (known); pair-normalization ambiguity known. |
| Rydberg / hydrogen | (194)–(198) | (194) correct; (195)–(197) inherit sign; (198) factor correct for \(R_\infty\), not \(R_H\) (reduced mass omitted; known). |
| Repeated/undefined symbols | All | \(\phi\) vs \(\varphi\) is only typographic; \(q\) sign convention is the core ambiguity; \(A\) as vector vs contravariant component is nonstandard but internally used. |

**Cross-reference audit.** The following internal references were checked: (147) and (148) to (144); (151) to (150); (155) to (134)/(135); (156) to (154); (157)–(159) to (156) and (62); (168) to (121)/(100); (173) to (169); (181) to (42); (184) to (183); (188) to (184)/(187); (189) to (175)/(188); (190) to (168); (191) to (179)/(189); (192) to (42); (195)–(197) to (156); (198) to (197). All point to the intended relations; no wrong equation-number reference was found in this range. However, the cross-reference text in (168) "Plugging (121) into (100)" suppresses the \(1/\mu_0\) and \(\kappa\) normalization, which is a sign of the convention/scaling inconsistency covered by F-02, not a wrong pointer.

---

## Complete equation table (every number 136–198)

**Status key:** **OK** = verified correct as printed (given stated assumptions/conventions); **DEFECT** = direct error; **INHERITS** = follows algebraically from the printed (defective) prior equation and therefore carries the sign defect; **NOTE** = not algebraically defective, but heuristic/qualified.

| # | Page | Equation as printed | Description | Status | Severity | Evidence / note |
|---|---|---|---|---|---|---|
| 136 | 54 | \(E=\chi\omega=\gamma\chi\omega_0=\dfrac{\chi\omega_0}{\sqrt{1-v^2/c^2}}\approx\chi\omega_0+\dfrac12\chi\omega_0\dfrac{v^2}{c^2}=E_0+\dfrac{E}{2c^2}v^2\) | Relativistic boost and \(v\ll c\) expansion | OK | — | [DERIVED] \(\gamma\approx1+\frac12v^2/c^2\); last term uses \(E\approx mc^2\) only to leading order. |
| 137 | 54 | \(E\approx\chi\omega_0+\dfrac12 mv^2\) | Rest frequency energy plus kinetic energy | OK | — | [DERIVED] follows from (136) with \(mc^2=\chi\omega_0\). |
| 138 | 54 | \(\psi(\mathbf{x},t)=\Psi(\mathbf{x},t)e^{-i\omega_0t}\) | Demodulated kinetic modulation ansatz | OK | — | [OBSERVED] exact ansatz; time-dependent \(\Psi\) means no loss of generality. |
| 139 | 54 | \(D^\mu=\left(\partial^t-i\dfrac{g_1\phi}{2c},\,\nabla\right)\) | Electrostatic covariant derivative components | **DEFECT** | Low (new, EQ-01) | [OBSERVED] printed spatial component \(+\nabla\). With the stated \(\partial_\mu=(\frac1c\partial_t,\nabla)\), \(\partial^\mu\) spatial is \(-\nabla\); (140) requires \(-\nabla\). Sign typo. |
| 140 | 54 | \(D_\mu D^\mu=\dfrac{1}{c^2}\left(\partial_t-i\dfrac{g_1\phi}{2}\right)^2-\nabla^2\) | Self-product of electrostatic \(D\) | OK | — | [DERIVED] correct contraction with \(D_\mu\) spatial \(+\nabla\), \(D^\mu\) spatial \(-\nabla\). |
| 141 | 54 | \(\dfrac{1}{c^2}\left(\dfrac{\partial}{\partial t}-i\dfrac{g_1\phi}{2}\right)^2\psi-\nabla^2\psi+\dfrac{m^2c^2}{\chi^2}\psi=0\) | Electrostatic Klein–Gordon equation | OK | — | [DERIVED] from (134)–(135), (140); factors correct. |
| 142 | 55 | \(\dfrac{1}{c^2}\left(\dfrac{\partial}{\partial t}-i\dfrac{g_1\phi}{2}\right)^2\Psi e^{-i\omega_0t}-\nabla^2(\Psi e^{-i\omega_0t})+\dfrac{m^2c^2}{\chi^2}\Psi e^{-i\omega_0t}=0\) | Substitute (138) | OK | — | [DERIVED] direct substitution; static \(\phi\). |
| 143 | 55 | \(e^{i\omega_0t}\dfrac{1}{c^2}\left(\dfrac{\partial}{\partial t}-i\dfrac{g_1\phi}{2}\right)^2\Psi e^{-i\omega_0t}-\nabla^2\Psi+\dfrac{m^2c^2}{\chi^2}\Psi=0\) | Multiply by \(e^{i\omega_0t}\) | OK | — | [DERIVED] phases cancel in \(\nabla^2\) and mass terms. |
| 144 | 55 | \(e^{i\omega_0t}\dfrac{1}{c^2}\left(\dfrac{\partial^2}{\partial t^2}-ig_1\phi\dfrac{\partial}{\partial t}-\dfrac{g_1^2\phi^2}{4}\right)\Psi e^{-i\omega_0t}-\nabla^2\Psi+\dfrac{m^2c^2}{\chi^2}\Psi=0\) | Expand squared operator | OK | — | [DERIVED] \((a-b)^2=a^2-2ab+b^2\) with \(a=\partial_t,\;b=ig_1\phi/2\). |
| 145 | 55 | \(\dfrac{\partial}{\partial t}(\Psi e^{-i\omega_0t})=\left(\dfrac{\partial\Psi}{\partial t}-i\omega_0\Psi\right)e^{-i\omega_0t}\) | First time derivative | OK | — | [DERIVED] product rule; correct. |
| 146 | 55 | \(\dfrac{\partial^2}{\partial t^2}(\Psi e^{-i\omega_0t})=\left(\dfrac{\partial^2\Psi}{\partial t^2}-2i\omega_0\dfrac{\partial\Psi}{\partial t}-\omega_0^2\Psi\right)e^{-i\omega_0t}\) | Second time derivative | OK | — | [DERIVED] correct. |
| 147 | 55 | \(\left(\dfrac{\partial^2}{\partial t^2}-ig_1\phi\dfrac{\partial}{\partial t}-\dfrac{g_1^2\phi^2}{4}\right)\Psi e^{-i\omega_0t}=\left[\dfrac{\partial^2\Psi}{\partial t^2}-i(2\omega_0+g_1\phi)\dfrac{\partial\Psi}{\partial t}-\left(\omega_0-\dfrac{g_1\phi}{2}\right)^2\Psi\right]e^{-i\omega_0t}\) | Grouped operator result | **DEFECT** | High (known F-03; EQ-04) | [DERIVED] exact coefficient is \(-(\omega_0+g_1\phi/2)^2\), not \(-(\omega_0-g_1\phi/2)^2\). SymPy difference: \(-2g_1\omega_0\phi\). |
| 148 | 55 | \(\dfrac{1}{c^2}\left(\dfrac{\partial^2\Psi}{\partial t^2}-i(2\omega_0+g_1\phi)\dfrac{\partial\Psi}{\partial t}-\left(\omega_0-\dfrac{g_1\phi}{2}\right)^2\Psi\right)-\nabla^2\Psi+\dfrac{m^2c^2}{\chi^2}\Psi=0\) | Substitute (147) into (144) | INHERITS | High | [DERIVED] algebra follows from printed (147); correct \(1/c^2\) present. Corrected (147) gives \(+\) sign under the same expansion. |
| 149 | 55 | \(E^2=(mc^2)^2=\chi^2\omega_0^2\ \Rightarrow\ \dfrac{m^2c^2}{\chi^2}=\dfrac{\omega_0^2}{c^2}\) | Mass–frequency relation | OK | — | [DERIVED] algebra and dimensions correct. |
| 150 | 55 | \(\dfrac{1}{c^2}\left(\dfrac{\partial^2\Psi}{\partial t^2}-i(2\omega_0+g_1\phi)\dfrac{\partial\Psi}{\partial t}+\omega_0g_1\phi\Psi-\dfrac{g_1^2\phi^2}{4}\Psi\right)-\nabla^2\Psi=0\) | Cancel \(\omega_0^2\) term | INHERITS | High | [DERIVED] consistent with printed (147); the \(+\omega_0g_1\phi\) sign is the downstream consequence of the (147) sign error. |
| 151 | 55 | \(\dfrac{1}{2\omega_0}\left(\dfrac{\partial^2\Psi}{\partial t^2}-i(2\omega_0+g_1\phi)\dfrac{\partial\Psi}{\partial t}+\omega_0g_1\phi\Psi-\dfrac{g_1^2\phi^2}{4}\Psi\right)-\dfrac{\chi}{2m}\nabla^2\Psi=0\) | Multiply (150) by \(\chi/(2m)\) | INHERITS | High | [DERIVED] prefactor verified: \(\frac{\chi}{2mc^2}=\frac{1}{2\omega_0}\) using \(mc^2=\chi\omega_0\). Algebra correct. |
| 152 | 56 | \(\dfrac{1}{2\omega_0}\left(-i(2\omega_0)\dfrac{\partial\Psi}{\partial t}+\omega_0g_1\phi\Psi\right)-\dfrac{\chi}{2m}\nabla^2\Psi+\mathcal{O}(\omega_0^{-1})=0\) | Nonrelativistic truncation | INHERITS | High | [DERIVED] retained terms correct; \(\mathcal O\) notation is relative order, not an additive term of the same units. Potential sign inherits (147). |
| 153 | 56 | \(-i\dfrac{\partial\Psi}{\partial t}+\dfrac12g_1\phi\Psi-\dfrac{\chi}{2m}\nabla^2\Psi=0\) | Reduced equation | INHERITS | High | [DERIVED] divide (152) through; correct algebra from printed chain. |
| 154 | 56 | \(-i\chi\dfrac{\partial\Psi}{\partial t}+\dfrac{\chi}{2}g_1\phi\Psi-\dfrac{\chi^2}{2m}\nabla^2\Psi=0\) | Multiply by \(\chi\) | INHERITS | High | [DERIVED] multiplication correct; sign of \(\phi\) term inherits (147). |
| 155 | 56 | \(-\dfrac{\hbar^2}{2m}\nabla^2\Psi+V\Psi=i\hbar\dfrac{\partial\Psi}{\partial t}\) | Time-dependent Schrödinger equation | INHERITS | High | [DERIVED] algebra with \(\chi=\hbar\), \(g_1=2q/\chi\), \(V=q\phi\) is correct given (147), but is sign-inconsistent with the stated \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) (F-03). |
| 156 | 56 | \(-\dfrac{\chi^2}{2m}\nabla^2\Psi+\dfrac12g_1\chi\phi\Psi=i\chi\dfrac{\partial\Psi}{\partial t}\) | TDSE with undetermined constants | INHERITS | High | [DERIVED] rearrangement of (154); correct factors; potential sign inherits. |
| 157 | 56 | \(L_S\equiv i\dfrac{\partial}{\partial t}+\dfrac{\chi}{2m}\nabla^2\) | Soliton wave operator definition | OK | — | [DERIVED] equals the source-free part of (156); correct. |
| 158 | 56 | \(L_S\Psi=0\) | Source-free wave equation | OK | — | [DERIVED] definition follows from (156) with no source; correct. |
| 159 | 56 | \(L_S\Psi=\dfrac12g_1\phi\Psi\) | Source-coupled equation | INHERITS | High | [DERIVED] algebra from (156); sign of \(\phi\) term inherits (147). |
| 160 | 59 | \(E=I\omega\) | Adiabatic invariant energy–frequency relation | OK | — | [DERIVED] for a harmonic mode, \(I=\frac1{2\pi}\oint p\,dq=E/\omega\); correct. |
| 161 | 59 | \(B(\nu,T)=\nu^3F(\nu/T)\) | Wien frequency scaling | OK | — | [DERIVED] Wien's law for spectral density per ordinary frequency; correct. |
| 162 | 59 | \(\lambda_{\mathrm{peak}}=b/T\) | Wien displacement law | **NOTE** | Low (partial; prose framing) | [DERIVED] Eq. (162) itself is the standard Wien displacement law for a wavelength-density peak; the defect is the preceding sentence differentiating \(B(\nu,T)\) w.r.t. \(\nu\) as if it established this wavelength formula. \(\lambda_{\rm peak}(\nu\text{-peak})=hc/(xk_BT)\approx5.099\times10^{-3}/T\) m versus \(b/T=2.898\times10^{-3}/T\) m. Normalized Minor; W3-MATH validation partial. |
| 163 | 59 | \(E=b'\nu\) | Peak-energy/equipartition quantization ansatz | NOTE | Low (known) | [OBSERVED] dimensionally valid (\(\nu\) frequency, \(b'\) action-like), but the text gives no derivation from equipartition; audit 03 already flags. |
| 164 | 59 | \(\nu_n=n\cdot f_0=n\cdot\dfrac{c}{2L}\) | 1D cavity mode frequencies | OK | — | [DERIVED] nodes at both walls; correct. |
| 165 | 60 | \(E_n=nhf_0=nE_0\) | Planck energy quanta | OK | — | [DERIVED] definition; consistent with (164). |
| 166 | 60 | \(B(\nu,T)=\dfrac{8\pi h\nu^3}{c^3}\cdot\dfrac{1}{e^{h\nu/k_BT}-1}\) | Planck distribution | OK | — | [DERIVED] standard spectral energy density per unit frequency; correct coefficient for \(u_\nu\) (not spectral radiance \(B_\nu=2h\nu^3/c^2\)). Derivation absent (known). |
| 167 | 60 | \(\chi=\dfrac{h}{2\pi}=\hbar\) | Identification of \(\chi\) | OK | — | [OBSERVED] correct. |
| 168 | 61 | \(\dfrac{1}{\mu_0}\partial_\mu F^{\mu\nu}=\kappa g_1j^\nu+\dfrac{\kappa}{2}g_1^2A^\nu\rho=\kappa g_1j^\nu+\dfrac{\kappa}{2}g_1^2A^\nu\lvert\psi\rvert^2\) | Coupled Maxwell/Proca equation | **DEFECT** | High (known F-02; EQ-05) | [DERIVED] variation of \(L=-F^2/(4\mu_0)+g_2A^2\rho\) gives the opposite sign for the \(A^2\) term: RHS \(=- (\kappa/2)g_1^2A^\nu\rho\) (for \(g_2=g_1^2/4\)). |
| 169 | 61 | \(\partial_iF^{i0}=\dfrac1c\nabla\cdot\mathbf E\ \Rightarrow\ \nabla\cdot\mathbf E=\kappa\mu_0g_1c\,j^0+\kappa\mu_0\dfrac{g_1^2}{2}\phi\lvert\psi\rvert^2\) | Gauss law with coupling | **DEFECT** | High (known F-02) | [DERIVED] inherits the plus sign of (168); static scalar-sector check requires \(-\kappa\mu_0g_1^2\phi\lvert\psi\rvert^2/2\) for screening. |
| 170 | 61 | \(\nabla\cdot\mathbf E=\dfrac{\rho_t}{\varepsilon_0}\) | Coulomb law for total charge | OK | — | [OBSERVED] standard. |
| 171 | 61 | \(\nabla\cdot\mathbf E=\dfrac{J_t^0}{\varepsilon_0c}\) | Macroscopic current form | OK | — | [DERIVED] \(J_t^0=c\rho_t\); correct. |
| 172 | 62 | \(j_t^\mu=\sum_i j_i^\mu=N\mathbb E[j^\mu]\) | Total current for many solitons | OK | — | [DERIVED] definition; the text's average symbol matches. |
| 173 | 62 | \(\mathbb E[\nabla\cdot\mathbf E]=\kappa\mu_0g_1cj_t^0+N\kappa\mu_0\dfrac{g_1^2}{2}\phi\mathbb E[\psi^*\psi]=\kappa\mu_0g_1cj_t^0\) | Ensemble-averaged Gauss law | **DEFECT** | High (A-30; corrected W3) | [DERIVED] the second equality drops \(N\kappa\mu_0(g_1^2/2)\phi\,\mathbb E[\psi^*\psi]\), a positive-definite term for \(\phi\ne0\). Random phases/decoherence do not null \(\lvert\psi\rvert^2\); Eqs. (174)–(175) are conditional on this step and (189) inherits it. |
| 174 | 62 | \(\dfrac{J_t^0}{\varepsilon_0c}=\kappa g_1\mu_0c\,j_t^0\) | Equate macroscopic fields | OK | — | [DERIVED] from (170)/(171) and (173); correct. |
| 175 | 62 | \(\kappa g_1=\dfrac{q\chi}{mc^2\varepsilon_0\mu_0}=\dfrac{q\chi}{m}\) | First coupling constraint | OK | — | [DERIVED] \(\varepsilon_0\mu_0=1/c^2\), so the two expressions agree; correct. |
| 176 | 63 | \(\mathbf E=\dfrac1\sigma\mathbf J\) | Ohm's law | OK | — | [OBSERVED] standard. |
| 177 | 63 | \(\mathbf E_{\mathrm{bulk}}\approx0\) | Bulk electric field in superconductor | OK | — | [OBSERVED] standard Meissner context. |
| 178 | 64 | \(\dfrac1{\mu_0}\partial_\mu F^{\mu i}=\dfrac1{\mu_0}(\nabla\times\mathbf B)_i-\varepsilon_0\dfrac{\partial E_i}{\partial t}\) | Ampère–Maxwell component | OK | — | [DERIVED] standard with the paper's \((+,-,-,-)\) conventions; correct. |
| 179 | 64 | \(\nabla\times\mathbf B=\mu_0\left(\kappa g_1\mathbf j-\dfrac{\kappa}{2}g_1^2\mathbf A\rho\right)\) | Curl form of (168) | OK | — | [DERIVED] follows from (168) with spatial \(A^i=-A\) (their stated convention); matches the physically correct London minus sign. |
| 180 | 64 | \(-\nabla^2\mathbf B=\mu_0\left(\kappa g_1\nabla\times\mathbf j-\dfrac{\kappa}{2}g_1^2\nabla\times(\mathbf A\rho_t)\right)\) | Curl of (179) | OK | — | [DERIVED] \(\nabla\times\nabla\times\mathbf B=\nabla(\nabla\cdot\mathbf B)-\nabla^2\mathbf B\); correct. |
| 181 | 65 | \(\mathbf j=\rho\nabla\theta\ \Rightarrow\ \nabla\times\mathbf j=\nabla\times(\rho_t\nabla\theta)=\rho_t\nabla\times(\nabla\theta)=0\) | Phase current curl | OK | — | [DERIVED] requires constant \(\rho_t\), which the text asserts; if \(\rho_t\) varied there would be a \(\nabla\rho_t\times\nabla\theta\) term. |
| 182 | 65 | \(\nabla^2\mathbf B=\dfrac12\mu_0\kappa g_1^2\nabla\times(\mathbf A\rho_t)\) | Decay equation | OK | — | [DERIVED] sign from (180) with \(\nabla\times\mathbf j=0\); correct. |
| 183 | 65 | \(\nabla^2\mathbf B=\dfrac12\mu_0\kappa g_1^2\rho_t\mathbf B\) | Screened Poisson equation | OK | — | [DERIVED] constant \(\rho_t\), \(\mathbf B=\nabla\times\mathbf A\); correct. |
| 184 | 65 | \(\dfrac{1}{\lambda_L^2}=\dfrac12\mu_0\kappa g_1^2\rho_t\) | Screening length | OK | — | [DERIVED] standard coefficient; correct. |
| 185 | 65 | \(B_z=B_0e^{-x/\lambda_L}\) | Boundary solution | **DEFECT** | Low (known) | [OBSERVED] text says boundary at \(z=0\) but solution uses \(x\); should be \(e^{-z/\lambda_L}\) (or boundary \(x=0\)). |
| 186 | 65 | \(\dfrac{1}{\lambda_L^2\rho_t}=\dfrac12\mu_0\kappa g_1^2=\text{constant}\) | Constant relation | OK | — | [DERIVED] divide (184) by constant \(\rho_t\); correct. |
| 187 | 65 | \(\lambda_L^2=\dfrac{m}{\mu_0n_sq^2}\) | London penetration depth | OK | — | [DERIVED] standard; see EQ-07 for carrier normalization ambiguity. |
| 188 | 65 | \(\dfrac{\mu_0n_sq^2}{m}=\dfrac12\mu_0\kappa g_1^2\rho_t\ \Rightarrow\ \kappa g_1^2=\dfrac{2q^2}{m}\dfrac{n_s}{\rho_t}\ \Rightarrow\ \kappa g_1^2=\dfrac{2q^2}{m}\) | Solve for coupling | NOTE | Low (known A-07) | [DERIVED] algebra correct with \(\rho_t=n_s\), explicitly stated in text. Pair/electron normalization ambiguity if Cooper pairs used (EQ-07). |
| 189 | 65 | \(g_1=\dfrac{2q}{\chi},\qquad \kappa=\dfrac{\chi^2}{2m}\) | Coupling constants | OK | — | [DERIVED] from (175) and (188); exact algebra. |
| 190 | 66 | \(\dfrac1{\mu_0}\partial_\mu F^{\mu\nu}=J^\nu+\dfrac{q^2}{m}\rho A^\nu\) | Covariant superconducting Maxwell equation | **DEFECT** | High (known F-02) | [DERIVED] \(J^\nu=\kappa g_1j^\nu\) and \((\kappa/2)g_1^2=q^2/m\); but the \(A^\nu\) sign inherits (168): should be \(-q^2\rho A^\nu/m\). |
| 191 | 66 | \(\nabla\times\mathbf B=\mu_0\left(\dfrac{q\chi}{m}\mathbf j-\dfrac{q^2}{m}\mathbf A\rho\right)=\mu_0\mathbf J_s\) | Supercurrent curl form | OK | — | [DERIVED] substituting (189) into (179); correct. |
| 192 | 66 | \(\mathbf J_s=\dfrac{n_sq}{m}(\chi\nabla\theta-q\mathbf A)\) | Supercurrent with phase | NOTE | Low (known A-07) | [DERIVED] follows from (191) with \(\mathbf j=\rho\nabla\theta\), \(\rho=n_s\); carrier normalization ambiguity remains. |
| 193 | 66 | \(\mathbf J_s=-\dfrac{n_sq^2}{m}\mathbf A\) | London ground-state equation | OK | — | [DERIVED] \(\nabla\theta=0\); correct. |
| 194 | 69 | \(k_{nm}=\dfrac{1}{\lambda_{nm}}=R_H\left(\dfrac{1}{n^2}-\dfrac{1}{m^2}\right)\) | Rydberg formula | OK | — | [DERIVED] standard for \(n<m\); correct. \(R_H\) value requires reduced mass, noted later. |
| 195 | 71 | \(-\dfrac{\chi^2}{2m}\nabla^2\Psi+\dfrac12g_1\chi\phi\Psi=i\chi\dfrac{\partial\Psi}{\partial t}\) | TDSE for hydrogen problem | INHERITS | High | [DERIVED] identical to (156); potential sign inherits (147). |
| 196 | 71 | \(-\dfrac{\chi^2}{2m}\nabla^2\bar\Psi+\dfrac12g_1\chi\phi\bar\Psi=\chi\omega\bar\Psi\) | Time Fourier transform | INHERITS | High | [DERIVED] \(\partial_t\to-i\omega\) gives \(\chi\omega\bar\Psi\); sign convention consistent; potential inherits. |
| 197 | 71 | \(-\dfrac{\chi^2}{2m}\nabla^2\bar\Psi+\dfrac12g_1\chi\phi\bar\Psi=E\bar\Psi\) | Time-independent Schrödinger equation | INHERITS | High | [DERIVED] \(E=\chi\omega\); correct algebra; potential inherits. |
| 198 | 71 | \(R_H=\dfrac{me^2g_1^2}{256\pi^3\epsilon_0^2c\chi}\) | Rydberg–coupling relation | **DEFECT** | Medium (known F-08; EQ-06) | [DERIVED] with \(g_1=2e/\hbar,\chi=\hbar\) this equals \(R_\infty=1.09737316\times10^7\,\mathrm{m^{-1}}\), not \(R_H=1.09677584\times10^7\,\mathrm{m^{-1}}\). Missing reduced-mass factor \(m_r/m_e=1/(1+m_e/m_p)\). |

---

## Status counts

| Status | Count | Equations |
|---|---:|---|
| OK | **39** | 136, 137, 138, 140, 141, 142, 143, 144, 145, 146, 149, 157, 158, 160, 161, 164, 165, 166, 167, 170, 171, 172, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 186, 187, 189, 191, 193, 194 |
| Direct defect | **8** | 139 (Low), 147 (High), 168 (High), 169 (High), 173 (High; A-30, corrected W3), 185 (Low), 190 (High), 198 (Medium) |
| Inherits (147) | **12** | 148, 150, 151, 152, 153, 154, 155, 156, 159, 195, 196, 197 (all High) |
| Note / heuristic / ambiguity | **4** | 162 (Low; W3 partial), 163 (Low), 188 (Low), 192 (Low) |
| **Total** | **63** | 136–198 |

By severity of directly defective rows: **High 5** (147, 168, 169, 173, 190), **Medium 1** (198), **Low 2** (139, 185). Including inherited rows: High 17, Medium 1, Low 2, Notes 4, OK 39.

---

## Itemized findings

### New findings

#### EQ-01 — Low — Eq. (139): spatial component sign is inconsistent with (140) and the stated derivative convention

**Evidence.**
- `[OBSERVED]` p. 54, Eq. (139): \(D^\mu=\left(\partial^t-i\frac{g_1\phi}{2c},\,\nabla\right)\).
- `[OBSERVED]` p. 54, immediately before (140): "expanding the Lorentz-invariant differential operator \(\partial_\mu=(\frac1c\partial_t,\nabla)\)".
- `[OBSERVED]` p. 54, Eq. (140): \(D_\mu D^\mu=\frac1{c^2}(\partial_t-i\frac{g_1\phi}{2})^2-\nabla^2\).

**Analysis.** `[DERIVED]` With \(\partial_\mu=(\frac1c\partial_t,\nabla)\), the contravariant spatial components are \(\partial^\mu=(\frac1c\partial_t,-\nabla)\). Since \(A^\mu=(\phi/c,\mathbf0)\) and \(D^\mu=\partial^\mu-i\frac{g_1}{2}A^\mu\), the spatial components must be \(-\nabla\). Contracting the printed (139) with \(D_\mu=(\frac1c\partial_t-i\frac{g_1\phi}{2c},\nabla)\) would give \(+\nabla^2\), contradicting (140). The printed sign is a local notation typo; it does not propagate into (140)–(141), which use the correct contraction.

**Correction / next check.** Change the spatial entry of (139) to \(-\nabla\), or write the tuple as covariant components \(D_\mu\) and label it consistently.

---

#### EQ-02 — Low — Eq. (162): peak-frequency differentiation is paired with a wavelength displacement formula

**Evidence.**
- `[OBSERVED]` p. 59: "\(B(\nu,T)\) where \(\nu=\omega/2\pi\) is the ordinary frequency: \(B(\nu,T)=\nu^3F(\nu/T)\)" (161).
- `[OBSERVED]` p. 59: "By differentiating \(B(\nu,T)\) with respect to \(\nu\), Wien discovered that the density had a single peak frequency per temperature ... \(\lambda_{\rm peak}=b/T\)" (162).

**Analysis.** `[DERIVED]` Differentiating a frequency-density \(B_\nu=\nu^3F(\nu/T)\) with respect to \(\nu\) locates the peak in **frequency**, \(\nu_{\rm peak}=x\,k_BT/h\) with \(x\approx2.821439\), i.e. the corresponding wavelength is \(\lambda=hc/(xk_BT)\approx5.099\times10^{-3}\,\mathrm{m\,K}/T\). The standard Wien wavelength constant \(b=2.8978\times10^{-3}\,\mathrm{m\,K}\) is obtained from \(B_\lambda(\lambda,T)\). The two peaks are not the same condition; the text's \(b/T\) is the \(B_\lambda\) displacement law. Eq. (162) itself is a standard true statement, but the derivation sentence uses the wrong spectral density variable and does not justify the constant \(b\) quoted.

**Correction / next check.** Either define \(B(\lambda,T)\) for the wavelength form, or state the frequency form \(\nu_{\rm peak}=b' T\) and give \(b'\) separately. Do not claim that differentiating \(B_\nu\) yields \(\lambda_{\rm peak}=b/T\).

---

### Independently confirmed first-wave findings (not new)

#### EQ-04 — High — Eq. (147): exact sign error in the non-relativistic reduction (known F-03)

**Evidence.**
- `[OBSERVED]` p. 55, Eq. (147), right-hand side \(\Psi\) coefficient: \(-\left(\omega_0-\frac{g_1\phi}{2}\right)^2\).
- `[OBSERVED]` p. 55, Eq. (147), derivative coefficients: \(-\;i(2\omega_0+g_1\phi)\,\partial_t\Psi\) and \(\partial_t^2\Psi\).
- `[OBSERVED]` p. 53, Eqs. (134)–(135): \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\), \(D_\mu\equiv\partial_\mu-i\frac{q}{\hbar}A_\mu\) (and \(D_\mu\equiv\partial_\mu-i\frac{g_1}{2}A_\mu\) in (135)).
- `[OBSERVED]` p. 56, Eq. (155): \(-\frac{\hbar^2}{2m}\nabla^2\Psi+V\Psi=i\hbar\partial_t\Psi\), with \(V=q\phi\) and \(g_1=2q/\hbar\).

**Independent verification.** `[DERIVED]` SymPy expansion of
\[
\left(\partial_t-i\frac{g_1\phi}{2}\right)^2\!\left(\Psi e^{-i\omega_0 t}\right)e^{i\omega_0 t}
\]
returns
\[
\partial_t^2\Psi-i(2\omega_0+g_1\phi)\partial_t\Psi-\left(\omega_0+\frac{g_1\phi}{2}\right)^2\Psi,
\]
not \(-\left(\omega_0-\frac{g_1\phi}{2}\right)^2\). The difference between the correct and printed \(\Psi\) coefficients is exactly \(-2g_1\omega_0\phi\). The printed coefficient expands as \(-\omega_0^2+\omega_0g_1\phi-g_1^2\phi^2/4\), while the correct one is \(-\omega_0^2-\omega_0g_1\phi-g_1^2\phi^2/4\).

**Downstream impact.** Because (148) substitutes (147), the sign of the surviving first-order potential term in (150)–(154) flips. With the paper's own \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) convention, the correct limit is \(V=-q\phi\), whereas (155) inserts \(V=+q\phi\). This is an internal convention inconsistency, not an error in the standard Schrödinger equation as such: if \(q=-|e|\), (155) is the usual attractive electron equation, while (134) with the stated \(D_\mu\) would predict the opposite sign for a constant \(\phi\). The factors \(1/c^2\) in (148)/(150), \(1/(2\omega_0)\) in (151)/(152), and \(\chi\) in (154) are all present and correct; **no \(c\) factors were dropped** in (148)–(151). Apart from the sign inherited from (147), no further algebra errors were found in (148)–(156).

**Correction / next check.** Keep one convention:
- With \(D_\mu=\partial_\mu-iqA_\mu/\hbar\), change (147) to \((\omega_0+g_1\phi/2)^2\) and carry \(V=-q\phi\) through (150)–(156), (159), and (195)–(197).
- Alternatively, keep the printed final \(V=+q\phi\) (for \(q<0\)) and flip the sign of \(q\) in \(D_\mu\) (or in (128)/(134)), which also requires revisiting the Maxwell source signs (F-02).

---

#### EQ-05 — High — Eqs. (168), (169), (190): wrong sign of the \(A^2\) term in the covariant Maxwell/Proca equations (known F-02)

**Evidence.**
- `[OBSERVED]` p. 61, Eq. (168): \(\frac1{\mu_0}\partial_\mu F^{\mu\nu}=\kappa g_1j^\nu+\frac{\kappa}{2}g_1^2A^\nu|\psi|^2\).
- `[OBSERVED]` p. 61, Eq. (169): the \(|\psi|^2\) term is \(+\kappa\mu_0g_1^2\phi|\psi|^2/2\).
- `[OBSERVED]` p. 66, Eq. (190): \(\frac1{\mu_0}\partial_\mu F^{\mu\nu}=J^\nu+\frac{q^2}{m}\rho A^\nu\).

**Independent verification.** `[DERIVED]` For \(L=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}+g_2A_\mu A^\mu\rho\) with \(g_2=g_1^2/4\), the Euler–Lagrange equation is
\[
\frac1{\mu_0}\partial_\mu F^{\mu\nu}=-2g_2\rho A^\nu=-\frac{\kappa}{2}g_1^2\rho A^\nu,
\]
not the printed \(+\). In the static scalar sector \(A_0=\phi/c\), \(\mathbf A=0\), the printed plus sign produces the equation \(\nabla^2\phi=+\mu_0\kappa g_1^2\rho\phi/2\), which is oscillatory/anti-screening; the correct minus sign produces the screened Poisson equation. The spatial equations (179) and (191) have the minus sign and therefore match the physical London result; they are consistent with each other and are not defective. Eq. (169) is the 0-component of the same covariant equation and inherits the wrong sign.

**Correction / next check.** Flip the sign of the \(A^2\) term in (100), (168), (169), and (190), or define \(g_2\) with the opposite sign consistently. Re-derive the static screening equation and the \(A^\nu\) term in (190).

---

#### EQ-06 — Medium — Eq. (198): \(R_H\) formula evaluates to \(R_\infty\); reduced mass missing (known F-08)

**Evidence.**
- `[OBSERVED]` p. 71, Eq. (198): \(R_H=\frac{me^2g_1^2}{256\pi^3\epsilon_0^2c\chi}\).
- `[OBSERVED]` p. 68: the Rydberg formula "was actually universal, if adjusted for reduced mass and atomic number".

**Independent verification.** `[DERIVED]` With \(g_1=2e/\hbar\) and \(\chi=\hbar\),
\[
\frac{me^2g_1^2}{256\pi^3\epsilon_0^2c\hbar}
=\frac{me^4}{64\pi^3\epsilon_0^2c\hbar^3}
=R_\infty.
\]
Numerically this is \(1.09737316\times10^7\,\mathrm{m^{-1}}\), whereas the hydrogen value is
\[
R_H=R_\infty\frac{m_r}{m_e},\quad m_r=\frac{m_em_p}{m_e+m_p},
\]
giving \(1.09677584\times10^7\,\mathrm{m^{-1}}\) (0.0544% lower). The formula is algebraically correct for the infinite-proton-mass limit but mislabeled as \(R_H\). The \(R_H\) symbol in (194) is used with the same value issue.

**Correction / next check.** Replace \(m\) by the reduced mass \(m_r\) in (198), or label the result \(R_\infty\) and state that \(R_H=R_\infty m_r/m_e\).

---

#### EQ-07 — Low — Eqs. (188)–(193): Cooper-pair versus electron normalization ambiguity (known A-07)

**Evidence.**
- `[OBSERVED]` p. 65, Eq. (188): \(\kappa g_1^2=\frac{2q^2}{m}\) (after setting \(\rho_t=n_s\)).
- `[OBSERVED]` p. 65, Eq. (189): \(g_1=2q/\chi\), \(\kappa=\chi^2/(2m)\).
- `[OBSERVED]` p. 65–66: the text first treats "spinless solitons" and then says the superconducting carriers are Cooper pairs, but never fixes a consistent \((q,m,n_s,\theta)\) for pairs in (187)–(193).

**Analysis.** `[DERIVED]` If the carriers are Cooper pairs with \(q=2e\), \(m=2m_e\), and \(n_s\) pair density, then (187)–(188) still give \(\kappa g_1^2=2q^2/m=4e^2/m_e\). But (175), which was derived from the room-temperature electron sector, gives \(\kappa g_1=e\chi/m_e\) (since \(q/m\) is unchanged for a pair). Dividing yields \(g_1=4e/\chi\), contradicting (189) \(g_1=2q/\chi\) evaluated with \(q=e\) and the hydrogen requirement \(g_1=2e/\chi\). If one instead uses electron values for \(q,m\) with electron density \(n_s\), the pair-phase current interpretation of (192) needs an explicit factor of two. The equations are individually correct given their definitions; the ambiguity is in the physical identification of the superconducting carrier.

**Correction / next check.** State explicitly whether \(q,m,n_s\) in (187)–(193) refer to single electrons or Cooper pairs, and adjust (192)/(193) and the factor in (188) consistently. If pairs are intended, the relation to (189) must be revisited.

---

#### EQ-08 — Low — Eq. (185): boundary and decay coordinate mismatch (known; first-wave noted)

**Evidence.**
- `[OBSERVED]` p. 65: "The solution then, at some boundary at \(z=0\) is: \(B_z=B_0e^{-x/\lambda_L}\)" (185).

**Analysis.** `[DERIVED]` For a planar boundary at \(z=0\), the decaying solution is \(B_z(z)=B_0e^{-z/\lambda_L}\) (or \(B_x(x)=B_0e^{-x/\lambda_L}\) for a boundary at \(x=0\)). The printed pair \((z\text{ boundary},x\text{ exponent})\) is a coordinate inconsistency.

**Correction / next check.** Change the exponent to \(e^{-z/\lambda_L}\) or the boundary to \(x=0\).

---

### Already covered by first wave (cross-reference list)

- **F-03** (`02-lagrangian-qm.md`): sign error in (147); potential-sign inconsistency in (155). Independently verified here (EQ-04). Do **not** repeat the erroneous claim that (148)–(151) dropped \(c\) factors; they do not.
- **F-02** (`02-lagrangian-qm.md`): plus sign of \(A^2|\psi|^2\) in (100), (168), (169), (190); spatial (179)/(191) carry the correct minus. Independently verified here (EQ-05).
- **F-08** (`03-experimental-claims.md`): (198) yields \(R_\infty\), not \(R_H\); reduced mass omitted. Independently verified here (EQ-06).
- **Eq. (185) coordinate typo** (`02-lagrangian-qm.md` line ~307; `03-experimental-claims.md` line ~178): confirmed here (EQ-08).
- **Planck/blackbody derivation gaps** (`03-experimental-claims.md`): (163) is heuristic and (166) is inserted without derivation; no algebraic defect in the displayed formulas. Not re-litigated.
- **Cooper-pair normalization** (`08-adversarial-narrative.md`, A-07): confirmed here (EQ-07).
- **Sign in (147) propagated through the hydrogen chain** (`08-adversarial-narrative.md` A-06/A-07): confirmed; (195)–(197) inherit.

---

## Coverage and confidence

- **Coverage:** All 63 numbered equations 136–198 were extracted from the rendered PDF pages (pp. 54–56, 59–62, 65–66, 69, 71) and cross-checked against the layout text. Every number has a table row. The range also includes the unnumbered surrounding equations (e.g. definitions in the text) only where needed for context.
- **Independent checks:** SymPy expansion of (147) (coefficient \(-(\omega_0+g_1\phi/2)^2\)), symbolic verification of the (149)–(151) prefactors, symbolic verification of the (175)/(188)–(189) coupling algebra, symbolic check that (198) equals \(R_\infty\), and numerical CODATA check of \(R_H\) vs \(R_\infty\). The Maxwell/Proca \(A^2\) sign was checked by explicit static scalar-sector variation.
- **Confidence:** **High** for the algebra, factors, and sign identifications in (136)–(159) and (168)–(198); **High** for the page/equation-number mapping (verified against rendered pages); **Medium** for physical-convention judgments where the paper's \(q\) sign, carrier choice, and index placement are stated inconsistently (F-02/F-03 and A-07). The sign error in (147) and the missing reduced mass in (198) are exact and reproducible.
- **Gaps / not done here:**
  - The full derivation of (198) from (195)–(197), including the spherical-harmonic eigenvalue solution, was not re-derived step by step; only the final prefactor and the mass substitution were checked. The missing reduced-mass factor is unambiguous from the two-body reduction.
  - No attempt was made to verify physical claims about superconductivity, blackbody data, or hydrogen spectra beyond the equations; those are covered in first-wave audits 03 and 07/08.
  - Equations outside 136–198 were consulted only for cross-reference definitions ((42), (100), (121), (134), (135)); their own consistency is outside this assignment.
- **Summary:** The equation chain from the Klein–Gordon equation to the Schrödinger equation is algebraically correct except for the single sign slip in (147) and the spatial sign slip in (139); the Maxwell/Proca covariant equations carry a physically consequential sign error in the \(A^2\) term; and the Rydberg relation (198) is exact only for infinite proton mass. No new high-severity defects were found beyond those already identified in the first wave.
