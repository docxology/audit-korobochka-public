# 09 — Numbered Equations 1–67 (Sections 1–9, pp. 4–36)

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; 104-page draft, 31 Dec 2025), §§1–9, pp. 4–36.
**Scope:** Every displayed, numbered equation from Eq. (1) through Eq. (67). Equations were read directly from rendered PDF pages (130–300 dpi), not only from the layout text. Algebra, signs, factors, index placement, dimensions, variable definitions, and derivation status were checked. All findings are tied to printed page and equation number; printed page numbers equal PDF page numbers.

---

## Bottom line

All 67 numbered equations are accounted for. **48 are algebraically/standard-correct as printed; 19 are defective, conditional, tautological, undefined, or contradicted by other parts of the paper.** The serious defects are almost all already documented in the first-wave audits (nonlinear stress tensor, wavefunction ansatz, \(\chi\) tautology, Eq. (23) vs Eq. (51), 1D-to-3D leap, phase/Fourier sign). This pass contributes **five new minor findings** (two equation-level notation/definition gaps, one omitted Fourier normalization, one nonrelativistic equation used in a Lorentz-covariant context, and one constant-phase omission). No new sign or factor error was found in the standard Maxwell/Lorentz/Klein–Gordon algebra beyond the already-known issues.

---

## Status key

| Status | Meaning |
|---|---|
| **Correct** | Standard identity or algebraically correct as printed; assumptions noted where relevant. |
| **Conditional** | Correct only under an unstated approximation, convention, or assumption, or the equation is a definition/ansatz rather than a result. |
| **Error** | A definite mathematical/notational error in the printed relation. |
| **Typo** | Evident typesetting or notation slip; intended content recoverable. |
| **Undefined** | Symbol/operator not defined sufficiently to evaluate. |
| **Contradicted** | Conflicts with another stated equation, definition, or premise in the paper. |

Severity: **Critical** none in this equation range; **High** affects the central derivation; **Medium** affects a stated derivation step but not the final algebraic identity; **Low** local notation/definition issue.

---

## Complete table of equations 1–67

| Eq. | Page | § | Exact equation (as printed) | Status | Severity | Assessment / evidence |
|---:|---:|---:|---|---|---|---|
| 1 | 6 | 2 | \(E=hf=\hbar\omega\) | Correct | — | Standard Planck relation; \(f\) and \(\omega\) distinguished by \(2\pi\). |
| 2 | 6 | 2 | \(\lambda=h/p\) | Correct | — | Standard de Broglie relation. |
| 3 | 7 | 2 | \(-\frac{\hbar^2}{2m}\nabla^2\psi(\mathbf x,t)+V(\mathbf x)\psi(\mathbf x,t)=i\hbar\frac{\partial\psi}{\partial t}\) | Correct | — | Standard time-dependent Schrödinger equation; quoted as known axiom, not derived here. |
| 4 | 18 | 5.3 | \(\mathcal L=\varepsilon_0\mathcal F+\frac{\alpha}{90\pi}\frac{\varepsilon_0}{E_c^2}[4\mathcal F^2+7\mathcal G^2]+\cdots\), \(\mathcal F=\frac12(E^2-c^2B^2)\), \(\mathcal G=c\mathbf E\cdot\mathbf B\) | Correct | — | Standard Euler–Heisenberg weak-field Lagrangian. `[DERIVED]` Coefficient converts to \(2\alpha^2\varepsilon_0^2\hbar^3/(45m^4c^5)\) using \(E_c=m^2c^3/(e\hbar)\); numerical ratio 1.0000. |
| 5 | 18 | 5.3 | \(e\,E_c\,\bar\lambda_c=m_ec^2\) | Correct | — | `[DERIVED]` With \(E_c=m^2c^3/(e\hbar)\), \(\bar\lambda_c=\hbar/(mc)\); numerically \(eE_c\bar\lambda_c=8.1871\times10^{-14}\,\mathrm J=m_ec^2\). |
| 6 | 20 | 6.1 | \(\displaystyle\oint_{S(\bar\lambda_c)}\mathbf D\cdot d\mathbf S=q=-\lvert e\rvert\) | Correct | — | Standard Gauss flux for electron charge \(q=-\lvert e\rvert\). Its compatibility with \(\rho\propto T^{00}\) is separately defective (known F-04). |
| 7 | 20 | 6.1 | \(\mathbf E(\mathbf r)=E(\lvert\mathbf r\rvert)\hat{\mathbf r},\quad E(r)=\frac{q}{4\pi\varepsilon_0r^2}\) | Correct | — | Standard Coulomb far field. |
| 8 | 20 | 6.2 | \(\mathbf F=m\frac{\partial\mathbf v}{\partial t}=q(\mathbf E+\mathbf v\times\mathbf B)\Rightarrow\frac{\partial\mathbf v}{\partial t}=\frac{q}{m}(\mathbf E+\mathbf v\times\mathbf B)\) | Conditional | Low | **New EQ-01.** This is the nonrelativistic Newtonian form; a Lorentz-covariant treatment requires \(\dot{\mathbf p}=q(\mathbf E+\mathbf v\times\mathbf B)\), \(\mathbf p=\gamma m\mathbf v\) (or four-force). Used only qualitatively here. |
| 9 | 21 | 6.2 | \(E=(\sqrt{mc})\cdot(\sqrt{mc})\) | Typo | Low | **Known F-19.** Radical literally covers \(mc\), giving \(mc\) (dimensions of momentum), not \(mc^2\). Intended \((\sqrt m\,c)^2\). Motivational only; mass origin explicitly out of scope. |
| 10 | 21 | 6.3 | \(u(\mathbf r,t)=\frac12(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H),\quad \mathbf S(\mathbf r,t)=\mathbf E\times\mathbf H\) | Contradicted | High | **Known F-05.** Standard linear-medium expressions, not the canonical stress tensor for the nonlinear Euler–Heisenberg/Born–Infeld Lagrangians invoked in §5.3; \(u\neq\frac12(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H)\) in general. |
| 11 | 21 | 6.3 | \(E_0=\int_{\mathbb R^3}u(\mathbf r,0)\,dV\) | Correct | — | Definition of rest energy in the rest frame; inherits Eq. (10)'s nonlinear-density limitation. |
| 12 | 21 | 6.3 | \(\partial_\mu J_q^\mu=0\quad \partial_\mu T^{\mu0}=0\) | Correct | — | Component continuity equations; \(\partial_\mu T^{\mu0}=0\) is the \(\nu=0\) energy conservation law. |
| 13 | 21 | 6.3 | \(\frac{\partial u}{\partial t}+\nabla\cdot\mathbf S=0\) | Contradicted | High | **Known F-05.** For the field alone the Poynting theorem is \(\partial_tu+\nabla\cdot\mathbf S=-\mathbf J\cdot\mathbf E\); the source term is dropped even though Eq. (49) later couples \(\rho_q\) as a Maxwell source. |
| 14 | 23 | 7 | \(\chi\equiv E_0/\omega_0\) | Correct | — | Definition, not derivation. Known F-01/F-20; \(\chi\) is then boosted into \(E=\chi\omega\). |
| 15 | 23 | 7 | \(\mathbf x=\frac1E\int_{\mathbb R^3}\mathbf xT^{00}d^3x\) | Conditional | Medium | **Known F-10.** For a Coulomb tail \(T^{00}\sim r^{-4}\), \(\int\lvert\mathbf x\rvert T^{00}d^3x\sim\int dr/r\) diverges logarithmically; regularization/support assumptions needed. |
| 16 | 23 | 7 | \(\mathbf v=\partial_t\mathbf x=\frac1E\int x^j\frac{\partial T^{00}}{\partial t}d^3x\) | Correct | — | Correct differentiation of Eq. (15), assuming constant \(E\) and differentiable density; inherits Eq. (15)'s convergence issue. |
| 17 | 23 | 7 | \(\frac{\partial T^{00}}{\partial t}=-c\partial_iT^{i0}\Rightarrow \mathbf v=\frac cE\int T^{0j}d^3x\) | Correct | — | `[DERIVED]` With \(\partial_\mu T^{\mu0}=0\), \(\partial_0=(1/c)\partial_t\); integration by parts gives \(c/E\int T^{j0}d^3x\), identified with \(T^{0j}\) by stress-tensor symmetry. |
| 18 | 23 | 7 | \(\mathbf v=\frac{c^2}{E}\mathbf P\) | Correct | — | Standard relativistic relation \(\mathbf p=E\mathbf v/c^2\) for total energy. |
| 19 | 23 | 7 | \(P^\mu=(E_0/c,\mathbf 0)\) | Correct | — | Correct rest-frame four-momentum in this metric/normalization. (Known F-17 concerns the adjacent §6.2 text, not this equation.) |
| 20 | 24 | 7 | \(P^\mu=(\gamma E_0/c,\gamma E_0v/c^2,0,0)\) | Correct | — | Standard boost of Eq. (19). |
| 21 | 24 | 7 | \(E=\gamma E_0\) | Correct | — | Standard energy transformation. |
| 22 | 24 | 7 | \(p_\parallel=\gamma E_0v/c^2\) | Correct | — | Standard longitudinal momentum; consistent with \(P^0=E/c\). |
| 23 | 24 | 7 | \(\phi=\omega_0t'-k_yy'-k_zz'\) | Contradicted | High | **Known F-06/A-08.** Rest-frame \(k^\mu=(\omega_0/c,0,k_y,k_z)\) is incompatible with the mass-shell dispersion Eq. (51) unless \(k_y=k_z=0\); local phase gradient vs aggregate four-wavenumber not distinguished. |
| 24 | 24 | 7 | \(t'=\gamma(t-\frac{v}{c^2}x),\ x'=\gamma(x-vt),\ y'=y,\ z'=z\) | Correct | — | Standard inverse Lorentz transformation from lab to rest frame. |
| 25 | 24 | 7 | \(\phi=\omega_0\gamma(t-\frac{v}{c^2}x)-k_yy-k_zz=\gamma\omega_0t-\frac{\gamma\omega_0v}{c^2}x-k_yy-k_zz\) | Correct | — | Correct substitution given \(k_x=0\) in the rest frame. |
| 26 | 24 | 7 | \(k^\mu=(\gamma\omega_0/c,\gamma\omega_0v/c^2,k_y,k_z)\) | Correct | — | Correct wave four-vector after boost. |
| 27 | 24 | 7 | \(\omega=\gamma\omega_0\) | Correct | — | Correct boost of phase frequency (conceptual caveat known F-11: not a violation of time dilation). |
| 28 | 24 | 7 | \(k_\parallel=\gamma\omega_0v/c^2\) | Correct | — | Correct longitudinal wavenumber. |
| 29 | 24 | 7 | \(\frac E\omega=\frac{\gamma}{\gamma}\cdot\frac{E_0}{\omega_0}=\chi\) | Correct | — | Algebraically correct identity from Eqs. (21) and (27); does not derive \(\chi\). Known F-01. |
| 30 | 25 | 7 | \(\frac{p_\parallel}{k_\parallel}=\frac{\gamma v/c^2}{\gamma v/c^2}\cdot\frac{E_0}{\omega_0}=\chi\) | Correct | — | Same identity from Eqs. (22) and (28). |
| 31 | 25 | 7 | \(E=\chi\omega\quad p=\chi k\) | Conditional | Medium | **Known F-01/A-02.** Rearrangement of the above ratios; both \(E,\omega\) and \(p,k\) scale identically, so this is a kinematic identity for one mode, not a derivation of Planck/de Broglie or of \(\hbar\). |
| 32 | 27 | 8.1 | \(\Box_c\phi=0\) | Correct | — | Standard source-free wave equation. Conceptual claim that it makes a preferred frame unnecessary is known F-12. |
| 33 | 29 | 8.2 | \(\rho(\mathbf x,t)=\frac{T^{00}(t,\mathbf x)}{\int T^{00}(t,\mathbf x)d^3x},\quad \rho_q(\mathbf x,t)=q\rho(\mathbf x,t)\) | Contradicted | High | **Known F-02/F-04/A-06.** Density is a coarse-grained ansatz; Coulomb far field \(T^{00}\sim r^{-4}\) gives nonzero charge outside \(\bar\lambda_c\), inconsistent with exact flux Eq. (6). |
| 34 | 30 | 8.2 | \(\theta(\mathbf x=0,\tau)=k_\mu x^\mu+\theta_0=\omega_0\tau-\mathbf k\cdot\mathbf x+\theta_0=\omega_0\tau+\theta_0\) | Correct | — | At \(\mathbf x=0\), \(k_\mu x^\mu=\omega_0\tau\). Middle expression mixes general \(\mathbf x\) with the \(\mathbf x=0\) evaluation, but the result is correct. |
| 35 | 30 | 8.2 | \(S=mc^2\int d\tau=E_0\tau=\chi\theta\) | Conditional | Low | **New EQ-02.** With Eq. (34), \(\chi\theta=E_0\tau+\chi\theta_0\); the equality requires \(\theta_0=0\) or \(S=\chi(\theta-\theta_0)\). Text later arbitrarily sets the global phase to zero. Also known F-08 sign conflict with Eq. (70). |
| 36 | 30 | 8.2 | \(e^{i\theta}=e^{iS/\chi}\) | Correct | — | Correct if \(S=\chi\theta\) (up to the same \(\theta_0\) convention). |
| 37 | 30 | 8.2 | \(\psi(\mathbf x,t)=\sqrt{\rho(\mathbf x,t)}\,e^{i\theta(\mathbf x,t)}\) | Conditional | Medium | **Known F-02/F-03.** Explicit representation/ansatz; no soliton field equation is solved to produce it, and the claimed Lorentz invariance is false for \(T^{00}\). |
| 38 | 31 | 8.2 | \(\rho=\psi^*\psi=\lvert\psi\rvert^2\) | Correct | — | Correct given Eq. (37). |
| 39 | 31 | 8.2 | \((\cos\theta,\sin\theta)=\frac{1}{2\sqrt{\psi^*\psi}}\left(\psi+\psi^*,\frac1i(\psi-\psi^*)\right)\) | Correct | — | Correct inversion; undefined where \(\rho=0\), acknowledged in text (known F-14). |
| 40 | 32 | 8.3 | \(P_\mu=\partial_\mu S=\chi\partial_\mu\theta\) | Conditional | Medium | **Known F-13.** Correct if the phase is single-valued and the Hamilton–Jacobi relation holds; paper elsewhere stresses circulation/S¹ topology, so global gradient need not exist. |
| 41 | 32 | 8.3 | \(u^\mu=\frac{\chi}{m}\partial^\mu\theta\) | Correct | — | Correct from \(P^\mu=mu^\mu\) and Eq. (40) with \(P^\mu=(E/c,\mathbf p)\). |
| 42 | 32 | 8.3 | \(J^\mu=\rho_q u^\mu=q\rho u^\mu=\frac{q\chi}{m}\partial^\mu\theta\,\rho\equiv\frac{q\chi}{m}j^\mu\) | Correct | — | Correct definition; \(q=-\lvert e\rvert\) gives the electron sign. |
| 43 | 32 | 8.3 | \(\partial^\mu\psi=\frac{\partial^\mu\rho}{2\rho}\psi+i\partial^\mu\theta\,\psi\) | Correct | — | Product rule on Eq. (37). |
| 44 | 32 | 8.3 | \(\partial^\mu\psi^*=\frac{\partial^\mu\rho}{2\rho}\psi^*-i\partial^\mu\theta\,\psi^*\) | Correct | — | Complex conjugate of Eq. (43). |
| 45 | 32 | 8.3 | \(\psi\partial^\mu\psi^*=\frac{\partial^\mu\rho}{2}-i\partial^\mu\theta\cdot\rho\) | Correct | — | Direct multiplication; verified. |
| 46 | 32 | 8.3 | \(\psi^*\partial^\mu\psi=\frac{\partial^\mu\rho}{2}+i\partial^\mu\theta\cdot\rho\) | Correct | — | Direct multiplication; verified. |
| 47 | 32 | 8.3 | \(j^\mu=\frac i2(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\) | Correct | — | Substituting Eqs. (45)–(46) gives \(j^\mu=\rho\partial^\mu\theta\), matching Eq. (42). |
| 48 | 32 | 8.3 | \(J^\mu=\frac{q\chi}{m}j^\mu=\frac{q\chi}{2m}i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\) | Correct | — | Correct scaling of Eq. (47). |
| 49 | 32 | 8.3 | \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\) | Correct | — | Standard Maxwell equation; sign consistent with \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\) and the paper's \(J^0=c\rho_q\). |
| 50 | 33 | 9.1 | \(E^2=p^2c^2+m^2c^4\) | Correct | — | Standard relativistic energy–momentum relation. |
| 51 | 33 | 9.1 | \(\omega^2=c^2k^2+\omega_0^2\) | Correct | — | Algebraically correct from Eq. (50) with Eq. (31) and \(E_0=mc^2=\chi\omega_0\); conflicts with Eq. (23) as noted (known F-06). |
| 52 | 33 | 9.1 | \(K_{i\mu}K_i^{\ \mu}=K_\mu K^\mu=\frac{\omega^2}{c^2}-\lvert\mathbf k\rvert^2=\frac{\omega_0^2}{c^2}\) | Correct | — | Lorentz scalar contracting rest-frame and boosted four-wavevectors; \(i\) is an initial-frame label, not a summed spacetime index (notation is nonstandard). |
| 53 | 33 | 9.1 | \(\omega=\omega_0\sqrt{1+\frac{c^2k^2}{\omega_0^2}}\approx\omega_0+\frac{c^2k^2}{2\omega_0}=\omega_0+\frac{\chi}{2m}k^2\) | Correct | — | `[DERIVED]` Binomial expansion; \(c^2/(2\omega_0)=\chi/(2m)\) using \(\omega_0=mc^2/\chi\). Verified numerically ratio 1.0. |
| 54 | 33 | 9.1 | \(\omega=\frac{\chi}{2m}k^2\) | Typo | Low | **New EQ-03.** Eq. (53) gives \(\omega_{\rm total}=\omega_0+\chi k^2/(2m)\); dropping the rest term silently reuses \(\omega\) for the envelope frequency. Define \(\Omega=\omega-\omega_0\). |
| 55 | 33 | 9.1 | \(v_{\rm phase}=\frac\omega k=\frac{\chi k}{2m}=\frac{p}{2m}=\frac12v=\frac12\frac{\partial\omega}{\partial k}=\frac12v_{\rm group}\) | Correct | — | Correct for the nonrelativistic envelope dispersion Eq. (54); inherits the \(\omega\) redefinition caveat of EQ-03. |
| 56 | 34 | 9.2 | \(\bar\eta(k,\omega)=\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\eta(x,t)e^{-i(kx-\omega t)}dx\,dt\) | Correct | — | Valid unnormalized forward transform under the stated \(e^{i(kx-\omega t)}\) convention. |
| 57 | 34 | 9.2 | \(\eta(x,t)=\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}\bar\eta(k,\omega)e^{i(kx-\omega t)}dk\,d\omega\) | Error | Low | **New EQ-04.** Not the inverse of Eq. (56): needs \((2\pi)^{-2}\). The missing normalization does not affect the derived PDEs, but the stated transform pair is incorrect. |
| 58 | 34 | 9.2 | \(\omega^2=\alpha k^4\Rightarrow\alpha k^4\bar\eta-\omega^2\bar\eta=0\) | Correct | — | Correct Fourier-space dispersion. |
| 59 | 34 | 9.2 | \(\eta_{tt}+\alpha\eta_{xxxx}=0\) | Correct | — | `[DERIVED]` With \(\partial_t\to-i\omega,\ \partial_x\to ik\), inverse of Eq. (58) is \(\eta_{tt}+\alpha\eta_{xxxx}=0\). |
| 60 | 34 | 9.2 | \(\eta_{tt}+\alpha\eta_{xxxx}-\beta\left(\int_0^L(\eta_x)^2dx\right)\eta_{xx}=0\) | Conditional | Low | **New EQ-05.** Matches the standard Woinowsky–Krieger sign for positive tension parameter, but \(\beta\) and \(L\) are not defined or dimensioned in the text. |
| 61 | 34 | 9.2 | \(\omega\bar\psi=\frac{\chi}{2m}k^2\bar\psi\) | Correct | — | Fourier-space nonrelativistic dispersion. |
| 62 | 35 | 9.2 | \(i\frac{\partial\psi}{\partial t}=-\frac{\chi}{2m}\nabla^2\psi\) | Contradicted | Medium | **Known F-08/A-11.** Correct for \(\psi\propto e^{i(kx-\omega t)}\), but §8's \(\psi=\sqrt{\rho}e^{i\theta}\) with \(\theta=\omega t-kx\) has opposite time sign; \(i\partial_t\psi=-\omega\psi\) vs RHS \(+\omega\psi\). |
| 63 | 35 | 9.2 | \(\Box_{v_p(\mathbf x)}\psi=0\) | Undefined | Medium | **Known F-19.** Operator \(\Box_{v_p(\mathbf x)}\) with position-dependent phase velocity is never defined; no equivalence proof to Schrödinger beyond assertion. |
| 64 | 35 | 9.2 | \(\omega^2\bar\psi=c^2k^2\bar\psi+\omega_0^2\bar\psi\) | Correct | — | Fourier transform of Eq. (51). |
| 65 | 35 | 9.2 | \(-\frac{\partial^2\psi}{\partial t^2}=-c^2\frac{\partial^2\psi}{\partial x^2}+\omega_0^2\psi\) | Conditional | Medium | **Known F-15/A-16.** Correct 1D inverse transform under Eq. (56)'s convention, but written with \(\partial_x^2\) while §9 claims 3+1D; should be \(\nabla^2\). |
| 66 | 35 | 9.2 | \(\frac{\partial^2\psi}{\partial t^2}-c^2\frac{\partial^2\psi}{\partial x^2}+\left(\frac{mc^2}{\chi}\right)^2\psi=0\) | Conditional | Medium | **Known F-15.** Algebraically correct rearrangement of Eq. (65) with \(\omega_0=mc^2/\chi\), but again 1D only. |
| 67 | 35 | 9.2 | \(\Box\psi+\frac{m^2c^2}{\chi^2}\psi=\left(\partial_\mu\partial^\mu+\frac{m^2c^2}{\chi^2}\right)\psi=0\) | Conditional | Medium | **Known F-15/F-09.** Correct 3+1 Klein–Gordon form after dividing Eq. (66) by \(c^2\), but the jump from 1D Eqs. (65)–(66) to \(\Box\) is unstated; also reverse-engineered from the assumed dispersion. |

**Status totals (67 equations):** Correct **48** · Conditional **10** · Contradicted **5** · Typo **2** · Error **1** · Undefined **1**.

---

## Independent checks on nonstandard/derived equations

`[DERIVED]` checks performed directly from the printed forms:

1. **Eq. (4) coefficient.** Using \(E_c=m^2c^3/(e\hbar)\) and \(\alpha=e^2/(4\pi\varepsilon_0\hbar c)\), the printed coefficient \(\alpha\varepsilon_0/(90\pi E_c^2)\) equals \(2\alpha^2\varepsilon_0^2\hbar^3/(45m^4c^5)\), the standard weak-field Euler–Heisenberg coefficient for the \((E^2-c^2B^2)^2\) term when \(\mathcal F=\frac12(E^2-c^2B^2)\). Numerical ratio: \(1.0000000000000002\).
2. **Eq. (5).** Numerically \(E_c=1.3232854749\times10^{18}\,\mathrm{V/m}\), \(\bar\lambda_c=3.861592677\times10^{-13}\,\mathrm m\), giving \(eE_c\bar\lambda_c=8.187105777\times10^{-14}\,\mathrm J=510.99895\,\mathrm{keV}=m_ec^2\).
3. **Eq. (17) sign.** From \(\partial_\mu T^{\mu0}=0\): \((1/c)\partial_tT^{00}+\partial_iT^{i0}=0\Rightarrow\partial_tT^{00}=-c\partial_iT^{i0}\). Integration by parts gives \(+\frac cE\int T^{j0}d^3x\); equals Eq. (17)'s \(T^{0j}\) only if the stress tensor is symmetric. Symmetry is standard for the EM Hilbert tensor but is not stated here.
4. **Eq. (47) identity.** Substituting Eqs. (45)–(46): \(\frac i2[(\partial^\mu\rho/2-i\rho\partial^\mu\theta)-(\partial^\mu\rho/2+i\rho\partial^\mu\theta)]=\rho\partial^\mu\theta\). Matches Eq. (42).
5. **Eq. (53).** \(\omega_0\sqrt{1+c^2k^2/\omega_0^2}=\omega_0+\frac{c^2k^2}{2\omega_0}+O(k^4)\); \(\frac{c^2}{2\omega_0}=\frac{c^2\chi}{2mc^2}=\frac{\chi}{2m}\). Correct.
6. **Eq. (55).** For \(\omega=\chi k^2/(2m)\), \(\omega/k=\chi k/(2m)=p/(2m)=v/2\), and \(\partial\omega/\partial k=\chi k/m=v\). Correct nonrelativistic result.
7. **Fourier pair Eqs. (56)–(57).** With \(F(k,\omega)=\int\eta e^{-i(kx-\omega t)}dx\,dt\), the inverse is \(\eta=(2\pi)^{-2}\int F e^{i(kx-\omega t)}dk\,d\omega\); Eq. (57) omits \((2\pi)^{-2}\). Derivative mapping \(\partial_t\to-i\omega,\ \partial_x\to ik\) is correct for the stated convention.
8. **Eqs. (64)–(67).** Substituting \(\omega^2\to-\partial_t^2\), \(c^2k^2\to-c^2\partial_x^2\) into Eq. (64) gives Eq. (65); multiplying by \(-1\) and using \(\omega_0=mc^2/\chi\) gives Eq. (66); dividing by \(c^2\) and replacing \(\partial_x^2\to\nabla^2\) gives Eq. (67). Algebraically correct; the 1D-to-3D replacement is the known gap.

---

## New findings (not already in the first-wave audits)

### EQ-01 — Low — Eq. (8) uses the nonrelativistic Lorentz-force form in a Lorentz-covariant paper

- **Location:** §6.2, p. 20, Eq. (8).
- **Evidence:** `[OBSERVED]` “\(\mathbf F=m\frac{\partial\mathbf v}{\partial t}=q(\mathbf E+\mathbf v\times\mathbf B)\Rightarrow\frac{\partial\mathbf v}{\partial t}=\frac{q}{m}(\mathbf E+\mathbf v\times\mathbf B)\).”
- **Analysis:** `[DERIVED]` The equation is Newton's second law for constant mass and is correct only for \(v\ll c\). In the paper's own covariant setting the force law is \(\dot{\mathbf p}=q(\mathbf E+\mathbf v\times\mathbf B)\) with \(\mathbf p=\gamma m\mathbf v\), or \(dp^\mu/d\tau=qF^{\mu\nu}u_\nu\). The nonrelativistic form is not used later quantitatively, but it is presented under the heading “Mass” and immediately before the paper's relativistic kinematics.
- **Correction:** Use the covariant/relativistic form, or explicitly label Eq. (8) as the \(v\ll c\) limit.

### EQ-02 — Low — Eq. (35) omits the arbitrary constant phase \(\theta_0\) present in Eq. (34)

- **Location:** §8.2, p. 30, Eqs. (34)–(35).
- **Evidence:** `[OBSERVED]` Eq. (34): “\(\theta(\mathbf x=0,\tau)=\omega_0\tau+\theta_0\)”; Eq. (35): “\(S=mc^2\int d\tau=E_0\tau=\chi\theta\).”
- **Analysis:** `[DERIVED]` Since \(\chi\omega_0\tau=E_0\tau\), Eq. (35) requires \(\chi\theta=E_0\tau\), hence \(\theta_0=0\) or \(S=\chi(\theta-\theta_0)\). The text calls \(\theta_0\) arbitrary and later p. 31 sets the overall phase to zero; that convention is not stated at Eq. (35). The subsequent \(e^{i\theta}=e^{iS/\chi}\) therefore also drops a constant phase.
- **Correction:** State \(\theta_0=0\) at this point, or write \(S=\chi(\theta-\theta_0)\) and carry the global phase through Eqs. (36)–(39).

### EQ-03 — Low — Eq. (54) silently reuses \(\omega\) after removing the rest frequency

- **Location:** §9.1, p. 33, Eqs. (53)–(55).
- **Evidence:** `[OBSERVED]` Eq. (53): “\(\omega\approx\omega_0+\frac{\chi}{2m}k^2\)”; Eq. (54): “\(\omega=\frac{\chi}{2m}k^2\).”
- **Analysis:** `[DERIVED]` Eq. (54) cannot use the same \(\omega\) as Eq. (53): subtracting \(\omega_0\) produces an envelope frequency, not the original total frequency. Eq. (55) then computes \(\omega/k\) using this redefined symbol. The algebra is correct for the envelope, but the symbol is not redefined.
- **Correction:** Define \(\Omega\equiv\omega-\omega_0\) and write \(\Omega=\chi k^2/(2m)\), \(v_{\rm phase}=\Omega/k\), and \(v_{\rm group}=\partial\Omega/\partial k\).

### EQ-04 — Low — Eq. (57) is not the inverse Fourier transform of Eq. (56)

- **Location:** §9.2, p. 34, Eqs. (56)–(57).
- **Evidence:** `[OBSERVED]` Eq. (56): \(\bar\eta(k,\omega)=\int\!\!\int\eta(x,t)e^{-i(kx-\omega t)}dx\,dt\); Eq. (57): \(\eta(x,t)=\int\!\!\int\bar\eta(k,\omega)e^{i(kx-\omega t)}dk\,d\omega\).
- **Analysis:** `[DERIVED]` With Eq. (56)'s unnormalized forward convention, the inverse must carry \((2\pi)^{-2}\). Without it, Eq. (57) reconstructs \(\eta\) up to an overall \((2\pi)^2\) factor. The PDE derivations do not depend on this convention, but the stated transform pair is wrong as an identity.
- **Correction:** Put \((2\pi)^{-2}\) in Eq. (57), or adopt a symmetric normalization with \((2\pi)^{-1}\) in each integral.

### EQ-05 — Low — Eq. (60) introduces undefined parameters \(\beta\) and \(L\)

- **Location:** §9.2, p. 34, Eq. (60).
- **Evidence:** `[OBSERVED]` “\(\eta_{tt}+\alpha\eta_{xxxx}-\beta\left(\int_0^L(\eta_x)^2dx\right)\eta_{xx}=0\).”
- **Analysis:** `[DERIVED]` The form matches the standard Woinowsky–Krieger equation for an extensible beam with immovable ends when \(\beta>0\), but the paper never defines \(\beta\), its dimensions, or the length \(L\) for the soliton analogy. The earlier \(\alpha=EI/(\rho A)\) is defined; \(\beta\) is not.
- **Correction:** Define \(\beta\) (e.g. \(EA/(2\rho AL)\) or the author's convention) and the domain length \(L\), or label Eq. (60) as a schematic imported example.

---

## Already covered by the first wave

The following are known defects from `audits/00–08` and `RED_TEAM_AUDIT.md`; they are cross-referenced rather than re-counted as new.

| Equations | Existing finding | Summary |
|---|---|---|
| 14, 29–31 | 01 F-01/F-20; RED_TEAM A-02 | \(\chi\equiv E_0/\omega_0\) is defined; \(E=\chi\omega\), \(p=\chi k\) are kinematic identities for one mode, not derivations of \(\hbar\) or universality. |
| 9, 63 | 01 F-19; RED_TEAM A-18 | Eq. (9) dimension/typing slip and motivational character; Eq. (63) undefined \(\Box_{v_p(\mathbf x)}\). |
| 10, 11, 13 | 01 F-05 | Linear Maxwell stress/Poynting expressions are used although the theory is nonlinear; Eq. (13) also omits the source term. |
| 15, 16 | 01 F-10 | Center-of-energy integral not absolutely convergent for a Coulomb tail. |
| 23, 51 | 01 F-06; RED_TEAM A-08 | Rest-frame transverse \(k_y,k_z\) contradicts the mass-shell dispersion; aggregate vs local wavevector unresolved. |
| 33, 37 | 01 F-02/F-03/F-04; RED_TEAM A-06 | \(\rho\propto T^{00}\) and \(\psi=\sqrt{\rho}e^{i\theta}\) are ansätze; Coulomb-tail charge inconsistency; claimed Lorentz invariance of \(T^{00}\)-based density false. |
| 35, 56–57, 61–62 | 01 F-08; RED_TEAM A-11 | Phase/Fourier/action sign convention: §8's positive-time phase conflicts with the Fourier convention used to obtain Eq. (62); action sign conflicts with Eq. (70). |
| 40–48 | 01 F-13 | Hamilton–Jacobi/current continuity asserted before a dynamical equation; phase circulation/multivaluedness ignored. |
| 50–67 | 01 F-09 | KG/Schr equations are the Fourier transform of an assumed dispersion, not a unique soliton derivation. |
| 65–67 | 01 F-15; RED_TEAM A-16 | 1+1D derivative promoted to 3+1D \(\Box\) without justification. |
| 19 (adjacent text) | 01 F-17 | §6.2 prints \(P^\mu P_\mu=m^2c^4\) although the stated normalization \(P^0=E/c\) gives \(m^2c^2\). |
| 27 | 01 F-11 | “Frequency increases with boost” is lab phase frequency, not violation of time dilation. |
| 32 | 01 F-12 | Lorentz-invariant linear wave equation does not by itself remove a preferred frame from the nonlinear/nonlocal theory. |

---

## Coverage, confidence, gaps

- **Coverage:** 67/67 numbered equations in §§1–9 (pp. 4–36) were read from the PDF and tabulated. Pages 4–5, 8–17, 19, 22, 26, 28, 36 contain no numbered equations in this range; Eq. (1) is p. 6, Eq. (67) is p. 35.
- **Method:** Cross-checked the layout text against rendered page images for fractions, radicals, signs, and index placement. Independently re-derived Eqs. (17), (29)–(31), (45)–(48), (52)–(55), (56)–(59), and (64)–(67); numerically checked Eqs. (4), (5), and (53).
- **Confidence:** **High** for the algebraic/sign status of all equations and for the count. **Medium** for Eq. (52)'s label convention (the `i` appears to label the initial/rest frame, but this is not explicitly stated) and for whether Eq. (60) is intended as an illustrative standard WK equation rather than a derived one.
- **Not independently verified:** The microscopic QED loop derivation of the Euler–Heisenberg coefficient in Eq. (4) was checked against the standard effective-Lagrangian coefficient, not re-derived from the fourth-order vacuum polarization integral. Eq. (60)'s physical applicability to the soliton is not established in the paper and was not modeled here. No author LaTeX source was available; exact typography (especially the radical in Eq. (9) and the label in Eq. (52)) was taken from the PDF image.
