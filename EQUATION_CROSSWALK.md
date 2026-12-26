# Equation Crosswalk — *Relativistic Soliton Mechanics* (all 256 numbered equations)

**Artifact:** Korobochka, *Relativistic Soliton Mechanics*, Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104 pp., 31 Dec 2025.
**Audit date:** 2026-12-24. **Scope:** every numbered equation (1)–(256), parsed mechanically from the equation tables in audits 09–12.
**Verification:** **256/256 equations present exactly once** (1–67: 67; 68–135: 68; 136–198: 63; 199–256: 58; no missing or duplicate rows). Page numbers are printed pages (= PDF pages).

**Status key (normalized from the four source audits):**
- **Correct** — standard identity or algebraically correct as printed (including "Correct (formal)", "Correct (assumed)", and "OK").
- **Qualified** — algebraically correct but carries a documented caveat, heuristic status, terminology issue, or ambiguity (raw "OK*" in audit 12; raw "NOTE" in audit 11).
- **Duplicate** — algebraically correct duplicate of another equation (audit 10).
- **Conditional** — correct only under an unstated approximation/convention, or a definition/ansatz rather than a derived result.
- **Typo / Error / Undefined / Contradicted** — direct defects or conflicts.
- **Inherited** — follows algebraically from a defective prior equation (audit 11).
- **Fit** — numerical fit, not a prediction (audit 12).

> **Caveat on classification:** the Status and Severity columns reproduce each source audit's **initial-audit classification** (audit 09–12). Later audits (especially 21-SYM and 22-RC) independently confirm many rows and add a few minor defects (e.g., Eq. 102 via 21-SYM-08, Eq. 136 via 21-SYM-17). Where later work qualifies an "initial" classification, the cross-reference table below records it. Severity "—" means no issue assigned.

## Status tally (normalized)

| Normalized status | 09 (1–67) | 10 (68–135) | 11 (136–198) | 12 (199–256) | Total |
|---|---|---|---|---|---|
| Correct | 48 | 48 | 39 | 35 | 170 |
| Qualified | 0 | 0 | 4 | 12 | 16 |
| Duplicate | 0 | 2 | 0 | 0 | 2 |
| Conditional | 10 | 5 | 0 | 3 | 18 |
| Typo | 2 | 3 | 0 | 0 | 5 |
| Error | 1 | 4 | 7 | 4 | 16 |
| Inherited | 0 | 0 | 12 | 3 | 15 |
| Undefined | 1 | 2 | 0 | 0 | 3 |
| Contradicted | 5 | 4 | 1 | 0 | 10 |
| Fit | 0 | 0 | 0 | 1 | 1 |
| **Total** | 67 | 68 | 63 | 58 | 256 |

## Severity tally (as classified in audits 09–12)

| Severity | Equations |
|---|---|
| High | 26 |
| Medium | 20 |
| Low | 37 |
| — | 173 |

## Known-defect cross-reference (selected; not exhaustive)

| Eq. / range | Finding IDs | Defect / cross-reference |
|---|---|---|
| 9, 247 | 21-SYM-04; 01 F-19; 03 F-12; A-18/A-29 | `E=(√mc)²` / `(√mc)·(√mc)` is `mc` (momentum) as typeset, not `mc²`; `(√m c)²` intended. |
| 10, 13 | A-07; 01 F-05 | Linear-medium stress/Poynting used for a theory requiring nonlinear/nonlocal EM; source term dropped from Poynting theorem. |
| 23 vs 51 | A-08; 01 F-06; 21-SYM-05 | Rest-frame local `k^μ=(ω0/c,0,ky,kz)` incompatible with `ω²=c²k²+ω0²` unless transverse components vanish; local/aggregate vectors conflated. |
| 33 | A-06; 01 F-04 | Charge density `ρq=qT00/∫T00` conflicts with exact Coulomb flux at `λ̄C`; Coulomb tail carries ~1.864 keV (~0.365% m_ec²) outside `λ̄C`. |
| 35 | 09-EQ-02; A-11; 01 F-08 | `S=χθ` omits arbitrary `θ0` from Eq. (34); action sign conflicts with Eq. (70). |
| 37 (+33) | A-05; 01 F-02/F-03 | `ψ=√ρ e^{iθ}` is an ansatz; `ψ,ρ,θ` not Lorentz-invariant as claimed. |
| 57 | 09-EQ-04; 21-SYM-07 | Inverse Fourier transform lacks `(2π)^{-2}`; transform pair inconsistent. |
| 60 | 09-EQ-05; 21-SYM-20 | `β` and `L` (Woinowsky–Krieger term) undefined/un-dimensioned. |
| 63, 65–67 | 21-SYM-19; A-16; 01 F-15/F-19 | Variable-phase-velocity `□` undefined; 1D `∂x²` promoted to 3+1D without justification. |
| 70 | A-11; 01 F-08 | Covariant action sign conflicts with the positive `S=mc²∫dτ` in Eq. (35). |
| 84 | 10-EQ-01; 21-SYM-19 | Free-index mismatch: `□A^μ−∂^ν(∂_μA^μ)` should use consistent `ν`/`μ`. |
| 100, 112–115, 168–169, 190 | A-19/A-21; 02 F-02/F-07; 10-EQ-04; 11-EQ-05; 21-SYM-03; W4-PAPER-07 | Covariant `A²` sign and Noether-current sign wrong; errors cancel for `g2` in Eq. (115), but `g3` sign flips; spatial (179)/(191) carry opposite sign. Wave 4: the Eq. (115) “linearly independent” step does not force `g3=0` without further assumptions. |
| 102 | 21-SYM-08 | Middle expression duplicates `F^{μν}` where `F^{νμ}` is required; final zero correct by antisymmetry. |
| 120 | 10-EQ-03 | Free `ν` on both sides; unindexed `λ`; division by potentially zero `A^ν,ρ`. |
| 136 | 21-SYM-17 | `O(v²)` term uses total `E` instead of `E0`; Eq. (137) unaffected to leading order. |
| 139 | 11-EQ-01; 21-SYM-18 | Spatial component of `D^μ` printed `+∇`, inconsistent with `∂^μ` spatial `−∇` and Eq. (140). |
| 147 (+148, 150–156, 159, 195–197) | A-20; 02 F-03; 11-EQ-04; 21-SYM-01 | `−(ω0−g1φ/2)²` should be `−(ω0+g1φ/2)²`; flips potential sign in final Schrödinger equation; propagates down hydrogen chain. |
| 162 | 11-EQ-02 | Differentiating a frequency-density `Bν` is paired with the wavelength Wien law `λpeak=b/T`; frequency and wavelength peaks conflated. |
| 164 | W4-PAPER-02 | Text invokes a 3D cube but Eq. (164) is the 1D string mode formula `n c/(2L)`, not the 3D cavity spectrum. |
| 202 | 12-EQ-06; W4-PAPER-04 | `ρ(ω)` vs `ρ(E)` conversion missing; the p. 75 “arbitrary V” objection is invalid because V cancels between `\lvert M\rvert²` and `ρ(E)`. |
| 254 | 12 row 254; B-17; 03 F-10; 05 F1–F3; W4-COR-04 | Under-specified/circular fit; the log's “8” is Kelvin/Neumann thin-ring geometry; prefactor `8π=2πγ²` depends on fitted γ=2 (rejected p. 97). |
| 173 | A-30; 08 A-06; 03 F-05 | Room-temperature step drops positive `Aν\|ψ\|²` density via "decoherence"; random phases do not null `\|ψ\|²`. |
| 185 | 11-EQ-08; 21-SYM-16 | Boundary at `z=0` but solution decays in `x`; should be `e^{-z/λL}` (or boundary in `x`). |
| 198 | A-35; 03 F-08; 11-EQ-06; 21-SYM-11; 16-GAP-17 | Formula evaluates to `R∞`, not `R_H`; reduced mass omitted. One equation for two unknowns; "fixing `g1=2e/ħ`" is circular and yields `χ=1.0005446ħ` if true `R_H` used. |
| 200, 202 | 12-EQ-06 | `Γ` called probability despite rate; `ρ(ω)` vs `ρ(Ef)=ρ(ω)/ħ` conversion missing. |
| 207–209 | 12-EQ-02; 12-EQ-03; 16-GAP-13 | Lowercase normalized `j^μ` called physical 4-current; `qχ/m` factor from Eq. (48) missing; decomposition omits `∂a_i` unless mixing constants. |
| 213, 214, 216, 217 | 12-EQ-01; 21-SYM-15; 16-GAP-14 | `S^μ` lacks `1/c` in time component; propagates to current; Eq. (217) prose conflates amplitude and phase wavevectors. |
| 223 | 12-EQ-05; 21-SYM-15 | Product-to-sum identity omits factor `1/2` and phase `ζ`; final frequency/wavevector unaffected. |
| 229 | 12-EQ-08 | Cites Eq. (223) where Eq. (222) is meant. |
| 234 | A-31; 03 F-02; 21-SYM-02 | Compton wavelength shift missing `2π`; `χ/(mc)` is reduced Compton wavelength; correct `2πχ/(mc)=h/(mc)`. |
| 235 | 12-EQ-07; 16-GAP-16 | Formula correct but claimed pole at `ωγ=ω0` does not exist; denominator `≥1`. |
| 247 | 21-SYM-04; 03 F-12 | `E=(√mc)²` typo; product is `mc`. |
| 254–256 | A-38; B-17; 03 F-10; 05 F1–F3; 16-GAP-17; 21-SYM-21 | Toy ring: Eq. (255) fits `γ=2` then paper rejects it p. 97; `γ=1/(2π)` gives no real root; `α` inserted via `R/a=1/α`; sensitivity claim false. |

**Additional cross-references:** audit 11 contains only two new IDs (`11-EQ-01`, `11-EQ-02`); its `11-EQ-04`–`11-EQ-08` are confirmations of first-wave findings and are listed in [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) Part 3. `11-EQ-03` is unassigned (no such heading exists in audit 11). Audit 12's eight new IDs (`12-EQ-01`–`12-EQ-08`) are all in §11.4.6–§11.7.8; Appendix C rows 239–256 are mostly standard algebra with the rejected toy-ring model. Audit 21 adds two unique new minor IDs (`21-SYM-08` Eq. 102; `21-SYM-17` Eq. 136) and confirms the rest in Part 3.

## Complete table — equations 1–256

| Eq. | Page | Status | Severity | Concise assessment / evidence | Source file |
|---|---|---|---|---|---|
| 1 | 6 | Correct | — | Standard Planck relation; \(f\) and \(\omega\) distinguished by \(2\pi\). | [09](audits/09-equations-001-067.md) |
| 2 | 6 | Correct | — | Standard de Broglie relation. | [09](audits/09-equations-001-067.md) |
| 3 | 7 | Correct | — | Standard time-dependent Schrödinger equation; quoted as known axiom, not derived here. | [09](audits/09-equations-001-067.md) |
| 4 | 18 | Correct | — | Standard Euler–Heisenberg weak-field Lagrangian. [DERIVED] Coefficient converts to \(2\alpha^2\varepsilon_0^2\hbar^3/(45m^4c^5)\) using \(E_c=m^2c^3/(e\hbar)\); numerical ratio 1.0000. | [09](audits/09-equations-001-067.md) |
| 5 | 18 | Correct | — | [DERIVED] With \(E_c=m^2c^3/(e\hbar)\), \(\bar\lambda_c=\hbar/(mc)\); numerically \(eE_c\bar\lambda_c=8.1871\times10^{-14}\,\mathrm J=m_ec^2\). | [09](audits/09-equations-001-067.md) |
| 6 | 20 | Correct | — | Standard Gauss flux for electron charge \(q=-\lvert e\rvert\). Its compatibility with \(\rho\propto T^{00}\) is separately defective (known F-04). | [09](audits/09-equations-001-067.md) |
| 7 | 20 | Correct | — | Standard Coulomb far field. | [09](audits/09-equations-001-067.md) |
| 8 | 20 | Conditional | Low | New EQ-01. This is the nonrelativistic Newtonian form; a Lorentz-covariant treatment requires \(\dot{\mathbf p}=q(\mathbf E+\mathbf v\times\mathbf B)\), \(\mathbf p=\gamma m\mathbf v\) (or four-force). Used only qualitatively here. | [09](audits/09-equations-001-067.md) |
| 9 | 21 | Typo | Low | Known F-19. Radical literally covers \(mc\), giving \(mc\) (dimensions of momentum), not \(mc^2\). Intended \((\sqrt m\,c)^2\). Motivational only; mass origin explicitly out of scope. | [09](audits/09-equations-001-067.md) |
| 10 | 21 | Contradicted | High | Known F-05. Standard linear-medium expressions, not the canonical stress tensor for the nonlinear Euler–Heisenberg/Born–Infeld Lagrangians invoked in §5.3; \(u\neq\frac12(\mathbf E\cdot\mathbf D+\mathbf B\cdot\mathbf H)\) in general. | [09](audits/09-equations-001-067.md) |
| 11 | 21 | Correct | — | Definition of rest energy in the rest frame; inherits Eq. (10)'s nonlinear-density limitation. | [09](audits/09-equations-001-067.md) |
| 12 | 21 | Correct | — | Component continuity equations; \(\partial_\mu T^{\mu0}=0\) is the \(\nu=0\) energy conservation law. | [09](audits/09-equations-001-067.md) |
| 13 | 21 | Contradicted | High | Known F-05. For the field alone the Poynting theorem is \(\partial_tu+\nabla\cdot\mathbf S=-\mathbf J\cdot\mathbf E\); the source term is dropped even though Eq. (49) later couples \(\rho_q\) as a Maxwell source. | [09](audits/09-equations-001-067.md) |
| 14 | 23 | Correct | — | Definition, not derivation. Known F-01/F-20; \(\chi\) is then boosted into \(E=\chi\omega\). | [09](audits/09-equations-001-067.md) |
| 15 | 23 | Conditional | Medium | Known F-10. For a Coulomb tail \(T^{00}\sim r^{-4}\), \(\int\lvert\mathbf x\rvert T^{00}d^3x\sim\int dr/r\) diverges logarithmically; regularization/support assumptions needed. | [09](audits/09-equations-001-067.md) |
| 16 | 23 | Correct | — | Correct differentiation of Eq. (15), assuming constant \(E\) and differentiable density; inherits Eq. (15)'s convergence issue. | [09](audits/09-equations-001-067.md) |
| 17 | 23 | Correct | — | [DERIVED] With \(\partial_\mu T^{\mu0}=0\), \(\partial_0=(1/c)\partial_t\); integration by parts gives \(c/E\int T^{j0}d^3x\), identified with \(T^{0j}\) by stress-tensor symmetry. | [09](audits/09-equations-001-067.md) |
| 18 | 23 | Correct | — | Standard relativistic relation \(\mathbf p=E\mathbf v/c^2\) for total energy. | [09](audits/09-equations-001-067.md) |
| 19 | 23 | Correct | — | Correct rest-frame four-momentum in this metric/normalization. (Known F-17 concerns the adjacent §6.2 text, not this equation.) | [09](audits/09-equations-001-067.md) |
| 20 | 24 | Correct | — | Standard boost of Eq. (19). | [09](audits/09-equations-001-067.md) |
| 21 | 24 | Correct | — | Standard energy transformation. | [09](audits/09-equations-001-067.md) |
| 22 | 24 | Correct | — | Standard longitudinal momentum; consistent with \(P^0=E/c\). | [09](audits/09-equations-001-067.md) |
| 23 | 24 | Contradicted | Medium | Known F-06/A-08; normalized Medium in W3. A local phase gradient in a nonlinear medium need not satisfy the free mass-shell; the real defect is the unproved local-to-aggregate identification and dropping \(k_y,k_z\) (Eq. 51 applies to coarse-grained \(K^\mu\)). | [09](audits/09-equations-001-067.md) |
| 24 | 24 | Correct | — | Standard inverse Lorentz transformation from lab to rest frame. | [09](audits/09-equations-001-067.md) |
| 25 | 24 | Correct | — | Correct substitution given \(k_x=0\) in the rest frame. | [09](audits/09-equations-001-067.md) |
| 26 | 24 | Correct | — | Correct wave four-vector after boost. | [09](audits/09-equations-001-067.md) |
| 27 | 24 | Correct | — | Correct boost of phase frequency (conceptual caveat known F-11: not a violation of time dilation). | [09](audits/09-equations-001-067.md) |
| 28 | 24 | Correct | — | Correct longitudinal wavenumber. | [09](audits/09-equations-001-067.md) |
| 29 | 24 | Correct | — | Algebraically correct identity from Eqs. (21) and (27); does not derive \(\chi\). Known F-01. | [09](audits/09-equations-001-067.md) |
| 30 | 25 | Correct | — | Same identity from Eqs. (22) and (28). | [09](audits/09-equations-001-067.md) |
| 31 | 25 | Conditional | Medium | Known F-01/A-02. Rearrangement of the above ratios; both \(E,\omega\) and \(p,k\) scale identically, so this is a kinematic identity for one mode, not a derivation of Planck/de Broglie or of \(\hbar\). | [09](audits/09-equations-001-067.md) |
| 32 | 27 | Correct | — | Standard source-free wave equation. Conceptual claim that it makes a preferred frame unnecessary is known F-12. | [09](audits/09-equations-001-067.md) |
| 33 | 29 | Contradicted | High | Known F-02/F-04/A-06. Density is a coarse-grained ansatz; Coulomb far field \(T^{00}\sim r^{-4}\) gives nonzero charge outside \(\bar\lambda_c\), inconsistent with exact flux Eq. (6). | [09](audits/09-equations-001-067.md) |
| 34 | 30 | Correct | — | At \(\mathbf x=0\), \(k_\mu x^\mu=\omega_0\tau\). Middle expression mixes general \(\mathbf x\) with the \(\mathbf x=0\) evaluation, but the result is correct. | [09](audits/09-equations-001-067.md) |
| 35 | 30 | Conditional | Low | New EQ-02. With Eq. (34), \(\chi\theta=E_0\tau+\chi\theta_0\); the equality requires \(\theta_0=0\) or \(S=\chi(\theta-\theta_0)\). Text later arbitrarily sets the global phase to zero. Also known F-08 sign conflict with Eq. (70). | [09](audits/09-equations-001-067.md) |
| 36 | 30 | Correct | — | Correct if \(S=\chi\theta\) (up to the same \(\theta_0\) convention). | [09](audits/09-equations-001-067.md) |
| 37 | 30 | Conditional | Medium | Known F-02/F-03. Explicit representation/ansatz; no soliton field equation is solved to produce it, and the claimed Lorentz invariance is false for \(T^{00}\). | [09](audits/09-equations-001-067.md) |
| 38 | 31 | Correct | — | Correct given Eq. (37). | [09](audits/09-equations-001-067.md) |
| 39 | 31 | Correct | — | Correct inversion; undefined where \(\rho=0\), acknowledged in text (known F-14). | [09](audits/09-equations-001-067.md) |
| 40 | 32 | Conditional | Medium | Known F-13. Correct if the phase is single-valued and the Hamilton–Jacobi relation holds; paper elsewhere stresses circulation/S¹ topology, so global gradient need not exist. | [09](audits/09-equations-001-067.md) |
| 41 | 32 | Correct | — | Correct from \(P^\mu=mu^\mu\) and Eq. (40) with \(P^\mu=(E/c,\mathbf p)\). | [09](audits/09-equations-001-067.md) |
| 42 | 32 | Correct | — | Correct definition; \(q=-\lvert e\rvert\) gives the electron sign. | [09](audits/09-equations-001-067.md) |
| 43 | 32 | Correct | — | Product rule on Eq. (37). | [09](audits/09-equations-001-067.md) |
| 44 | 32 | Correct | — | Complex conjugate of Eq. (43). | [09](audits/09-equations-001-067.md) |
| 45 | 32 | Correct | — | Direct multiplication; verified. | [09](audits/09-equations-001-067.md) |
| 46 | 32 | Correct | — | Direct multiplication; verified. | [09](audits/09-equations-001-067.md) |
| 47 | 32 | Correct | — | Substituting Eqs. (45)–(46) gives \(j^\mu=\rho\partial^\mu\theta\), matching Eq. (42). | [09](audits/09-equations-001-067.md) |
| 48 | 32 | Correct | — | Correct scaling of Eq. (47). | [09](audits/09-equations-001-067.md) |
| 49 | 32 | Correct | — | Standard Maxwell equation; sign consistent with \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\) and the paper's \(J^0=c\rho_q\). | [09](audits/09-equations-001-067.md) |
| 50 | 33 | Correct | — | Standard relativistic energy–momentum relation. | [09](audits/09-equations-001-067.md) |
| 51 | 33 | Correct | — | Algebraically correct from Eq. (50) with Eq. (31) and \(E_0=mc^2=\chi\omega_0\); conflicts with Eq. (23) as noted (known F-06). | [09](audits/09-equations-001-067.md) |
| 52 | 33 | Correct | — | Lorentz scalar contracting rest-frame and boosted four-wavevectors; \(i\) is an initial-frame label, not a summed spacetime index (notation is nonstandard). | [09](audits/09-equations-001-067.md) |
| 53 | 33 | Correct | — | [DERIVED] Binomial expansion; \(c^2/(2\omega_0)=\chi/(2m)\) using \(\omega_0=mc^2/\chi\). Verified numerically ratio 1.0. | [09](audits/09-equations-001-067.md) |
| 54 | 33 | Typo | Low | New EQ-03. Eq. (53) gives \(\omega_{\rm total}=\omega_0+\chi k^2/(2m)\); dropping the rest term silently reuses \(\omega\) for the envelope frequency. Define \(\Omega=\omega-\omega_0\). | [09](audits/09-equations-001-067.md) |
| 55 | 33 | Correct | — | Correct for the nonrelativistic envelope dispersion Eq. (54); inherits the \(\omega\) redefinition caveat of EQ-03. | [09](audits/09-equations-001-067.md) |
| 56 | 34 | Correct | — | Valid unnormalized forward transform under the stated \(e^{i(kx-\omega t)}\) convention. | [09](audits/09-equations-001-067.md) |
| 57 | 34 | Error | Low | New EQ-04. Not the inverse of Eq. (56): needs \((2\pi)^{-2}\). The missing normalization does not affect the derived PDEs, but the stated transform pair is incorrect. | [09](audits/09-equations-001-067.md) |
| 58 | 34 | Correct | — | Correct Fourier-space dispersion. | [09](audits/09-equations-001-067.md) |
| 59 | 34 | Correct | — | [DERIVED] With \(\partial_t\to-i\omega,\ \partial_x\to ik\), inverse of Eq. (58) is \(\eta_{tt}+\alpha\eta_{xxxx}=0\). | [09](audits/09-equations-001-067.md) |
| 60 | 34 | Conditional | Low | New EQ-05. Matches the standard Woinowsky–Krieger sign for positive tension parameter, but \(\beta\) and \(L\) are not defined or dimensioned in the text. | [09](audits/09-equations-001-067.md) |
| 61 | 34 | Correct | — | Fourier-space nonrelativistic dispersion. | [09](audits/09-equations-001-067.md) |
| 62 | 35 | Contradicted | Medium | Known F-08/A-11. Correct for \(\psi\propto e^{i(kx-\omega t)}\), but §8's \(\psi=\sqrt{\rho}e^{i\theta}\) with \(\theta=\omega t-kx\) has opposite time sign; \(i\partial_t\psi=-\omega\psi\) vs RHS \(+\omega\psi\). | [09](audits/09-equations-001-067.md) |
| 63 | 35 | Undefined | Medium | Known F-19. Operator \(\Box_{v_p(\mathbf x)}\) with position-dependent phase velocity is never defined; no equivalence proof to Schrödinger beyond assertion. | [09](audits/09-equations-001-067.md) |
| 64 | 35 | Correct | — | Fourier transform of Eq. (51). | [09](audits/09-equations-001-067.md) |
| 65 | 35 | Conditional | Medium | Known F-15/A-16. Correct 1D inverse transform under Eq. (56)'s convention, but written with \(\partial_x^2\) while §9 claims 3+1D; should be \(\nabla^2\). | [09](audits/09-equations-001-067.md) |
| 66 | 35 | Conditional | Medium | Known F-15. Algebraically correct rearrangement of Eq. (65) with \(\omega_0=mc^2/\chi\), but again 1D only. | [09](audits/09-equations-001-067.md) |
| 67 | 35 | Conditional | Medium | Known F-15/F-09. Correct 3+1 Klein–Gordon form after dividing Eq. (66) by \(c^2\), but the jump from 1D Eqs. (65)–(66) to \(\Box\) is unstated; also reverse-engineered from the assumed dispersion. | [09](audits/09-equations-001-067.md) |
| 68 | 37 | Correct | — | [OBSERVED] p. 37. Standard definition; consistent with (74). | [10](audits/10-equations-068-135.md) |
| 69 | 37 | Correct | — | [OBSERVED] p. 37; standard. | [10](audits/10-equations-068-135.md) |
| 70 | 38 | Contradicted | Low | [OBSERVED] p. 38. Standard sign for \(L=-mc^2\sqrt{1-v^2/c^2}\), but conflicts with the positive sign \(S=+mc^2\int d\tau=\chi\theta\) in (35). Cross-ref 01-F-08. | [10](audits/10-equations-068-135.md) |
| 71 | 38 | Correct | — | [OBSERVED] p. 38. | [10](audits/10-equations-068-135.md) |
| 72 | 38 | Correct | — | [OBSERVED] p. 38. From \(L\,dt=-\alpha c\,d\tau\), \(dt=\gamma d\tau\). | [10](audits/10-equations-068-135.md) |
| 73 | 38 | Correct | — | [OBSERVED] p. 38. SymPy series gives \(mv^2/2-mc^2+O(v^4)\) for \(\alpha=mc\). | [10](audits/10-equations-068-135.md) |
| 74 | 38 | Correct | — | [OBSERVED] p. 38. SymPy series confirms \(-mc^2+mv^2/2+O(v^4)\); standard. | [10](audits/10-equations-068-135.md) |
| 75 | 39 | Undefined | Low | [OBSERVED] p. 39. Text calls it "merely illustrative"; \(S_e[\psi_i]\) has no mathematical definition here. | [10](audits/10-equations-068-135.md) |
| 76 | 39 | Undefined | Low | [OBSERVED] p. 39. \(\oplus\) and the decomposition are not defined mathematically; used only as motivation. | [10](audits/10-equations-068-135.md) |
| 77 | 39 | Correct | — | [OBSERVED] p. 39. | [10](audits/10-equations-068-135.md) |
| 78 | 39 | Correct | — | [OBSERVED] p. 39. | [10](audits/10-equations-068-135.md) |
| 79 | 40 | Correct | — | [OBSERVED] p. 40. With \((+,-,-,-)\), variation gives \(\partial_\mu F^{\mu\nu}=\mu_0J^\nu\), matching (49). | [10](audits/10-equations-068-135.md) |
| 80 | 40 | Correct | Low | [OBSERVED] p. 40. [DERIVED] Symmetric massless Green function \(G_{\rm sym}=\frac{1}{4\pi}\delta(x^2)\) gives on-shell \(-\frac{\mu_0}{2}\int J G_{\rm sym}J=-\frac{\mu_0}{8\pi}\int J\delta J\); prefactor correct. Formal collision-point divergence; see EQ-05. | [10](audits/10-equations-068-135.md) |
| 81 | 40 | Correct | — | [OBSERVED] p. 40. Schematic discretization; diagonal \(i=j\) and measure weights are not specified (cf. EQ-05). | [10](audits/10-equations-068-135.md) |
| 82 | 41 | Correct | — | [OBSERVED] p. 41; duplicate of (95). | [10](audits/10-equations-068-135.md) |
| 83 | 41 | Correct | — | [OBSERVED] p. 41. | [10](audits/10-equations-068-135.md) |
| 84 | 41 | Typo | Low | [OBSERVED] p. 41. Free-index mismatch: first term free \(\mu\), second free \(\nu\). Correct: \(\Box A^\nu-\partial^\nu(\partial_\mu A^\mu)=0\). See EQ-01. | [10](audits/10-equations-068-135.md) |
| 85 | 41 | Correct | — | [OBSERVED] p. 41. | [10](audits/10-equations-068-135.md) |
| 86 | 41 | Correct | — | [OBSERVED] p. 41. Standard KG with \((+,-,-,-)\); but it is an input, then reverse-engineered into (88) (F-01). | [10](audits/10-equations-068-135.md) |
| 87 | 41 | Correct | — | [OBSERVED] p. 41; standard. | [10](audits/10-equations-068-135.md) |
| 88 | 42 | Correct | — | [OBSERVED] p. 42. Variation gives (86); real and standard. Derivation status: reverse-engineered from (86) (F-01). | [10](audits/10-equations-068-135.md) |
| 89 | 42 | Correct | — | [OBSERVED] p. 42. | [10](audits/10-equations-068-135.md) |
| 90 | 44 | Conditional | Low | [OBSERVED] p. 44; the text calls the procedure "mainly heuristic." The \(F\) shorthand mixes index heights and \(L\) is called "units of energy" while the counts are monomial order; see EQ-02 and F-05/F-11. | [10](audits/10-equations-068-135.md) |
| 91 | 44 | Correct | — | [OBSERVED] p. 44. | [10](audits/10-equations-068-135.md) |
| 92 | 46 | Correct | — | [OBSERVED] p. 46. | [10](audits/10-equations-068-135.md) |
| 93 | 46 | Correct | — | [OBSERVED] p. 46. | [10](audits/10-equations-068-135.md) |
| 94 | 47 | Correct | — | [OBSERVED] p. 47; [DERIVED] follows from (92)–(93). | [10](audits/10-equations-068-135.md) |
| 95 | 47 | Duplicate | — | [OBSERVED] p. 47. Correct. | [10](audits/10-equations-068-135.md) |
| 96 | 47 | Duplicate | — | [OBSERVED] p. 47. Correct. | [10](audits/10-equations-068-135.md) |
| 97 | 47 | Correct | — | [OBSERVED] p. 47. [DERIVED] First term is Hermitian for real \(A\); it equals \(-g_1A^\mu j_\mu\) with \(j^\mu\) of (47). | [10](audits/10-equations-068-135.md) |
| 98 | 47 | Correct | — | [OBSERVED] p. 47. | [10](audits/10-equations-068-135.md) |
| 99 | 47 | Correct | — | [OBSERVED] p. 47. [DERIVED] SymPy check in 1+1D: printed expression minus \(-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) simplifies to 0 exactly, not merely up to a total derivative. | [10](audits/10-equations-068-135.md) |
| 100 | 48 | Error | High | [OBSERVED] p. 48. [DERIVED] Variation of (97) gives \(-2g_2A^\nu\rho\), not \(+2g_2\); also missing \(1/\mu_0\) and \(\kappa\) in this schematic form (F-02; F-12). \(g_1\) and \(g_3\) signs are consistent with \(L_{\text{int}}\). | [10](audits/10-equations-068-135.md) |
| 101 | 48 | Correct | — | [OBSERVED] p. 48. | [10](audits/10-equations-068-135.md) |
| 102 | 48 | Typo | Low | [OBSERVED] p. 48. Final zero is correct by antisymmetry; middle term duplicates \(F^{\mu\nu}\) where \(F^{\nu\mu}\) is required; corrected by W3-MATH / `21-SYM-08`. | [10](audits/10-equations-068-135.md) |
| 103 | 48 | Contradicted | Medium | [OBSERVED] p. 48. As the divergence of printed (100) it is algebraically consistent; the correct sign from (97) is \(-2g_2\partial_\mu(A^\mu\rho)\). | [10](audits/10-equations-068-135.md) |
| 104 | 48 | Contradicted | Medium | [OBSERVED] p. 48. Inherits the \(g_2\) sign; the claim that (104) omits \(1/\mu_0\) is a W3 false positive (the missing \(\mu_0\kappa\) is in Eq. 100). | [10](audits/10-equations-068-135.md) |
| 105 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 106 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 107 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 108 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 109 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 110 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 111 | 49 | Correct | — | [OBSERVED] p. 49. | [10](audits/10-equations-068-135.md) |
| 112 | 50 | Error | High | [OBSERVED] p. 50. [DERIVED] \(\Pi^\mu=\partial^\mu\psi^*+\frac{i}{2}g_1A^\mu\psi^*\), \(\Pi^{*\mu}=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi\) give \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho\). SymPy confirms coefficient \(-g_1\)… | [10](audits/10-equations-068-135.md) |
| 113 | 50 | Error | Medium | [OBSERVED] p. 50. Algebra from printed (112) is correct, but corrected current gives \(g_1j^\mu-\frac{1}{2}g_1^2A^\mu\rho\). | [10](audits/10-equations-068-135.md) |
| 114 | 50 | Error | Medium | [OBSERVED] p. 50. With the corrected (112)/(113), this becomes \(g_1\partial_\mu j^\mu=+\frac{1}{2}g_1^2\partial_\mu(A^\mu\rho)\). | [10](audits/10-equations-068-135.md) |
| 115 | 50 | Contradicted | Low | [OBSERVED] p. 50. Follows from printed (103)+(114); with both sign corrections the coefficient of \(\partial_\nu(A^\nu\rho)\) is unchanged, but the \(g_3\Box\rho\) term changes sign. See EQ-04. Final \(g_2\) unaffected since \(g_3=0\). Wave 4 `W4-PAPER-07`: the “linearly independent operators” step does not by itself force \(g_3=0\); steady-state/compact-support and gauge assumptions are required. | [10](audits/10-equations-068-135.md); [33](audits/33-final-paper-gap-hunt.md) |
| 116 | 50 | Conditional | Low | [OBSERVED] p. 50. Valid conditional on \(g_3\neq0\) and \(A=0\); then \(g_3\Box\rho=0\). | [10](audits/10-equations-068-135.md) |
| 117 | 51 | Conditional | Low | [OBSERVED] p. 51. \(\Box\rho=0\) admits wave solutions; the conclusion uses a steady-state and zero-boundary assumption. As a physical choice, \(g_3=0\) is allowed. | [10](audits/10-equations-068-135.md) |
| 118 | 51 | Conditional | Low | [OBSERVED] p. 51. Conditional on (115) and \(g_3=0\). | [10](audits/10-equations-068-135.md) |
| 119 | 51 | Correct | — | [OBSERVED] p. 51. | [10](audits/10-equations-068-135.md) |
| 120 | 51 | Typo | Low | [OBSERVED] p. 51. Free \(\nu\) on both left terms, unindexed scalar \(\lambda\); division requires \(A^\nu\neq0\), \(\rho\neq0\). The argument needs only a component-wise relation or direct \(\partial_\nu(A^\nu\rho)=0\). See EQ-03. | [10](audits/10-equations-068-135.md) |
| 121 | 51 | Conditional | Low | [OBSERVED] p. 51. The coefficient follows if the \(A\cdot\partial\) condition is eliminated; the *reason* (gauge invariance) is a physical assumption (F-06). Final standard minimal coupling. | [10](audits/10-equations-068-135.md) |
| 122 | 52 | Correct | — | [OBSERVED] p. 52. | [10](audits/10-equations-068-135.md) |
| 123 | 52 | Correct | — | [OBSERVED] p. 52. With \(g_2=\frac14g_1^2\), \(g_3=0\); \(\kappa\) has been divided out. | [10](audits/10-equations-068-135.md) |
| 124 | 52 | Correct | — | [OBSERVED] p. 52. | [10](audits/10-equations-068-135.md) |
| 125 | 52 | Correct | — | [OBSERVED] p. 52. | [10](audits/10-equations-068-135.md) |
| 126 | 52 | Correct | — | [OBSERVED] p. 52. Two equal \(\frac{i}{2}g_1A^\mu\partial_\mu\psi\) terms combine to \(ig_1A^\mu\partial_\mu\psi\). | [10](audits/10-equations-068-135.md) |
| 127 | 52 | Correct | — | [OBSERVED] p. 52. [DERIVED] SymPy expansion of \(D_\mu D^\mu\psi\) with \(D^\mu=\partial^\mu-i\frac{g_1}{2}A^\mu\) equals this expression exactly. | [10](audits/10-equations-068-135.md) |
| 128 | 53 | Correct | — | [OBSERVED] p. 53. Algebra correct. Substitution is early relative to the experimental determination (presentation issue, F-12). | [10](audits/10-equations-068-135.md) |
| 129 | 53 | Correct | — | [OBSERVED] p. 53. | [10](audits/10-equations-068-135.md) |
| 130 | 53 | Correct | — | [OBSERVED] p. 53. Equals (128): the coefficient \(2qi/\hbar\) is split into \(iq/\hbar\) outside and \(iq/\hbar\) inside the bracket. | [10](audits/10-equations-068-135.md) |
| 131 | 53 | Correct | — | [OBSERVED] p. 53. | [10](audits/10-equations-068-135.md) |
| 132 | 53 | Correct | — | [OBSERVED] p. 53. Expand: first bracket begins with \(\partial^2\psi\), second supplies \(-iq A\cdot\partial\psi/\hbar-q^2A^2\psi/\hbar^2\). | [10](audits/10-equations-068-135.md) |
| 133 | 53 | Correct | — | [OBSERVED] p. 53; \(D^\mu=\partial^\mu-\frac{iq}{\hbar}A^\mu\). | [10](audits/10-equations-068-135.md) |
| 134 | 53 | Correct | — | [OBSERVED] p. 53. Algebraically standard minimal coupling; its \(D\) sign gives \(V=-q\phi\) in the nonrel limit, opposite to (155) (F-03). | [10](audits/10-equations-068-135.md) |
| 135 | 53 | Correct | — | [OBSERVED] p. 53. Equals (134)'s definition when \(g_1/2=q/\hbar\). | [10](audits/10-equations-068-135.md) |
| 136 | 54 | Correct | — | [DERIVED] \(\gamma\approx1+\frac12v^2/c^2\); last term uses \(E\approx mc^2\) only to leading order. | [11](audits/11-equations-136-198.md) |
| 137 | 54 | Correct | — | [DERIVED] follows from (136) with \(mc^2=\chi\omega_0\). | [11](audits/11-equations-136-198.md) |
| 138 | 54 | Correct | — | [OBSERVED] exact ansatz; time-dependent \(\Psi\) means no loss of generality. | [11](audits/11-equations-136-198.md) |
| 139 | 54 | Error | Low | [OBSERVED] printed spatial component \(+\nabla\). With the stated \(\partial_\mu=(\frac1c\partial_t,\nabla)\), \(\partial^\mu\) spatial is \(-\nabla\); (140) requires \(-\nabla\). Sign typo. | [11](audits/11-equations-136-198.md) |
| 140 | 54 | Correct | — | [DERIVED] correct contraction with \(D_\mu\) spatial \(+\nabla\), \(D^\mu\) spatial \(-\nabla\). | [11](audits/11-equations-136-198.md) |
| 141 | 54 | Correct | — | [DERIVED] from (134)–(135), (140); factors correct. | [11](audits/11-equations-136-198.md) |
| 142 | 55 | Correct | — | [DERIVED] direct substitution; static \(\phi\). | [11](audits/11-equations-136-198.md) |
| 143 | 55 | Correct | — | [DERIVED] phases cancel in \(\nabla^2\) and mass terms. | [11](audits/11-equations-136-198.md) |
| 144 | 55 | Correct | — | [DERIVED] \((a-b)^2=a^2-2ab+b^2\) with \(a=\partial_t,\;b=ig_1\phi/2\). | [11](audits/11-equations-136-198.md) |
| 145 | 55 | Correct | — | [DERIVED] product rule; correct. | [11](audits/11-equations-136-198.md) |
| 146 | 55 | Correct | — | [DERIVED] correct. | [11](audits/11-equations-136-198.md) |
| 147 | 55 | Error | High | [DERIVED] exact coefficient is \(-(\omega_0+g_1\phi/2)^2\), not \(-(\omega_0-g_1\phi/2)^2\). SymPy difference: \(-2g_1\omega_0\phi\). | [11](audits/11-equations-136-198.md) |
| 148 | 55 | Inherited | High | [DERIVED] algebra follows from printed (147); correct \(1/c^2\) present. Corrected (147) gives \(+\) sign under the same expansion. | [11](audits/11-equations-136-198.md) |
| 149 | 55 | Correct | — | [DERIVED] algebra and dimensions correct. | [11](audits/11-equations-136-198.md) |
| 150 | 55 | Inherited | High | [DERIVED] consistent with printed (147); the \(+\omega_0g_1\phi\) sign is the downstream consequence of the (147) sign error. | [11](audits/11-equations-136-198.md) |
| 151 | 55 | Inherited | High | [DERIVED] prefactor verified: \(\frac{\chi}{2mc^2}=\frac{1}{2\omega_0}\) using \(mc^2=\chi\omega_0\). Algebra correct. | [11](audits/11-equations-136-198.md) |
| 152 | 56 | Inherited | High | [DERIVED] retained terms correct; \(\mathcal O\) notation is relative order, not an additive term of the same units. Potential sign inherits (147). | [11](audits/11-equations-136-198.md) |
| 153 | 56 | Inherited | High | [DERIVED] divide (152) through; correct algebra from printed chain. | [11](audits/11-equations-136-198.md) |
| 154 | 56 | Inherited | High | [DERIVED] multiplication correct; sign of \(\phi\) term inherits (147). | [11](audits/11-equations-136-198.md) |
| 155 | 56 | Inherited | High | [DERIVED] algebra with \(\chi=\hbar\), \(g_1=2q/\chi\), \(V=q\phi\) is correct given (147), but is sign-inconsistent with the stated \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) (F-03). | [11](audits/11-equations-136-198.md) |
| 156 | 56 | Inherited | High | [DERIVED] rearrangement of (154); correct factors; potential sign inherits. | [11](audits/11-equations-136-198.md) |
| 157 | 56 | Correct | — | [DERIVED] equals the source-free part of (156); correct. | [11](audits/11-equations-136-198.md) |
| 158 | 56 | Correct | — | [DERIVED] definition follows from (156) with no source; correct. | [11](audits/11-equations-136-198.md) |
| 159 | 56 | Inherited | High | [DERIVED] algebra from (156); sign of \(\phi\) term inherits (147). | [11](audits/11-equations-136-198.md) |
| 160 | 59 | Correct | — | [DERIVED] for a harmonic mode, \(I=\frac1{2\pi}\oint p\,dq=E/\omega\); correct. | [11](audits/11-equations-136-198.md) |
| 161 | 59 | Correct | — | [DERIVED] Wien's law for spectral density per ordinary frequency; correct. | [11](audits/11-equations-136-198.md) |
| 162 | 59 | Qualified | Low | [DERIVED] Eq. (162) itself is the standard Wien displacement law; the defect is the preceding sentence differentiating \(B(\nu,T)\) w.r.t. \(\nu\) as if it established the wavelength formula. Partial validation W3; normalized Minor. | [11](audits/11-equations-136-198.md) |
| 163 | 59 | Qualified | Low | [OBSERVED] dimensionally valid (\(\nu\) frequency, \(b'\) action-like), but the text gives no derivation from equipartition; audit 03 already flags. | [11](audits/11-equations-136-198.md) |
| 164 | 59 | Correct | — | [DERIVED] nodes at both walls; correct for the 1D string formula printed. Wave 4 `W4-PAPER-02`: the text invokes a 3D cube but Eq. (164) is the 1D string spectrum \(n c/(2L)\), not the 3D cavity spectrum \(\sqrt{n_x^2+n_y^2+n_z^2}\); Eq. (166) mode density does not follow from it alone. | [11](audits/11-equations-136-198.md); [33](audits/33-final-paper-gap-hunt.md) |
| 165 | 60 | Correct | — | [DERIVED] definition; consistent with (164). | [11](audits/11-equations-136-198.md) |
| 166 | 60 | Correct | — | [DERIVED] standard spectral energy density per unit frequency; correct coefficient for \(u_\nu\) (not spectral radiance \(B_\nu=2h\nu^3/c^2\)). Derivation absent (known). | [11](audits/11-equations-136-198.md) |
| 167 | 60 | Correct | — | [OBSERVED] correct. | [11](audits/11-equations-136-198.md) |
| 168 | 61 | Error | High | [DERIVED] variation of \(L=-F^2/(4\mu_0)+g_2A^2\rho\) gives the opposite sign for the \(A^2\) term: RHS \(=- (\kappa/2)g_1^2A^\nu\rho\) (for \(g_2=g_1^2/4\)). | [11](audits/11-equations-136-198.md) |
| 169 | 61 | Error | High | [DERIVED] inherits the plus sign of (168); static scalar-sector check requires \(-\kappa\mu_0g_1^2\phi\lvert\psi\rvert^2/2\) for screening. | [11](audits/11-equations-136-198.md) |
| 170 | 61 | Correct | — | [OBSERVED] standard. | [11](audits/11-equations-136-198.md) |
| 171 | 61 | Correct | — | [DERIVED] \(J_t^0=c\rho_t\); correct. | [11](audits/11-equations-136-198.md) |
| 172 | 62 | Correct | — | [DERIVED] definition; the text's average symbol matches. | [11](audits/11-equations-136-198.md) |
| 173 | 62 | Contradicted | High | [DERIVED] second equality drops \(N\kappa\mu_0(g_1^2/2)\phi\,\mathbb E[\psi^*\psi]\), positive-definite for \(\phi\ne0\); random phases/decoherence do not null \(\lvert\psi\rvert^2\); A-30; corrected W3. | [11](audits/11-equations-136-198.md) |
| 174 | 62 | Correct | — | [DERIVED] from (170)/(171) and (173); correct. | [11](audits/11-equations-136-198.md) |
| 175 | 62 | Correct | — | [DERIVED] \(\varepsilon_0\mu_0=1/c^2\), so the two expressions agree; correct. | [11](audits/11-equations-136-198.md) |
| 176 | 63 | Correct | — | [OBSERVED] standard. | [11](audits/11-equations-136-198.md) |
| 177 | 63 | Correct | — | [OBSERVED] standard Meissner context. | [11](audits/11-equations-136-198.md) |
| 178 | 64 | Correct | — | [DERIVED] standard with the paper's \((+,-,-,-)\) conventions; correct. | [11](audits/11-equations-136-198.md) |
| 179 | 64 | Correct | — | [DERIVED] follows from (168) with spatial \(A^i=-A\) (their stated convention); matches the physically correct London minus sign. | [11](audits/11-equations-136-198.md) |
| 180 | 64 | Correct | — | [DERIVED] \(\nabla\times\nabla\times\mathbf B=\nabla(\nabla\cdot\mathbf B)-\nabla^2\mathbf B\); correct. | [11](audits/11-equations-136-198.md) |
| 181 | 65 | Correct | — | [DERIVED] requires constant \(\rho_t\), which the text asserts; if \(\rho_t\) varied there would be a \(\nabla\rho_t\times\nabla\theta\) term. | [11](audits/11-equations-136-198.md) |
| 182 | 65 | Correct | — | [DERIVED] sign from (180) with \(\nabla\times\mathbf j=0\); correct. | [11](audits/11-equations-136-198.md) |
| 183 | 65 | Correct | — | [DERIVED] constant \(\rho_t\), \(\mathbf B=\nabla\times\mathbf A\); correct. | [11](audits/11-equations-136-198.md) |
| 184 | 65 | Correct | — | [DERIVED] standard coefficient; correct. | [11](audits/11-equations-136-198.md) |
| 185 | 65 | Error | Low | [OBSERVED] text says boundary at \(z=0\) but solution uses \(x\); should be \(e^{-z/\lambda_L}\) (or boundary \(x=0\)). | [11](audits/11-equations-136-198.md) |
| 186 | 65 | Correct | — | [DERIVED] divide (184) by constant \(\rho_t\); correct. | [11](audits/11-equations-136-198.md) |
| 187 | 65 | Correct | — | [DERIVED] standard; see EQ-07 for carrier normalization ambiguity. | [11](audits/11-equations-136-198.md) |
| 188 | 65 | Qualified | Low | [DERIVED] algebra correct with \(\rho_t=n_s\), explicitly stated in text. Pair/electron normalization ambiguity if Cooper pairs used (EQ-07). | [11](audits/11-equations-136-198.md) |
| 189 | 65 | Correct | — | [DERIVED] from (175) and (188); exact algebra. | [11](audits/11-equations-136-198.md) |
| 190 | 66 | Error | High | [DERIVED] \(J^\nu=\kappa g_1j^\nu\) and \((\kappa/2)g_1^2=q^2/m\); but the \(A^\nu\) sign inherits (168): should be \(-q^2\rho A^\nu/m\). | [11](audits/11-equations-136-198.md) |
| 191 | 66 | Correct | — | [DERIVED] substituting (189) into (179); correct. | [11](audits/11-equations-136-198.md) |
| 192 | 66 | Qualified | Low | [DERIVED] follows from (191) with \(\mathbf j=\rho\nabla\theta\), \(\rho=n_s\); carrier normalization ambiguity remains. | [11](audits/11-equations-136-198.md) |
| 193 | 66 | Correct | — | [DERIVED] \(\nabla\theta=0\); correct. | [11](audits/11-equations-136-198.md) |
| 194 | 69 | Correct | — | [DERIVED] standard for \(n<m\); correct. \(R_H\) value requires reduced mass, noted later. | [11](audits/11-equations-136-198.md) |
| 195 | 71 | Inherited | High | [DERIVED] identical to (156); potential sign inherits (147). | [11](audits/11-equations-136-198.md) |
| 196 | 71 | Inherited | High | [DERIVED] \(\partial_t\to-i\omega\) gives \(\chi\omega\bar\Psi\); sign convention consistent; potential inherits. | [11](audits/11-equations-136-198.md) |
| 197 | 71 | Inherited | High | [DERIVED] \(E=\chi\omega\); correct algebra; potential inherits. | [11](audits/11-equations-136-198.md) |
| 198 | 71 | Error | Medium | [DERIVED] with \(g_1=2e/\hbar,\chi=\hbar\) this equals \(R_\infty=1.09737316\times10^7\,\mathrm{m^{-1}}\), not \(R_H=1.09677584\times10^7\,\mathrm{m^{-1}}\). Missing reduced-mass factor \(m_r/m_e=1/(1+m_e/m_p)\). | [11](audits/11-equations-136-198.md) |
| 199 | 74 | Correct | — | [OBSERVED] p. 74. Signed definition: for emission \(E_f<E_i\), \(\delta\omega<0\); emitted frequency is \(\lvert\delta\omega\rvert\). No algebra defect. | [12](audits/12-equations-199-299.md) |
| 200 | 75 | Qualified | Low | [OBSERVED] p. 75. Factor \(2\pi/\hbar\) correct; \(\Gamma\) is a transition rate, not a dimensionless probability. Eq. (202) is a \(\rho(\omega)\), not the \(\rho(E_f)\) needed here without \(1/\hbar\); see EQ-06. | [12](audits/12-equations-199-299.md) |
| 201 | 75 | Correct | — | [OBSERVED] p. 75. Valid for an orthonormal eigenbasis; degenerate states may be chosen orthogonal. | [12](audits/12-equations-199-299.md) |
| 202 | 75 | Qualified | Low | [OBSERVED] p. 75. \(2\cdot \frac{V}{(2\pi)^3}4\pi k^2dk=V\omega^2d\omega/(\pi^2c^3)\); correct as density per angular frequency. As an energy density, \(\rho(E)=\rho(\omega)/\hbar\); conversion not printed (EQ-06). Wave 4 `W4-PAPER-04`: the p. 75 objection to “arbitrary \(V\)” is invalid; \(V\) cancels between \(\lvert M\rvert^2\propto V^{-1}\) and \(\rho(E)\propto V\). | [12](audits/12-equations-199-299.md); [33](audits/33-final-paper-gap-hunt.md) |
| 203 | 77 | Correct | — | [OBSERVED] p. 77. Standard nonrelativistic unpolarized Thomson formula; assumes pointlike free electron and \(\hbar\omega\ll m_ec^2\). | [12](audits/12-equations-199-299.md) |
| 204 | 80 | Correct | — | [OBSERVED] p. 80. Phase \(\phi_i=-\omega_0t\); density amplitude convention; no claimed exact solution during interaction. | [12](audits/12-equations-199-299.md) |
| 205 | 80 | Correct | — | [OBSERVED] p. 80. Phase \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\); lowest-order plane-wave form. | [12](audits/12-equations-199-299.md) |
| 206 | 80 | Correct | — | [OBSERVED] p. 80. Normalization stated in prose; orthogonality/overlap of the two states is not discussed. | [12](audits/12-equations-199-299.md) |
| 207 | 80 | Qualified | Low | [OBSERVED] p. 80. This is \(j^\mu\) of (47), whereas (48) defines \(J^\mu=(q\chi/m)j^\mu\); text calls it “the 4-current (and thus both charge density…)” while omitting \(q\chi/m\). See EQ-02. | [12](audits/12-equations-199-299.md) |
| 208 | 81 | Qualified | Low | [OBSERVED] p. 81. Exact if \(a_1,a_2\) are spacetime constants; if they vary, extra \(\partial^\mu a_i\) terms appear. Also inherits the \(j/J\) normalization caveat; see EQ-02/EQ-03. | [12](audits/12-equations-199-299.md) |
| 209 | 81 | Qualified | Low | [OBSERVED] p. 81. Correct for constant \(a_1,a_2\); derivative terms omitted otherwise (EQ-03). | [12](audits/12-equations-199-299.md) |
| 210 | 81 | Correct | — | [OBSERVED] p. 81. With \(\partial^\mu\psi=\psi[\partial^\mu\rho/(2\rho)+i\partial^\mu\phi]\), expansion is exact. | [12](audits/12-equations-199-299.md) |
| 211 | 81 | Correct | — | [OBSERVED] p. 81. Correct with the stated \(\phi_i,\phi_f\). | [12](audits/12-equations-199-299.md) |
| 212 | 81 | Correct | — | [OBSERVED] p. 81. Correct and dimensionally \(L^{-1}\) with \(\partial^\mu\). | [12](audits/12-equations-199-299.md) |
| 213 | 81 | Error | Medium | [OBSERVED] p. 81. Should be \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\): p. 80 defines \(K^\mu=(\omega/c,\mathbf k)\); \(\partial^\mu\phi_f+\partial^\mu\phi_i=-((\omega_0+\omega)/c,\mathbf k)\). Missing \(1/c\) makes time and space components dimensionally… | [12](audits/12-equations-199-299.md) |
| 214 | 81 | Inherited | Medium | [OBSERVED] p. 81. Algebra follows from (212)–(213); carries EQ-01’s missing \(1/c\) in the \(S^\mu\) term. | [12](audits/12-equations-199-299.md) |
| 215 | 81 | Correct | — | [OBSERVED] p. 81. Definition; requires \(a_1,a_2\) nonzero. | [12](audits/12-equations-199-299.md) |
| 216 | 81 | Inherited | Medium | [OBSERVED] p. 81. Sign and trigonometric structure check; inherits missing \(1/c\) in \(S^\mu\) (EQ-01) and constant-\(a_i\) assumption (EQ-03). | [12](audits/12-equations-199-299.md) |
| 217 | 81 | Inherited | Medium | [OBSERVED] p. 81. Amplitude vector should be \(((\omega_0+\omega)/(2c),\mathbf k/2)\) (EQ-01). The phase wavevector is full \(\mathbf k\), not \(\mathbf k/2\), despite prose p. 82; see EQ-04. | [12](audits/12-equations-199-299.md) |
| 218 | 82 | Correct | — | [OBSERVED] p. 82; with \(\Omega\equiv\omega-\omega_0\), exact arithmetic. | [12](audits/12-equations-199-299.md) |
| 219 | 82 | Correct | — | [OBSERVED] p. 82. Constant-amplitude plane wave; transversality \(\mathbf E_0\cdot\mathbf k_\gamma=0\) is implicit. | [12](audits/12-equations-199-299.md) |
| 220 | 82 | Correct | — | [OBSERVED] p. 82. Correct sign for field energy density \(u\) and Poynting vector \(\mathbf S\); \(-\mathbf E\cdot\mathbf J\) is work done by field on charges. | [12](audits/12-equations-199-299.md) |
| 221 | 82 | Correct | — | [OBSERVED] p. 82. Sign check: \(j_{if}\propto-\mathbf k\cos\); \(-\mathbf E\cdot\mathbf J\propto+(\mathbf E_0\cdot\mathbf k)\cos\cos\). Overall constant/substituted \(\rho\) absorbed in \(\propto\); correct. | [12](audits/12-equations-199-299.md) |
| 222 | 83 | Correct | — | [OBSERVED] p. 83. Correct once the down-shifted branch is selected; selection is an input, as the paper concedes (“except for the energetic justification of branch selection”). | [12](audits/12-equations-199-299.md) |
| 223 | 83 | Error | Low | [OBSERVED] p. 83. Exact identity has \(1/2\) and phase \(+\zeta\): \(\frac12\cos((\mathbf k_\gamma-\mathbf k)\cdot\mathbf x-(\omega_\gamma-\Omega)t+\zeta)+\frac12\cos((\mathbf k_\gamma+\mathbf k)\cdot\mathbf x-(\omega_\gamma+\Omega)t-\zeta)\). The omitted… | [12](audits/12-equations-199-299.md) |
| 224 | 83 | Correct | — | [OBSERVED] p. 83. Correct standard momentum matching for the difference branch. | [12](audits/12-equations-199-299.md) |
| 225 | 83 | Correct | — | [OBSERVED] p. 83. Correct for \(K^\mu=(\omega/c,\mathbf k)\). “Derived from Lorentz invariance alone” presupposes the rest-frame frequency/mass-shell identification and \(\chi=\hbar\); not an independent kinematic theorem. | [12](audits/12-equations-199-299.md) |
| 226 | 83 | Correct | — | [OBSERVED] p. 83. Correct in vacuum. Prose says “in a medium with speed \(c\)”; it should say vacuum (or medium with phase speed \(c\)), a wording slip only. | [12](audits/12-equations-199-299.md) |
| 227 | 83 | Correct | — | [OBSERVED] p. 83. Correct with \(\theta\) the angle between \(\mathbf k_\gamma\) and \(\mathbf k'_\gamma\). | [12](audits/12-equations-199-299.md) |
| 228 | 83 | Correct | — | [OBSERVED] p. 83. Correct; the \(c^2\) prefactor cancels all \(1/c^2\) terms. | [12](audits/12-equations-199-299.md) |
| 229 | 83 | Qualified | Low | [OBSERVED] p. 83. Algebra correct; text says “via (223)” but should say (222) (EQ-08). | [12](audits/12-equations-199-299.md) |
| 230 | 84 | Correct | — | [OBSERVED] p. 84. Correct after cancellation of \(c^2\). | [12](audits/12-equations-199-299.md) |
| 231 | 84 | Correct | — | [OBSERVED] p. 84. Expanding (230) and cancelling common terms gives this exactly. | [12](audits/12-equations-199-299.md) |
| 232 | 84 | Correct | — | [OBSERVED] p. 84. Divide (231) by \(\omega_\gamma\omega'_\gamma\omega_0\); correct. | [12](audits/12-equations-199-299.md) |
| 233 | 84 | Correct | — | [OBSERVED] p. 84. Multiply by \(2\pi c\) and use \(\lambda=2\pi c/\omega\); correct. | [12](audits/12-equations-199-299.md) |
| 234 | 84 | Error | High | [OBSERVED] p. 84. Substituting \(\omega_0=mc^2/\chi\) into (233) gives \(2\pi\chi/(mc)=h/(mc)\), not \(\chi/(mc)\). Short by \(2\pi\approx6.283\); independently confirmed (03-F-02). | [12](audits/12-equations-199-299.md) |
| 235 | 84 | Qualified | Low | [OBSERVED] p. 84. Formula correct. Accompanying claim of a “pole exactly at this frequency” is false: denominator \(\ge1\) for \(\omega_\gamma\ge0\), \(\theta\in[0,\pi]\); see EQ-07. | [12](audits/12-equations-199-299.md) |
| 236 | 84 | Correct | — | [OBSERVED] p. 84. Correct rearrangement; same form in \(f\) because \(2\pi\) cancels. | [12](audits/12-equations-199-299.md) |
| 237 | 85 | Qualified | Medium | [OBSERVED] p. 85. Values: 122.146, 128.245, 120.796; mean 123.729, sample SD 3.969. Reported mean/scatter approximately reproduced; the \(\pm3.9\) ignores stated \(\theta,f'\) errors (±10.6, ±6.5 EHz) and two rows are not independent (known 03-F-04). | [12](audits/12-equations-199-299.md) |
| 238 | 87 | Correct | — | [OBSERVED] p. 87. Correct with the unreduced Compton wavelength \(\lambda_C=h/(mc)=2\pi\bar\lambda_C\). Eq. (238) therefore confirms that Eq. (234) is the inconsistent step. | [12](audits/12-equations-199-299.md) |
| 239 | 94 | Correct | — | [OBSERVED] p. 94. With \(J^\mu=(c\rho,0)\) and \((+---)\), \(J_\mu J'^\mu=c^2\rho\rho'\); correct. | [12](audits/12-equations-199-299.md) |
| 240 | 94 | Qualified | Low | [OBSERVED] p. 94. Correct for a spherical shell with \(E=0\) inside \(r=a\) and \(E=e/(4\pi\epsilon_0r^2)\) outside; shell assumption is not stated explicitly (known caveat). | [12](audits/12-equations-199-299.md) |
| 241 | 94 | Correct | — | [OBSERVED] p. 94. Angular integral \(4\pi\), \(\int_a^\infty r^{-2}dr=1/a\); gives \(e^2/(8\pi\epsilon_0a)\). Numerically \(255.499\) keV at \(a=r_e\). | [12](audits/12-equations-199-299.md) |
| 242 | 94 | Qualified | Low | [OBSERVED] p. 94. Algebra correct; equality \(U_{\rm stress}=U_{\rm em}\) is the standard Poincaré-stress assumption for a shell, not derived from the unknown soliton dynamics. | [12](audits/12-equations-199-299.md) |
| 243 | 94 | Correct | — | [OBSERVED] p. 94. With \(mc^2=2U_{\rm em}\), correct; \(r_e=2.81794032\times10^{-15}\) m using CODATA inputs. | [12](audits/12-equations-199-299.md) |
| 244 | 94 | Correct | — | [OBSERVED] p. 94. Correct reduced wavelength; note Compton scattering directly measures \(\lambda_C=h/(mc)=2\pi\bar\lambda_C\), a factor \(2\pi\) distinction stated only by the bar notation. | [12](audits/12-equations-199-299.md) |
| 245 | 94 | Correct | — | [OBSERVED] p. 94. Ratio algebra exact: \(r_e/\bar\lambda_C=e^2/(4\pi\epsilon_0\hbar c)\); numerical value matches CODATA 2022 and our computation. | [12](audits/12-equations-199-299.md) |
| 246 | 95 | Qualified | Low | [OBSERVED] p. 95. Dimensions correct; \(\delta=7/4\) for Kelvin’s uniform-vorticity solid core. Other core models change \(\delta\) (e.g. hollow constant-volume 2; NLSE 1.615); formula is an analogy, not a derivation of the soliton. | [12](audits/12-equations-199-299.md) |
| 247 | 95 | Error | Low | [OBSERVED] p. 95. As printed, product is \(mc\), not \(mc^2\), and the argument is dimensionally inconsistent. Following text “extracted from \(\sqrt m\)” shows intent was \((\sqrt m\,c)\cdot(\sqrt m\,c)\). Known 03-F-12. | [12](audits/12-equations-199-299.md) |
| 248 | 95 | Correct | — | [OBSERVED] p. 95. Standard magnetostatic energy; no derivation of inductance here. | [12](audits/12-equations-199-299.md) |
| 249 | 96 | Correct | — | [OBSERVED] p. 96. Factor \(\mu_0/(8\pi)\) correct; dimensions energy. For a filament loop reduces to \(U=\frac12LI^2\) with \(L=\mu_0/(4\pi)\oint\oint d\mathbf l\cdot d\mathbf l'/r\). | [12](audits/12-equations-199-299.md) |
| 250 | 96 | Qualified | Low | [OBSERVED] p. 96. Factor and log form correct. \(\delta\) is current-profile dependent: \(2\) for surface/superconducting current, \(7/4\) for uniform DC current; the paper later imports the NLSE/vortex value \(1.615\) without deriving that analogy (known… | [12](audits/12-equations-199-299.md) |
| 251 | 96 | Correct | — | [OBSERVED] p. 96. Dimensions: \(\mu_0(I/c)^2R\) is kg; algebra exact. | [12](audits/12-equations-199-299.md) |
| 252 | 96 | Correct | — | [OBSERVED] p. 96. Dimensionally current; for charge \(e\) uniformly smeared on a circle moving at \(c\), \(\gamma=1/(2\pi)\). \(\gamma\) is then treated as free. | [12](audits/12-equations-199-299.md) |
| 253 | 96 | Conditional | High | [OBSERVED] p. 96. Inserts the measured \(\alpha\) into the core geometry: with \(\beta=\kappa=1\), \(a=\alpha\bar\lambda_C=r_e\) by (243)/(245). This is the first-wave circularity issue (00-F-19/05-F1), independently confirmed. | [12](audits/12-equations-199-299.md) |
| 254 | 96 | Conditional | High | [OBSERVED] p. 96. Algebra exact: prefactor \(2\pi\alpha\gamma^2/\beta\) follows from \(\mu_0e^2=4\pi\alpha\hbar/c\) and \(R=\beta\hbar/(mc)\). But \(\alpha\) appears in both prefactor and log because of (253); the model is under-specified/circular. Wave 4 `W4-COR-04`: the log's “8” is the Kelvin/Neumann thin-ring constant; the prefactor \(8\pi=2\pi\gamma^2\) at fitted \(\gamma=2\) (rejected p. 97); \(2\pi\gamma^2\ne 8\). | [12](audits/12-equations-199-299.md); [35](audits/35-final-numeric-validation.md); [37](audits/37-final-public-claim-audit.md) |
| 255 | 97 | Fit | Medium | [OBSERVED] p. 97. Exact value \(98.7564586\%\), which rounds to \(98.76\%\); printed 98.75% is a truncation. \(\gamma=2\) is chosen “an almost perfect fit” and is rejected two sentences later as impossible; not a prediction (03-F-10/05-F2). | [12](audits/12-equations-199-299.md) |
| 256 | 97 | Conditional | High | [OBSERVED] p. 97. Algebra exact; real branch domain \([-1/e,0)\) stated correctly. For physical \(\gamma=1/(2\pi)\), \(\delta=1.615\): argument \(-3.9489<-1/e\), so no real solution; for \(\gamma=2\): \(1/\alpha=134.946\), not 137.036. Sensitivity to… | [12](audits/12-equations-199-299.md) |

---

*Rows are sorted by equation number. The assessment text is condensed from the source audit's evidence/check column; see the linked source file for full quotations and derivations. This crosswalk does not replace the detailed reports.*
