# 21 — Independent Symbolic and Numerical Verification

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; DOI 10.5281/zenodo.18109461; 104-page PDF, 31 Dec 2025), plus public claims captured in `sources/cirnosad-claims.md` and the Bluesky mirror.
**Auditor:** SymbolicChecks
**Date:** 2026-12-24
**Scope:** Independent symbolic/algebraic and numerical verification of all recoverable formulas and numbers in the assigned list: Eq. (9)/(247), Eqs. (14)–(31), Eq. (23) vs. (51), Eqs. (53)–(55), (56)–(67), (68)–(151) (especially 100, 112, 114, 115, 147, 148–155), (166), (184)–(198), (203), (204)–(234), (239)–(256), Tables 1–2, Figures 3 and 6, public fine-structure claims and `8/e^7`, and readily checkable mirror numeric claims.
**Method:** Read the rendered PDF pages where typesetting could affect signs/factors; independently re-derived every checked expression; evaluated numbers with CODATA 2022 constants; used SymPy 1.14.0 in an ephemeral virtual environment (`/tmp/koro-venv`) and plain Python `math`/`mpmath`. All outputs below are from commands actually run in this pass. No repository gates/tests/linters/git commands were run, and no file other than this one was edited.

---

## Bottom line

- **No Critical findings.** The algebra is mostly standard and often correct: Eqs. (50)–(55), (56) (forward sign), (58)–(59), (64)–(67), (70)–(74), (92)–(94), (99), (123)–(135), (194)–(197), (203), (207)–(233), (235)–(236), (239)–(246), (248)–(254) check out as algebra, with conditions noted.
- **Hard errors that matter for the paper's claims:**
  1. **Eq. (147)** has an exact sign error in the \(\Psi\) coefficient; the correct coefficient is \(-(\omega_0+g_1\phi/2)^2\), not \(-(\omega_0-g_1\phi/2)^2\). This propagates to Eqs. (148), (150), (151), (152), and leaves the final Schrödinger potential sign inconsistent with the stated \(D_\mu\) convention and \(V=q\phi\) (SYM-01; confirms first-wave 02 F-03).
  2. **Eq. (234)** drops a factor \(2\pi\): \(\lambda'_\gamma-\lambda_\gamma=\chi/(mc)(1-\cos\theta)\) is the *reduced* Compton wavelength; the correct shift is \(2\pi\chi/(mc)=h/(mc)\). Eq. (233) and Eq. (238) use the correct standard relation, exposing the inconsistency (SYM-02; confirms 03 F-02).
  3. **Eqs. (100) and (112)** have sign errors: varying the printed \(L_{\rm int}\) gives \(-2g_2A^\nu\rho\) on the Maxwell RHS (not \(+2g_2\)), and the Noether current gives \(-g_1A^\mu\rho\) (not \(+g_1A^\mu\rho\)). The two errors cancel in the \(g_2=g_1^2/4\) condition of Eq. (115), but the corrected \(g_3\) term flips sign (SYM-03; confirms 02 F-02/F-07).
  4. **Eqs. (9) and (247)** are dimensionally wrong as typeset: \((\sqrt{mc})\cdot(\sqrt{mc})=mc\), a momentum, not an energy \(mc^2\). If the intended grouping was \((\sqrt m\,c)^2\), it is algebraically trivial and not a derivation (SYM-04; confirms 03 F-12 / 01 F-19).
  5. **Eq. (23) vs. Eq. (51)** is inconsistent whenever the rest-frame transverse components are nonzero: Eq. (23)'s \(k^\mu=(\omega_0/c,0,k_y,k_z)\) has invariant \(\omega_0^2/c^2-k_y^2-k_z^2\), not \(\omega_0^2/c^2\). The aggregate \(K_i^\mu=(\omega_0/c,0)\) of Eq. (52) is a different vector, never identified with the local one (SYM-05; confirms 01 F-06).
- **Numerical claims:** Eq. (255) evaluates to **98.7565%** (rounds to 98.76%; the paper's 98.75% is a truncation) and Eq. (256) gives **\(1/\alpha=134.9456\)** for \(\gamma=2,\delta=1.615\), i.e. \(\alpha=0.00741040\), **+1.549% above CODATA**. The public `1=8π α(ln(8/α)−1.615)` root is the same value; `8/e^7=0.0072950557244` is **−0.031475%** from CODATA \(\alpha\); the public "−3% to +7%" robustness claim is not reproduced by Eq. (256)/Eq. (254) over \(\delta=1.5\)–2 (actual root range **−1.048% to +11.480%**). Details in SYM-21 and the public-claims table.
- **Empirical tables:** Table 1 rows evaluate to \(122.146,\ 128.245,\ 120.796\) EHz, mean **123.729 EHz**, sample SD **3.969 EHz** (paper: \(123.7\pm3.9\)); the quoted \(\pm3.9\) is the scatter of three selected rows, not propagated uncertainty (the stated \(\theta=\pm5^\circ\) alone gives \(\pm10.7\) and \(\pm6.5\) EHz on rows 1–2). Table 2's \(f_0=123.559\) EHz is \(m_ec^2/h\) (equivalently \(m_ec^2/(2\pi\hbar)\)), computed from \(m_e\) and \(\hbar\), contradicting the claim that the extraction is independent of \(\hbar/m_e\) unless all frequencies are direct wavelength measurements (SYM-14; confirms 03 F-03/F-04).
- **Figures:** Fig. 3's vertical scale is off by about **\(9.3\times10^{17}\)** relative to the Planck spectral energy density in the stated kJ/m³·nm units, although the curve shapes and \(T^5\) peak scaling look qualitatively Planckian (SYM-12; confirms 03 F-12). Fig. 6's Balmer labels include **428 nm** and **557 nm**, neither of which is a Balmer transition, and **484 nm** is placed at \(n=5\) when \(n=5\) is 434.0 nm and \(n=4\) is 486.1 nm (SYM-13; confirms 03 F-08).

---

## Reproducibility

Environment created without touching the audit tree:

```sh
uv venv --quiet /tmp/koro-venv
uv pip install --python /tmp/koro-venv/bin/python --quiet sympy
/tmp/koro-venv/bin/python -c "import sympy; print(sympy.__version__)"
# 1.14.0
```

CODATA 2022 constants used in numerical checks (rounded to quoted digits): \(c=299792458\), \(h=6.62607015\times10^{-34}\), \(\hbar=1.054571817\times10^{-34}\), \(m_e=9.1093837139\times10^{-31}\), \(e=1.602176634\times10^{-19}\), \(\epsilon_0=8.8541878188\times10^{-12}\), \(\alpha=7.2973525643\times10^{-3}\). Where a number differs at the \(10^{-9}\) level from a CODATA entry, the cause is rounding of \(\epsilon_0\)/\(R_\infty\) inputs, not an algebra error.

### Key exact SymPy outputs

**Dimensions of Eq. (9)/(247)** (`M,L,T` dimensions):

```python
import sympy as sp
M,L,T=sp.symbols('M L T', positive=True)
E=M*L**2/T**2
rhs=(sp.sqrt(M*L/T))**2
print(E, rhs, sp.simplify(rhs/E))
# L**2*M/T**2  L*M/T  T/L
```

Literal \((\sqrt{mc})\cdot(\sqrt{mc})\) has dimensions \(M L/T\) (momentum); \(E/(mc)=c\). Correct grouping \((\sqrt m\,c)^2\) gives \(M L^2/T^2\).

**Boost and local-\(k\) norm**:

```python
g,v,c,w0,ky,kz=sp.symbols('gamma v c omega0 ky kz', positive=True)
E=g*sp.Symbol('E0'); p=g*sp.Symbol('E0')*v/c**2
print(sp.simplify(E/(g*w0)), sp.simplify(p/(g*w0*v/c**2)))  # E0/omega0, E0/omega0
print(sp.simplify((w0/c)**2-ky**2-kz**2 - w0**2/c**2))     # -ky**2-kz**2
```

**Eq. (147)**:

```python
import sympy as sp
w0,g1,phi=sp.symbols('omega0 g1 phi'); t=sp.symbols('t')
P=sp.Function('Psi')(t)
f=P*sp.exp(-sp.I*w0*t)
op=sp.diff(f,t,2)-sp.I*g1*phi*sp.diff(f,t)-g1**2*phi**2/4*f
r=sp.simplify(sp.expand(op/sp.exp(-sp.I*w0*t)))
print(sp.expand(r))
# d^2Psi/dt^2 - 2*I*w0*dPsi/dt - I*g1*phi*dPsi/dt
# - w0^2*Psi - g1*phi*w0*Psi - g1^2*phi^2*Psi/4
print(sp.expand(-(w0+g1*phi/2)**2), sp.expand(-(w0-g1*phi/2)**2))
# -g1**2*phi**2/4 - g1*omega0*phi - omega0**2
# -g1**2*phi**2/4 + g1*omega0*phi - omega0**2
```

**Noether current from Eq. (97)**:

```python
import sympy as sp
g1=sp.symbols('g1'); ps,psc,dpsi,dpsic,A=sp.symbols('psi psistar dpsi dpsistar A')
Pi=dpsic+sp.I*sp.Rational(1,2)*g1*A*psc
Piconj=dpsi-sp.I*sp.Rational(1,2)*g1*A*ps
print(sp.expand(sp.I*(Pi*ps-Piconj*psc)))
# -A*g1*psi*psistar - I*dpsi*psistar + I*dpsistar*psi
# = i(psi dpsi* - psi* dpsi) - g1 A rho
```

**Fine-structure numerical claims and Lambert W**:

```python
import mpmath as mp
mp.mp.dps=40
a=mp.mpf('0.0072973525643')
r=mp.findroot(lambda x: 8*mp.pi*x*(mp.log(8/x)-mp.mpf('1.615'))-1, mp.mpf('0.0073'))
print(r, 1/r, (r-a)/a*100)
# 0.0074103961438750308404, 134.945552246, 1.54910398777
w=mp.lambertw(-(mp.e**mp.mpf('1.615'))/(64*mp.pi), -1)
print(w, -8*mp.pi*w)   # -5.36931292207107, 134.9455522464
print(8/mp.e**7, (8/mp.e**7-a)/a*100)
# 0.007295055724436129664, -0.0314749745696
```

**Table 1 / Planck numeric check**:

```python
import math, statistics
rows=[(160.07,69.28,90),(160.07,55.73,120),(632.06,55.13,180)]
vals=[(1-math.cos(math.radians(t)))/(1/fp-1/f) for f,fp,t in rows]
print(vals, statistics.mean(vals), statistics.stdev(vals))
# [122.146157..., 128.244697..., 120.796172...], 123.729009..., 3.968525...
h=6.62607015e-34; c=299792458.; kB=1.380649e-23
def u_lambda(lam,T):
    x=h*c/(lam*kB*T); return 8*math.pi*h*c/lam**5/(math.exp(x)-1)
print(u_lambda(526.867628e-9,5500)*1e-9/1e3)  # 8.64028487e-07 kJ/m3/nm at peak
```

---

## Dense verification table

Status key: **PASS** = expression as printed is algebraically/standard correct under stated conventions; **FAIL** = exact error; **SIGN** = sign error/inconsistency; **CONDITIONAL** = needs an unstated assumption or is convention-dependent; **AMBIGUOUS/UNDEFINED** = expression not well-defined or index/notation defect; **N/A** = not independently testable.

### A. Kinematics, phase, dispersion, Fourier (Eqs. 9, 14–31, 50–67)

| # | Eq./item (page) | Exact input/form checked | Independent output | Status | Discrepancy / finding |
|---|---|---|---|---|---|
| 1 | Eq. (9), p. 21 | \(E=(\sqrt{mc})\cdot(\sqrt{mc})\) | RHS \(=mc\) (momentum); dim \(M L/T\) | **FAIL** | SYM-04; first-wave 01 F-19 / 03 F-12 |
| 2 | Eq. (247), p. 95 | \(E=mc^2=(\sqrt{mc})\cdot(\sqrt{mc})\) | RHS \(=mc\), not \(mc^2\) | **FAIL** | SYM-04; first-wave 03 F-12 |
| 3 | Eq. (14), p. 23 | \(\chi\equiv E_0/\omega_0\) | \(E_0/\omega_0=8.1871058\times10^{-14}/(7.7634407\times10^{20})=1.0545718\times10^{-34}\) J s; dim action | PASS (definition) | Not a derivation; matches \(\hbar\) only by later fit (known 01 F-01) |
| 4 | Eq. (15), p. 23 | \(\mathbf x=\frac1E\int\mathbf xT^{00}d^3x\) | Correct definition | CONDITIONAL | Integral of \(\lvert x\rvert T^{00}\) not absolutely convergent for Coulomb tail (known 01 F-10) |
| 5 | Eq. (16), p. 23 | \(\mathbf v=\partial_t\mathbf x=\frac1E\int x^j\partial_tT^{00}d^3x\) | Correct derivative if \(E\) time-independent | PASS | — |
| 6 | Eq. (17), p. 23 | \(\partial_tT^{00}=-c\partial_iT^{i0}\Rightarrow \mathbf v=\frac cE\int T^{0j}d^3x\) | Integration by parts gives \(c/E\int T^{j0}\), \(T^{j0}=T^{0j}\) | PASS | — |
| 7 | Eq. (18), p. 23 | \(\mathbf v=(c^2/E)\mathbf p\), \(P^j=\frac1c\int T^{0j}\) | Correct | PASS | — |
| 8 | Eq. (19), p. 23 | \(P^\mu=(E_0/c,0)\) | Correct rest-frame 4-momentum | PASS | — |
| 9 | Eq. (20), p. 24 | \(P^\mu=(\gamma E_0/c,\gamma E_0v/c^2,0,0)\) | Correct inverse boost, dimensions momentum | PASS | — |
| 10 | Eq. (21), p. 24 | \(E=\gamma E_0\) | Correct | PASS | — |
| 11 | Eq. (22), p. 24 | \(p_\parallel=\gamma E_0v/c^2\) | \(=\gamma mv\) if \(E_0=mc^2\) | PASS | — |
| 12 | Eq. (23), p. 24 | \(\phi=\omega_0t'-k_yy'-k_zz'\), \(k^\mu=(\omega_0/c,0,k_y,k_z)\) | Correct scalar form; but norm \(=\omega_0^2/c^2-k_y^2-k_z^2\) | CONDITIONAL | SYM-05; inconsistent with Eq. (51)/(52) unless \(k_y=k_z=0\) (known 01 F-06) |
| 13 | Eq. (24), p. 24 | \(t'=\gamma(t-vx/c^2), x'=\gamma(x-vt)\) | Correct inverse LT | PASS | — |
| 14 | Eq. (25), p. 24 | \(\phi=\gamma\omega_0t-\frac{\gamma\omega_0v}{c^2}x-k_yy-k_zz\) | Correct substitution | PASS | — |
| 15 | Eq. (26), p. 24 | \(k^\mu=(\gamma\omega_0/c,\gamma\omega_0v/c^2,k_y,k_z)\) | Correct under inverse boost | PASS | Sign convention consistent with Eq. (25) |
| 16 | Eq. (27), p. 24 | \(\omega=\gamma\omega_0\) | Correct | PASS | — |
| 17 | Eq. (28), p. 24 | \(k_\parallel=\gamma\omega_0v/c^2\) | Correct | PASS | — |
| 18 | Eq. (29), p. 24 | \(E/\omega=(\gamma E_0)/(\gamma\omega_0)=\chi\) | Correct identity | PASS | Tautological given Eq. (14) (known 01 F-01) |
| 19 | Eq. (30), p. 24 | \(p_\parallel/k_\parallel=\chi\) | Correct for \(v\ne0\) | PASS | — |
| 20 | Eq. (31), p. 24 | \(E=\chi\omega,\ p=\chi k\) | Correct at point/coarse-grained level | PASS | Coarse-graining \(P^\mu=\chi K^\mu\) asserted (known 01 F-07) |
| 21 | Eq. (50), p. 33 | \(E^2=p^2c^2+m^2c^4\) | Standard | PASS | — |
| 22 | Eq. (51), p. 33 | \(\omega^2=c^2k^2+\omega_0^2\) | Correct from Eq. (50), (31), \(E_0=\chi\omega_0=mc^2\) | PASS | — |
| 23 | Eq. (52), p. 33 | \(K_{i\mu}K_i^\mu=K_\mu K^\mu=\omega^2/c^2-\lvert\mathbf k\rvert^2=\omega_0^2/c^2\) | Correct for aggregate \(K_i=(\omega_0/c,0)\) | PASS | Different vector from Eq. (23)'s local \(k^\mu\); see SYM-05 |
| 24 | Eq. (53), p. 33 | \(\omega=\omega_0\sqrt{1+c^2k^2/\omega_0^2}\approx\omega_0+c^2k^2/(2\omega_0)=\omega_0+\chi k^2/(2m)\) | SymPy series: \(c^2k^2/(2\omega_0)\); using \(\omega_0=mc^2/\chi\) gives \(\chi/(2m)\) | PASS | Correct as printed (not \(\chi^2\)); \(\omega\) redefined later; SYM-06 |
| 25 | Eq. (54), p. 33 | \(\omega=\chi k^2/(2m)\) | Correct after dropping \(\omega_0\) | PASS | Reuses \(\omega\) for \(\omega-\omega_0\); known 00-foundations / 01-kinematics |
| 26 | Eq. (55), p. 33 | \(v_{\rm phase}=\omega/k=\chi k/(2m)=p/(2m)=v/2=\frac12\partial_k\omega=\frac12v_{\rm group}\) | Correct for Eq. (54); \(v=p/m\) | PASS | Inherits \(\omega\) redefinition |
| 27 | Eq. (56), p. 34 | \(\bar\eta=\iint\eta e^{-i(kx-\omega t)}dxdt\) | Under this convention \(\partial_t\to-i\omega,\ \partial_x\to ik\) | PASS | Sign mapping verified |
| 28 | Eq. (57), p. 34 | \(\eta=\iint\bar\eta e^{i(kx-\omega t)}dkd\omega\) | Inverse needs \((2\pi)^{-2}\); composition gives \((2\pi)^2\eta\) without it | **FAIL** | SYM-07 (low; missing normalization) |
| 29 | Eq. (58), p. 34 | \(\omega^2=\alpha k^4\Rightarrow \alpha k^4\bar\eta-\omega^2\bar\eta=0\) | Correct | PASS | — |
| 30 | Eq. (59), p. 34 | \(\eta_{tt}+\alpha\eta_{xxxx}=0\) | Correct inverse of Eq. (58) | PASS | — |
| 31 | Eq. (60), p. 34 | \(\eta_{tt}+\alpha\eta_{xxxx}-\beta(\int_0^L(\eta_x)^2dx)\eta_{xx}=0\) | Standard-looking Woinowsky–Krieger form; \(\beta,L\) undefined | CONDITIONAL | SYM-20; known 01 F-21; \(\beta,L\) undefined |
| 32 | Eq. (61), p. 34 | \(\omega\bar\psi=(\chi/2m)k^2\bar\psi\) | Correct for envelope \(\omega\) | PASS | Not total \(\omega=\omega_0+\dots\); notation |
| 33 | Eq. (62), p. 35 | \(i\partial_t\psi=-(\chi/2m)\nabla^2\psi\) | SymPy for \(\psi=e^{i(kx-\omega t)}\): \(i\partial_t\psi=\omega\psi\), RHS \(=\chi k^2/(2m)\psi\) | PASS | Correct for negative-frequency convention; conflicts with §8 \(\psi=e^{+i\omega_0t}\) (SYM-06; known 01 F-08) |
| 34 | Eq. (63), p. 35 | \(\Box_{v_p(\mathbf x)}\psi=0\) | Operator with position-dependent velocity inside \(\Box\) undefined; equivalence left as exercise | UNDEFINED | SYM-19; known 01 F-19 |
| 35 | Eq. (64), p. 35 | \(\omega^2\bar\psi=c^2k^2\bar\psi+\omega_0^2\bar\psi\) | Correct transform of Eq. (51) | PASS | — |
| 36 | Eq. (65), p. 35 | \(-\partial_t^2\psi=-c^2\partial_x^2\psi+\omega_0^2\psi\) | Correct in 1+1D | PASS | Uses \(\partial_x^2\) rather than \(\nabla^2\); known 01 F-15 |
| 37 | Eq. (66), p. 35 | \(\partial_t^2\psi-c^2\partial_x^2\psi+(mc^2/\chi)^2\psi=0\) | Correct 1D rearrangement | PASS | 1D→3D gap |
| 38 | Eq. (67), p. 35 | \(\Box\psi+m^2c^2/\chi^2\psi=(\partial_\mu\partial^\mu+m^2c^2/\chi^2)\psi=0\) | Correct KG with signature \(+---\); SymPy residual vanishes for plane wave | PASS | 3+1D version of Eqs. (65)–(66) |

### B. Action, Lagrangian, Noether, reduction (Eqs. 68–155)

| # | Eq./item (page) | Exact input/form checked | Independent output | Status | Discrepancy / finding |
|---|---|---|---|---|---|
| 39 | Eqs. (68)–(69), p. 37 | \(S=\int Ldt\), \(\frac d{dt}\frac{\partial L}{\partial\dot q_i}=\frac{\partial L}{\partial q_i}\) | Standard | PASS | Later \(L\) called energy density; convention loose |
| 40 | Eqs. (70)–(74), pp. 37–38 | \(S=-\alpha\int ds\), \(L=-\alpha c/\gamma\approx-\alpha c+\alpha v^2/(2c)\), \(\alpha=mc\) | SymPy series: \(-\alpha c+\alpha v^2/(2c)\); with \(\alpha=mc\): \(-mc^2+mv^2/2\); Eq. (74) \(=-mc^2\sqrt{1-v^2/c^2}\) | PASS | — |
| 41 | Eqs. (75)–(78), p. 39 | \(\Phi^{\mu\nu}=F^{\mu\nu}+\sum S_e[\psi_i]\), bilinearity | Definitions/illustrative | PASS (formal) | Not a derivation of \(\Phi\) |
| 42 | Eq. (79), p. 40 | \(L_{f,\rm sourced}=-\frac1{4\mu_0}F_{\mu\nu}F^{\mu\nu}-A_\mu J^\mu\) | Standard SI sign under stated metric | PASS | — |
| 43 | Eqs. (80)–(81), p. 40 | \(S_f=-\frac{\mu_0}{8\pi}\int J_\mu\delta((x-x')^2)J^\mu\), discrete \(K_{ij}\) | Formal distributional action | CONDITIONAL | Coincidence-point singular; not regulated |
| 44 | Eqs. (82)–(83), p. 41 | \(L_f=-\frac1{4\mu_0}F_{\mu\nu}F^{\mu\nu}\), \(F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu\) | Standard | PASS | — |
| 45 | Eqs. (84)–(85), p. 41 | \(\Box A^\mu-\partial^\nu(\partial_\mu A^\mu)=0\); Lorenz gauge \(\Box A^\mu=0\) | Free index mismatch in Eq. (84) as typeset (\(\mu\) vs \(\nu\)) | AMBIGUOUS | SYM-19; intended \(\Box A_\mu-\partial_\mu(\partial_\nu A^\nu)=0\) |
| 46 | Eqs. (86)–(89), pp. 41–42 | KG Lagrangian \(L_e=\partial^\mu\psi^*\partial_\mu\psi-\frac{m^2c^2}{\chi^2}\psi^*\psi\); EL | Correct signs and conjugation; \(L_e=(1/c^2)\lvert\partial_t\psi\rvert^2-\lvert\nabla\psi\rvert^2-\dots\) | PASS | — |
| 47 | Eqs. (90)–(91), pp. 43–44 | Dimensional order \([A]=[\psi]=[\partial]=1,[F]=2\); \(L'=\kappa_1L_f+\kappa_2L_e\) | Heuristic definition consistent with itself | PASS (heuristic) | Order cutoff arbitrary; known 02 F-10 |
| 48 | Eqs. (92)–(94), pp. 46–47 | \(A^\mu(\psi^*\partial_\mu\psi+\psi\partial_\mu\psi^*)=\partial_\mu(A^\mu\psi^*\psi)-(\partial_\mu A^\mu)\psi^*\psi\), etc. | Product-rule identities verified; divergence drops with localized \(\psi\) | PASS | — |
| 49 | Eqs. (95)–(98), p. 47 | \(L_f,L_e,L_{\rm int}=g_1\frac i2A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)+g_2A_\mu A^\mu\psi^*\psi+g_3(\partial_\mu A^\mu)\psi^*\psi\) | Note \(g_1\) term \(=-g_1A^\mu j_\mu\) with Eq. (47) definition | PASS (definitions) | Important sign for variation below |
| 50 | Eq. (99), p. 47 | Harmonic expansion of \(L_f\) into \(\partial A\partial A\) and total derivatives | SymPy with four general functions \(A_0,A_x,A_y,A_z\): Eq. (99) − Eq. (82) simplifies to 0 | PASS | Confirms identity |
| 51 | Eq. (100), p. 48 | \(\partial_\mu F^{\mu\nu}=g_1j^\nu+2g_2A^\nu\rho+g_3\partial^\nu\rho\) | EL of \(L_f+\kappa L_{\rm int}\) gives \((1/\mu_0)\partial F=g_1j^\nu-2g_2A^\nu\rho+g_3\partial^\nu\rho\) | **SIGN + SCALE** | SYM-03: \(g_2\) sign wrong; SYM-09: missing \(1/\mu_0,\kappa\) vs Eq. (168); known 02 F-02/F-12 |
| 52 | Eq. (101), p. 48 | \(F^{\mu\nu}+F^{\nu\mu}=0\) | Correct antisymmetry | PASS | — |
| 53 | Eq. (102), p. 48 | \(\partial_\mu\partial_\nu F^{\mu\nu}=\frac12(\partial_\mu\partial_\nu F^{\mu\nu}+\partial_\mu\partial_\nu F^{\mu\nu})=\dots=0\) | Middle term duplicates \(F^{\mu\nu}\); should be \(F^{\nu\mu}\) after relabeling | **FAIL (typographical)** | SYM-08: conclusion 0 is correct, derivation line is wrong |
| 54 | Eqs. (103)–(104), p. 48 | \(\partial_\nu\) of Eq. (100); \(J_M^\mu=\kappa(g_1j^\mu+2g_2A^\mu\rho+g_3\partial^\mu\rho)\) | Follows from printed Eq. (100); Eq. (104) includes \(\kappa\), Eq. (100) omits it | CONDITIONAL | SYM-09; known 02 F-12 |
| 55 | Eqs. (105)–(111), p. 49 | Phase variations, \(\Pi^\mu,\Pi^{*\mu}\), \(j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)\) | Variation signs correct; definition of \(j_N\) consistent with Noether derivation | PASS | — |
| 56 | Eq. (112), p. 50 | \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+g_1A^\mu\rho\) | SymPy: \(i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho\) | **SIGN** | SYM-03; known 02 F-07 |
| 57 | Eqs. (113)–(115), p. 50 | \(g_1\partial j=-\frac12g_1^2\partial(A\rho)\); \((2g_2-\frac12g_1^2)\partial(A\rho)+g_3\Box\rho=0\) | Printed algebra follows printed Eq. (112). Correcting Noether + Maxwell gives \((1/2g_1^2-2g_2)\partial(A\rho)+g_3\Box=0\), i.e. \((2g_2-\frac12g_1^2)\partial(A\rho)-g_3\Box=0\) | SIGN (g3) / conditional | SYM-03: \(g_2=g_1^2/4\) survives cancellation of two errors; \(g_3\) sign flips (immaterial after \(g_3=0\)); known 02 F-02/F-07 |
| 58 | Eqs. (116)–(121), p. 51 | \(\Box\rho=0\Rightarrow g_3=0\); \((2g_2-\frac12g_1^2)\partial(A\rho)=0\Rightarrow g_2=g_1^2/4\) | Algebra conditional on Eq. (115); Eq. (120) divides by \(A^\nu,\rho\) and uses unindexed \(\lambda\) | CONDITIONAL/notation | Known 02-lagrangian-qm; physical reasoning not a proof |
| 59 | Eqs. (122)–(128), p. 52–53 | Variation of \(\psi^*\); \(\partial L/\partial\psi^*\), \(\partial L/\partial(\partial_\mu\psi^*)\); Eq. (128) \(g_1=2q/\hbar\) | SymPy/coefficient check: Eq. (127) coefficients \(-ig_1\), \(-g_1^2/4\), \(-ig_1/2\); Eq. (128) becomes \(-2iq/\hbar\), \(-q^2/\hbar^2\), \(-iq/\hbar\) | PASS | Correct algebra from \(g_2=g_1^2/4\) |
| 60 | Eqs. (129)–(135), p. 53 | Product rule; factorization; \(D^\mu=\partial^\mu-ig_1A^\mu/2\) | \(D_\mu D^\mu\) expansion verified: coefficients \(-iq/\hbar\), \(-2iq/\hbar\), \(-q^2/\hbar^2\); Eq. (134) correct | PASS | Eq. (135) index \(D^\mu\) vs printed \(D^\mu\) (layout extraction had \(D_\mu\)); no algebra error |
| 61 | Eqs. (136)–(137), p. 54 | \(E=\gamma\chi\omega_0\approx\chi\omega_0+\frac12\chi\omega_0v^2/c^2=E_0+\frac{E}{2c^2}v^2\approx\chi\omega_0+\frac12mv^2\) | Expansion is \(\chi\omega_0+\frac12\chi\omega_0v^2/c^2\); last term should use \(E_0\), not \(E\); Eq. (137) correct to leading order | MINOR | SYM-17: \(E\) vs \(E_0\) slip in second equality; O(\(v^4\)) only |
| 62 | Eq. (138), p. 54 | \(\psi=\Psi e^{-i\omega_0t}\) | Correct demodulation if \(\psi\) uses negative-frequency convention; conflicts with Eq. (37) \(e^{+i\theta}\) | CONDITIONAL | SYM-06; known 01 F-08 |
| 63 | Eqs. (139)–(140), p. 54 | \(D^\mu=(\partial^t-ig_1\phi/(2c),\nabla)\), \(D_\mu D^\mu=\frac1{c^2}(\partial_t-ig_1\phi/2)^2-\nabla^2\) | Contraction result correct; spatial component as printed has \(+\) instead of \(\partial^\mu\)'s \(-\nabla\) | MINOR/notation | SYM-18 |
| 64 | Eqs. (141)–(146), p. 54–55 | Electrostatic KG, substitution \(\psi=\Psi e^{-i\omega_0t}\), first/second derivatives | Derivatives Eq. (145) \((\partial_t-i\omega_0)\Psi\), Eq. (146) \((\partial_t^2-2i\omega_0\partial_t-\omega_0^2)\Psi\) correct | PASS | — |
| 65 | Eq. (147), p. 55 | \((\partial_t^2-ig_1\phi\partial_t-g_1^2\phi^2/4)\Psi e^{-i\omega_0t}\) printed as \((\partial_t^2\Psi-i(2\omega_0+g_1\phi)\partial_t\Psi-(\omega_0-g_1\phi/2)^2\Psi)e^{-i\omega_0t}\) | SymPy actual \(\Psi\)-coefficient: \((\partial_t^2-2i\omega_0\partial_t-ig_1\phi\partial_t-(\omega_0+g_1\phi/2)^2)\Psi\); difference \(=-2g_1\omega_0\phi\) | **SIGN ERROR** | SYM-01; exact; confirms 02 F-03 |
| 66 | Eqs. (148)–(149), p. 55 | Substitute Eq. (147); \(E^2=(mc^2)^2=\chi^2\omega_0^2\Rightarrow m^2c^2/\chi^2=\omega_0^2/c^2\) | Eq. (149) correct; Eq. (148) inherits wrong square sign | CONDITIONAL | SYM-01; Eq. (148) has \(-(ω_0-g_1φ/2)^2\) |
| 67 | Eqs. (150)–(151), p. 55 | Combine \(\omega_0\) terms; multiply by \(\chi/(2m)\) | Printed Eq. (150) has \(+\omega_0g_1\phi\); corrected has \(-\omega_0g_1\phi-g_1^2\phi^2/4\); Eq. (151) multiplication factor \(\chi/(2mc^2)=1/(2\omega_0)\) correct | **SIGN ERROR** | SYM-01; potential term flips |
| 68 | Eqs. (152)–(155), p. 56 | Drop \(O(\omega_0^{-1})\); \(-i\partial_t+g_1\phi/2-\chi\nabla^2/(2m)=0\); substitute \(g_1=2q/\hbar,\chi=\hbar,V=q\phi\) | Printed chain algebraically yields standard Schr. with \(+V\); corrected Eq. (147) yields \(-q\phi\), i.e. opposite potential sign | **SIGN/CONVENTION** | SYM-01: final Eq. (155) is not consistent with the corrected reduction of the stated \(D_\mu\); known 02 F-03 |

### C. Experimental/electromagnetic formulas (Eqs. 166, 184–238, Tables 1–2, Figures 3 & 6)

| # | Eq./item (page) | Exact input/form checked | Independent output | Status | Discrepancy / finding |
|---|---|---|---|---|---|
| 69 | Eq. (166), p. 60 | \(B(\nu,T)=\frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/(k_BT)}-1}\) | Correct spectral **energy density per Hz** \(u_\nu\); integral \(=\frac{8\pi^5k_B^4}{15h^3c^3}T^4=7.56573325\times10^{-16}T^4\) J/m³ | PASS (as \(u_\nu\)) / AMBIGUOUS | SYM-12: text calls it spectral radiance; radiance would be \(2h\nu^3/c^2\) per sr, ratio \(4\pi/c\); known 03 F-01/F-12 |
| 70 | Figure 3, p. 58 | y-axis “Spectral Energy Density (kJ/m³·nm)”, max \(8\times10^{11}\); \(T=3500\)–5500 K | Planck \(u_\lambda\) peak at 5500 K: \(8.64\times10^{-7}\) kJ/m³/nm (at 526.87 nm); figure max/actual \(\approx 9.26\times10^{17}\) | **FAIL (scale)** | SYM-12; curve peak ratios follow \(T^5\) but vertical unit/scale impossible; known 03 F-12 |
| 71 | Eq. (184), p. 65 | \(1/\lambda_L^2=\frac12\mu_0\kappa g_1^2\rho_t\) | Algebra follows Eq. (183) | PASS | \(\rho_t\) dimension analysis requires number density \(m^{-3}\); see SYM-10 |
| 72 | Eq. (185), p. 65 | boundary at \(z=0\): \(B_z=B_0e^{-x/\lambda_L}\) | Should be \(e^{-z/\lambda_L}\) if boundary at \(z=0\) | **TYPO** | SYM-16; known 02 F-12 / 03 F-12 |
| 73 | Eq. (186), p. 65 | \(\frac1{\lambda_L^2\rho_t}=\frac12\mu_0\kappa g_1^2=\text{constant}\) | Follows from Eq. (184) | PASS | — |
| 74 | Eq. (187), p. 65 | \(\lambda_L^2=m/(\mu_0n_sq^2)\) | Standard London form (conditional on carrier \(q,m\)) | PASS | Uses measured \(\lambda_L\) to fit; known 03 F-05/F-06 |
| 75 | Eq. (188), p. 65 | \(\frac{\mu_0n_sq^2}{m}=\frac12\mu_0\kappa g_1^2\rho_t\Rightarrow\kappa g_1^2=\frac{2q^2}{m}\frac{n_s}{\rho_t}\Rightarrow\frac{2q^2}{m}\) | Algebra correct if \(n_s=\rho_t\); if \(\rho_t\) charge density \(=qn_s\), extra factor \(q\) | CONDITIONAL | SYM-10; known 03 F-06 |
| 76 | Eq. (189), p. 65 | \(g_1=2q/\chi,\ \kappa=\chi^2/(2m)\) | Using Eq. (175) \(\kappa g_1=q\chi/m\) and Eq. (188): consistent | PASS | Carrier convention/pairs unspecified; known 03 F-06 |
| 77 | Eq. (190), p. 66 | \(\frac1{\mu_0}\partial_\mu F^{\mu\nu}=J^\nu+\frac{q^2}{m}\rho A^\nu\) | Follows from Eq. (168) with Eq. (189) | PASS | Depends on sign of \(A^\mu\) convention |
| 78 | Eq. (191), p. 66 | \(\nabla\times B=\mu_0(\frac{q\chi}{m}j-\frac{q^2}{m}A\rho)=\mu_0J_s\) | Correct under paper's A convention | PASS | A sign convention \(A_\mu=(\phi/c,A)\Rightarrow A^\mu=(\phi/c,-A)\) |
| 79 | Eq. (192), p. 66 | \(J_s=\frac{n_sq}{m}(\chi\nabla\theta-qA)\) | Ground-state limit correct; gradient term sign depends on upper/lower \(j\); Eq. (42) gives \(j^i=-\rho\nabla\theta\) under stated metric | CONDITIONAL | SYM-15-adjacent sign convention; Eq. (193) unaffected |
| 80 | Eq. (193), p. 66 | \(\nabla\theta=0\Rightarrow J_s=-\frac{n_sq^2}{m}A\) | Correct London ground-state relation | PASS | Quoted standard result; derivation conditional |
| 81 | Eq. (194), p. 68 | \(k_{nm}=1/\lambda_{nm}=R_H(1/n^2-1/m^2)\), \(n<m\) | Standard Rydberg formula | PASS | — |
| 82 | Eq. (195), p. 71 | \(-\frac{\chi^2}{2m}\nabla^2\Psi+\frac12g_1\chi\phi\Psi=i\chi\partial_t\Psi\) | Correct from Eq. (156) | PASS | — |
| 83 | Eq. (196), p. 71 | Time Fourier \(\partial_t\to-i\omega\), RHS \(\chi\omega\bar\Psi\) | Correct sign | PASS | — |
| 84 | Eq. (197), p. 71 | \(-\frac{\chi^2}{2m}\nabla^2\bar\Psi+\frac12g_1\chi\phi\bar\Psi=E\bar\Psi\), \(E=\chi\omega\) | Correct | PASS | — |
| 85 | Eq. (198), p. 71 | \(R_H=\frac{me^2g_1^2}{256\pi^3\epsilon_0^2c\chi}\) | Independent derivation gives same coefficient; with \(g_1=2e/\chi=\hbar\): \(R_\infty=10973731.588\) m⁻¹; reduced-mass \(R_H=10967758.34\) m⁻¹ | PASS algebra / **LABEL** | SYM-11: uses \(m_e\), so gives \(R_\infty\), not \(R_H\); 0.05443% reduced-mass omission; known 03 F-08 |
| 86 | Eq. (203), p. 77 | \(\frac{d\sigma}{d\Omega}=\frac12r_e^2(1+\cos^2\theta)\) | Standard unpolarized Thomson; \(\sigma_T=\frac{8\pi}{3}r_e^2=6.65246\times10^{-29}\) m² | PASS | Quoted, not derived; known 03 F-14 |
| 87 | Eq. (204), p. 80 | \(\psi_i=\sqrt{\rho_i}e^{-i\omega_0t}\) | Negative-frequency convention; conflicts with Eq. (34)/(37) \(e^{+i(\omega_0t-\mathbf k\cdot\mathbf x)}\) | CONDITIONAL | SYM-06; known 01 F-08 |
| 88 | Eqs. (205)–(206), p. 80 | \(\psi_f=\sqrt{\rho_f}e^{i(\mathbf k\cdot\mathbf x-\omega t)}\); \(\psi=a_1\psi_i+a_2\psi_f\) | Consistent with Eq. (204); normalization \(\lvert a_1\rvert^2+\lvert a_2\rvert^2+\) overlap not enforced | CONDITIONAL | Mixing ansatz; overlap term ignored |
| 89 | Eqs. (207)–(209), p. 80–81 | Current expansion; \(j_{if}^\mu=-\mathrm{Im}[a_1a_2^*(\psi_i\partial^\mu\psi_f^*-\psi_f^*\partial^\mu\psi_i)]\) | SymPy/algebra: cross term is \(-\mathrm{Im}(zA)\); correct | PASS | — |
| 90 | Eqs. (210)–(214), p. 81 | \(A=\sqrt{\rho_i\rho_f}e^{i\Phi}[R^\mu+iS^\mu]\), \(\Phi=(\omega-\omega_0)t-\mathbf k\cdot\mathbf x\) | Verified \(R=\frac12\partial\ln(\rho_f/\rho_i)\), \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\); Eq. (213) prints \(S=(\omega_0+\omega,\mathbf k)\) missing \(1/c\) | PASS algebra / **UNITS** | SYM-15; time component missing \(c\) unless \(c=1\) |
| 91 | Eqs. (215)–(216), p. 81 | \(\zeta=\arg a_1-\arg a_2\); \(j_{if}=-\lvert a_1\rvert\lvert a_2\rvert\sqrt{\rho_i\rho_f}[R\sin(\Phi+\zeta)+S\cos(\Phi+\zeta)]\) | Correct | PASS | — |
| 92 | Eqs. (217)–(218), p. 81 | Midpoint \(R\approx0\), \(\rho_i\approx\rho_f=\rho\); \(j_{if}\propto-\rho\cos(\dots)((\omega_0+\omega)/2,\mathbf k/2)\); \((\omega_0+\omega)/2=\omega_0+\Omega/2\) | Correct with \(S^0=(\omega_0+\omega)/c\); printed misses \(1/c\) in time component | PASS / units | SYM-15; Eq. (218) correct |
| 93 | Eqs. (219)–(221), p. 82 | \(E=E_0\cos(k_\gamma x-\omega_\gamma t)\), \(\partial_tu+\nabla\cdot S=-E\cdot J\), \(-E\cdot J\propto(E_0\cdot k)\cos\cos\) | Form correct; proportionality constants not given | CONDITIONAL | — |
| 94 | Eqs. (222)–(224), p. 82–83 | \(\omega_\gamma-\omega'_\gamma=\Omega\equiv\omega-\omega_0\); product cosine; \(k'_\gamma=k_\gamma-k\) | Product identity gives \(\cos((k_\gamma-k)x-(\omega_\gamma-\Omega)t+\zeta)\); printed Eq. (223) omits \(\zeta\) | PASS / minor | SYM-15; constant phase omission only |
| 95 | Eqs. (225)–(227), p. 83 | \(\omega^2=\omega_0^2+c^2\lvert k\rvert^2\); \(\omega_\gamma=c\lvert k_\gamma\rvert\); \(\lvert k\rvert^2=\lvert k_\gamma\rvert^2+\lvert k'_\gamma\rvert^2-2\lvert k_\gamma\rvert\lvert k'_\gamma\rvert\cos\theta\) | Correct with photon dispersion and angle definition | PASS | — |
| 96 | Eqs. (228)–(231), p. 83–84 | Substitute wavenumbers and \(\omega=\omega_0+\omega_\gamma-\omega'_\gamma\); expand | Yields \(\omega_0(\omega_\gamma-\omega'_\gamma)=\omega_\gamma\omega'_\gamma(1-\cos\theta)\) | PASS | — |
| 97 | Eq. (232), p. 84 | \(1/\omega'_\gamma-1/\omega_\gamma=(1-\cos\theta)/\omega_0\) | Correct rearrangement | PASS | — |
| 98 | Eq. (233), p. 84 | Multiply by \(2\pi c\): \(\lambda'_\gamma-\lambda_\gamma=\frac{2\pi c}{\omega_0}(1-\cos\theta)\) | Correct: \(2\pi c/\omega_0=2\pi\chi/(mc)=h/(mc)=2.4263102\times10^{-12}\) m | PASS | — |
| 99 | Eq. (234), p. 84 | \(\lambda'_\gamma-\lambda_\gamma=\frac{\chi}{mc}(1-\cos\theta)\) | Correct is \(2\pi\chi/(mc)(1-\cos\theta)\); \(\chi/(mc)=3.8615927\times10^{-13}\) m = reduced Compton wavelength; factor \(2\pi\) missing | **FAIL** | SYM-02; known 03 F-02 |
| 100 | Eq. (235), p. 84 | \(\omega'_\gamma/\omega_\gamma=1/[1+(\omega_\gamma/\omega_0)(1-\cos\theta)]\) | Correct rearrangement | PASS | — |
| 101 | Eq. (236), p. 84 | \(\omega_0=(1-\cos\theta)/(1/\omega'_\gamma-1/\omega_\gamma)\) | Correct; homogeneous degree 1 in frequencies, so same form in Hz | PASS | — |
| 102 | Eq. (237), Table 1, p. 85 | rows \(f,f',\theta\): (160.07,69.28,90), (160.07,55.73,120), (632.06,55.13,180) EHz/deg | Values 122.146, 128.245, 120.796 EHz; mean 123.729; sample SD 3.969 (population 3.240); rounded-row SD 3.951 | **PARTIAL** | SYM-14: printed \(123.7\pm3.9\) matches rough scatter, not exact sample SD; no propagation of \(\pm0.5/0.4\) EHz or \(\pm5^\circ\) |
| 103 | Table 2, p. 85 | \(c=299792458\), \(\hbar=1.054571817\times10^{-34}\), \(m_e=9.1093837139\times10^{-31}\), \(f_0\) | \(m_ec^2/h=123.55899655\) EHz; \(m_ec^2/(2\pi\hbar)=123.55899662\) EHz | PASS value / provenance issue | SYM-14: uses \(m_e,\hbar\), contrary to "independent of ℏ/mass"; Table symbol ℏ value is reduced constant; known 03 F-03 |
| 104 | Eq. (238), p. 87 | \(\omega_0=2\pi c/\lambda_C\) | Correct for standard \(\lambda_C=h/(mc)=2.42631\times10^{-12}\) m; gives \(7.76344\times10^{20}\) rad/s; with Eq. (234)'s \(\bar\lambda_C\) would give \(2\pi\omega_0\) | PASS / inconsistent with Eq. (234) | SYM-02; Eq. (238) uses standard \(\lambda_C\) |
| 105 | Figure 6, p. 68 | Balmer \(n=2\to n=3\dots9\) wavelengths | Standard vacuum: 656.47, 486.27, 434.17, 410.29, 397.12, 389.02, 383.65 nm; figure labels 656, 484, 428, 557, 384 | **FAIL labels** | SYM-13: 428 and 557 are not Balmer lines; 484 is misplaced at \(n=5\) (n=5 is 434; n=4 is 486); only 656 and 384 are approximately right; known 03 F-08 |

### D. Appendix C and ring model (Eqs. 239–256)

| # | Eq./item (page) | Exact input/form checked | Independent output | Status | Discrepancy / finding |
|---|---|---|---|---|---|
| 106 | Eq. (239), p. 94 | \(J^\mu J'_\mu=c^2\rho(x)\rho(x')\) for \(J=(c\rho,0)\) | Correct | PASS | — |
| 107 | Eqs. (240)–(241), p. 94 | \(U_{em}=\frac12\epsilon_0\int E^2d^3x\), \(E=e/(4\pi\epsilon_0r^2)\); \(\int_a^\infty E^2r^2dr(2)(2\pi)\) | SymPy: \(U_{em}=e^2/(8\pi\epsilon_0a)\); intermediate \(e^2/(4\pi\epsilon_0r^2)\) integrated gives same | PASS | — |
| 108 | Eqs. (242)–(243), p. 94 | \(E=mc^2=U_{em}+U_{stress}=2U_{em}\); \(r_e=a=e^2/(4\pi\epsilon_0mc^2)\) | Correct; numerical \(r_e=2.8179403205\times10^{-15}\) m | PASS | Poincaré stress assumption; `4/3` problem noted in text |
| 109 | Eqs. (244)–(245), p. 94 | \(\bar\lambda_C=\hbar/(mc)\); \(\alpha=r_e/\bar\lambda_C=e^2/(4\pi\epsilon_0\hbar c)\) | \(\bar\lambda_C=3.861592672\times10^{-13}\) m; ratio \(0.007297352569\); CODATA \(\alpha=0.0072973525643\) | PASS | Matches CODATA 2022; small rounding at \(10^{-10}\) |
| 110 | Eq. (246), p. 95 | \(E_{vortex}=\frac12\rho\Gamma^2R[\ln(8R/a)-\delta]\), \(\delta=7/4\) | Dimension \(M L^2/T^2\); standard Kelvin thin-ring form | PASS | Formula quoted, not derived; \delta=7/4 explicitly |
| 111 | Eq. (247), p. 95 | \(E=mc^2=(\sqrt{mc})\cdot(\sqrt{mc})\) | RHS \(=mc\) momentum; wrong by factor \(c\) | **FAIL** | SYM-04; duplicate of Eq. (9) |
| 112 | Eq. (248), p. 95 | \(E=\frac12LI^2\) | Standard inductor energy | PASS | — |
| 113 | Eqs. (249)–(251), p. 96 | \(U=\frac{\mu_0}{8\pi}\iint J\cdot J'/\lvert r-r'\rvert\); \(E=\frac12\mu_0I^2R[\ln(8R/a)-\delta]\); \(m_{pred}=\frac12\mu_0I^2R[\dots]/c^2\) | Standard Neumann/loop energy and \(E/c^2\); factors correct | PASS | \(\delta\) convention and thin-loop limit assumed |
| 114 | Eqs. (252)–(254), p. 96 | \(I=\gamma ec/R\), \(R=\beta\bar\lambda_C\), \(a=\kappa\alpha R\) | Substitution gives \(m_{pred}/m=(2\pi\gamma^2\alpha/\beta)[\ln(8/(\kappa\alpha))-\delta]\); my independent derivation same | PASS algebra | \(\gamma=1/(2\pi)\) geometric; \(\gamma=2\) is fit and rejected by paper |
| 115 | Eq. (255), p. 97 | \(\beta=\kappa=1,\gamma=2,\delta=1.615,\alpha=0.0072973525643\) | \(m_{pred}/m=0.987564585654\) = **98.7565%**, rounding to **98.76%**; printed 98.75% is a truncation | PASS arithmetic | Not a prediction: \(\gamma=2\) tuned and called impossible; known 03 F-10; W3-MATH-04 |
| 116 | Eq. (256), p. 97 | \(\frac1\alpha=-\frac{2\pi\gamma^2}{\beta}W_{-1}(-\beta\kappa e^\delta/(16\pi\gamma^2))\) | SymPy/mpmath algebra correct; for \(\gamma=2\): argument \(-0.025006663\), \(W_{-1}=-5.369312922\), \(1/\alpha=134.945552246\), \(\alpha=0.007410396144\) (+1.549% vs CODATA) | PASS algebra | Sensitivity not "minute": \(\delta=1.5\to\alpha=0.00722090\) (−1.048%); \(\delta=2\to0.00813507\) (+11.480%); \(\gamma=1/(2\pi)\) argument \(-3.9489\), outside \([-1/e,0)\), no real root |

### E. Public and mirror numeric claims

| # | Claim (source) | Exact input/form checked | Independent output | Status | Discrepancy / finding |
|---|---|---|---|---|---|
| 117 | C-02 (Bluesky `3mai4ryerjr2o`, 2025-12-21): `1 = 8 * pi * alpha (Log_e(8/alpha) - alpha_core)`, `alpha_core=1.615`, “within 1.2%” | Solve \(8\pi\alpha[\ln(8/\alpha)-1.615]=1\) | Root \(\alpha=0.007410396143875\); \(1/\alpha=134.945552\); **+1.5491%** vs CODATA; at CODATA \(\alpha\) LHS ratio \(=0.987564586\) (1.2435% low) | **PARTIAL** | Formula matches Appendix C Eq. (254); 1.2% claim is closest to mass-ratio shortfall 1.244%, not α-root error +1.549%; known 05 F2 |
| 118 | C-03 (Bluesky `3mai4ryerjs2o`, 2025-12-21): “alpha_core 1.5–2 … only changed between −3% to +7%” | Same root for \(\delta=1.5,2.0\) | \(\delta=1.5:\alpha=0.007220902\) (−1.048%); \(\delta=2.0:\alpha=0.008135072\) (+11.480%); \(1/\alpha=138.487\to122.925\) | **FAIL upper** | Actual α range −1.05%/+11.48%, not −3%/+7%; known 05 F2/00 |
| 119 | C-01 (X/Bluesky root, 2025-12-21): “works even with some tuning within −3% to 7% over a massive range of non-linear fields” | Test only defined parameter \(\delta=\alpha_{core}\in[1.5,2]\) in Eq. (254) | Same as above; no defined “massive range” or field variable in paper; no 3%/7% derivation located | **UNSUPPORTED / N/A** | Exact support depends on unstated mapping; Eq. (254) alone gives +11.48% at \(\delta=2\); known 05 |
| 120 | C-06 (Bluesky `3mai4v5mv4k26`, 2025-12-21): “a 2pi factor that is odd” | Compare Eq. (233) vs Eq. (234) | Eq. (233) has \(2\pi c\); Eq. (234) drops \(2\pi\); missing factor exactly \(2\pi\) | **CONFIRMED** | Public acknowledgment matches SYM-02; not a separate error |
| 121 | C-09 (Bluesky `3makfbtv2ns2c`, 2025-12-22): “Accurate to 0.03%”; reply `3makfowjtwe2c`: `8/e^7` “good to 2 parts in a million” | \(8/e^7\) vs CODATA α | \(8/e^7=0.007295055724436\); absolute diff \(2.296840\times10^{-6}\); relative error **−0.031475%**; \(ln(8/\alpha)=6.9996852\) | **PASS (0.03%) / AMBIGUOUS (2 ppm)** | Relative 0.0315% matches 0.03%; absolute diff 2.30×10⁻⁶ = 2.30 ppm of unity, but 315 ppm relative to α; no `8/e^7` in paper (grep); known 05 C-09 |
| 122 | C-10 (Bluesky `3makfbzw4fd2c`, `3makfbzw6dt2c`): “The 7? I have no idea. Maybe it's just a coincidence”; `c/velocity_of_inner_hydrogen_atom_orbit` | \(7\) as exponent in \(e^7\); `ln(8/α)`; if \(v=αc\), \(c/v=1/α\) | \(e^7=1096.633158\); \(ln(8/α)=6.9996852\), 0.0003148 below 7 (relative 0.0045%); `c/(αc)=137.036` | **N/A / coincidence** | No derivation/fit in paper; numerically close to 7 by chance; "7" untestable as stated; known 05 |
| 123 | Mirror (`3mai4ryepl72o`, 2025-12-21): “within 1.2% of the mass of the electron” | Eq. (255) mass ratio at CODATA α | 98.7565% → mass shortfall **1.2435%** | **PARTIAL** | Rounds to ~1.2% only if stated loosely; root α error is 1.549%; paper later rejects \(\gamma=2\) |
| 124 | Abstract/p. 86–87: rest frequency measurable “independently of ℏ” / “no ℏ, no mass” | Eq. (236) uses \(f,f',\theta\); Table 1 frequencies from MeV via \(E=hf\); Table 2 uses \(m_e,\hbar\) | Eq. (236) itself is homogeneous degree 1; \(0.662\text{ MeV}/h=160.071\) EHz, \(2.614\text{ MeV}/h=632.062\) EHz; comparison \(f_0=m_ec^2/h\) | **PARTIAL** | Algebraic inversion has no explicit ℏ/mass, but data conversion and benchmark use \(h,\hbar,m_e\); standard shift uses \(h/(m_ec)\); known 03 F-03 |
| 125 | Paper/public: 98.75% mass ratio and Appendix C rejection | Eq. (255) at stated parameters; \(\gamma=2\) vs geometric \(1/(2π)\) | 98.756%; geometric \(\gamma\) gives ratio 0.006254 at CODATA α and max over α 0.09316 (<1), so no mass match; Eq. (256) argument outside domain | **CONFIRMED algebra / model rejected** | The paper itself says toy ring model “must be rejected”; no conflict, but headline claim not supported; known 03/05 |
| 126 | "2 parts in a million" for `8/e^7` (mirror) | Absolute vs relative comparison | Absolute \(2.29684\times10^{-6}\), relative \(3.15\times10^{-4}\) (0.0315%) | **AMBIGUOUS** | 2.3 ppm absolute is defensible if “absolute” means in α units; not 2 ppm relative; clarify in public claim record |

---

## Itemized findings

### SYM-01 — High — Eq. (147) sign error propagates to the Schrödinger potential (confirms first-wave 02 F-03)

- **Location:** p. 55, Eq. (147); pp. 55–56, Eqs. (148), (150)–(155).
- **Exact excerpt:** p. 55:
  > \(e^{i\omega_0t}(\partial_t^2-ig_1\phi\partial_t-\frac{g_1^2\phi^2}{4})\Psi e^{-i\omega_0t} = \bigl(\partial_t^2\Psi-i(2\omega_0+g_1\phi)\partial_t\Psi-(\omega_0-\frac{g_1\phi}{2})^2\Psi\bigr)e^{-i\omega_0t}\).
- **Independent calculation:** With \(\Psi=\Psi(t)\),
  \[
  (\partial_t^2-ig_1\phi\partial_t-\tfrac14g_1^2\phi^2)(\Psi e^{-i\omega_0t})
  =e^{-i\omega_0t}\bigl[\ddot\Psi-i(2\omega_0+g_1\phi)\dot\Psi-(\omega_0+\tfrac12g_1\phi)^2\Psi\bigr].
  \]
  SymPy output: coefficient of \(\Psi\) is \(-g_1^2\phi^2/4-g_1\omega_0\phi-\omega_0^2\); printed is \(-g_1^2\phi^2/4+g_1\omega_0\phi-\omega_0^2\); difference \(-2g_1\omega_0\phi\).
- **Consequence:** After adding \(m^2c^2/\chi^2=\omega_0^2/c^2\), the correct bracket has constant \(-g_1\omega_0\phi-\tfrac14g_1^2\phi^2\), not \(+\!g_1\omega_0\phi-\tfrac14g_1^2\phi^2\) as in Eq. (150). The leading nonrelativistic potential from the paper's \(D_\mu\) is therefore \(-g_1\phi/2=-q\phi/\hbar\), whereas Eq. (155) uses \(+V=q\phi\). Either the \(D_\mu\) sign or the final potential sign must be changed; the printed chain is internally inconsistent.
- **Severity:** High (sign of the electrostatic coupling in the claimed Schrödinger derivation). **[OBSERVED]/[DERIVED]**

### SYM-02 — High — Eq. (234) is missing \(2\pi\); inconsistent with Eqs. (233) and (238) (confirms first-wave 03 F-02)

- **Location:** p. 84, Eq. (234); p. 84 Eq. (233); p. 87 Eq. (238).
- **Exact excerpt:** p. 84:
  > \(\lambda'_\gamma-\lambda_\gamma=\frac{\chi}{mc}(1-\cos\theta)\).
- **Independent calculation:** From Eq. (233), multiply Eq. (232) by \(2\pi c\):
  \[
  \lambda'_\gamma-\lambda_\gamma=\frac{2\pi c}{\omega_0}(1-\cos\theta)
  =\frac{2\pi\chi}{mc}(1-\cos\theta)=\frac{h}{mc}(1-\cos\theta),
  \]
  using \(E_0=\chi\omega_0=mc^2\). Numerically \(2\pi\chi/(m_ec)=2.4263102\times10^{-12}\) m; Eq. (234) gives \(\chi/(m_ec)=3.8615927\times10^{-13}\) m (the reduced Compton wavelength). Ratio \(2\pi=6.283185\).
- **Cross-check:** Eq. (238) \(\omega_0=2\pi c/\lambda_C\) is correct only with the standard \(\lambda_C=h/(mc)\); using Eq. (234)'s \(\lambda_C\) would give \(2\pi\omega_0\). Thus the error is localized to Eq. (234), not a redefinition.
- **Severity:** High (headline Compton formula and consistency with rest-frequency measurement). **[OBSERVED]/[DERIVED]**

### SYM-03 — High — Sign errors in the Maxwell variation (100) and Noether current (112); they cancel in Eq. (115) (confirms/refines first-wave 02 F-02/F-07)

- **Location:** p. 47 Eq. (97); p. 48 Eq. (100); p. 50 Eqs. (112)–(115).
- **Exact excerpts:**
  > Eq. (97): \(L_{\rm int}=g_1\frac{i}{2}A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)+g_2A_\mu A^\mu\psi^*\psi+g_3(\partial_\mu A^\mu)\psi^*\psi\).
  > Eq. (100): \(\partial_\mu F^{\mu\nu}=g_1j^\nu+2g_2A^\nu\psi^*\psi+g_3\partial_\nu(\psi^*\psi)\).
  > Eq. (112): \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+g_1A^\mu\rho\).
- **Independent calculation:**
  1. With Eq. (47) \(j^\mu=\frac i2(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)\), the Eq. (97) \(g_1\) term is \(-g_1A_\mu j^\mu\). Varying \(L_f+\kappa L_{\rm int}\) w.r.t. \(A_\nu\) gives
     \[
     \frac1{\mu_0}\partial_\mu F^{\mu\nu}=\kappa\bigl(g_1j^\nu-2g_2A^\nu\rho+g_3\partial^\nu\rho\bigr).
     \]
     Thus the printed \(g_2\) sign in Eq. (100) is wrong (g1 and g3 signs are right); Eq. (100) also omits \(1/\mu_0,\kappa\) relative to Eq. (168).
  2. With full momenta \(\Pi^\mu=\partial^\mu\psi^*+\frac i2g_1A^\mu\psi^*\), \(\Pi^{*\mu}=\partial^\mu\psi-\frac i2g_1A^\mu\psi\), SymPy gives
     \[
     j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)
     =i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho.
     \]
     Printed Eq. (112) has \(+g_1A^\mu\rho\).
  3. Printed Eqs. (114)–(115) follow from printed Eq. (112). Correcting Eq. (112) and Eq. (100) gives
     \[
     \bigl(\tfrac12g_1^2-2g_2\bigr)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0
     \quad\Longleftrightarrow\quad
     \bigl(2g_2-\tfrac12g_1^2\bigr)\partial_\nu(A^\nu\rho)-g_3\Box\rho=0.
     \]
     The condition \(g_2=g_1^2/4\) is unchanged because the two sign errors cancel in the \(g_2\) coefficient; the \(g_3\) sign flips (immaterial once Eq. (117) sets \(g_3=0\)).
- **Severity:** High for the claimed derivation; physics of final \(g_2\) condition accidentally survives. **[OBSERVED]/[DERIVED]**

### SYM-04 — Minor (re-normalized W3; prior High) — Eqs. (9) and (247) are dimensionally wrong as typeset (confirms first-wave 01 F-19 / 03 F-12)

- **Location:** p. 21 Eq. (9); p. 95 Eq. (247).
- **Exact excerpt:** `E = (√mc) · (√mc)` and `E = mc² = (√mc) · (√mc)`.
- **Independent calculation:** Literal \((\sqrt{mc})^2=mc\), dimensions \(M L/T\) (momentum), not \(M L^2/T^2\); \(E/(mc)=c\). The next sentence “If a charge could be extracted from \(\sqrt m\)” suggests intended \((\sqrt m\,c)^2=mc^2\), which is trivial algebra and still not an origin-of-mass derivation. The paper itself says “the origin of mass is therefore left out of the remit of this paper” (p. 21).
- **Severity:** Minor (W3 re-normalization; prior High was over-severity: a repeated typo, not a derivation defect). **[OBSERVED]/[DERIVED]**

### SYM-05 — Medium (re-normalized W3; prior High/Medium) — Eq. (23) local \(k^\mu\) conflicts with Eq. (51)/(52) unless transverse components vanish (confirms first-wave 01 F-06)

- **Location:** p. 24 Eq. (23); p. 33 Eq. (51)/(52).
- **Exact excerpt:** p. 24: “there must exist a point in the rest frame … with a 4-vector \(k^\mu=(\frac{\omega_0}{c},0,k_y,k_z)\)”; p. 33: “\(\omega^2=c^2k^2+\omega_0^2\)” and \(K_{i\mu}K_i^\mu=K_\mu K^\mu=\frac{\omega^2}{c^2}-|k|^2=\frac{\omega_0^2}{c^2}\).
- **Independent calculation:**
  \[
  k_\mu k^\mu=\frac{\omega_0^2}{c^2}-k_y^2-k_z^2,
  \]
  which equals \(\omega_0^2/c^2\) only if \(k_y=k_z=0\). If \(k_y,k_z\ne0\) are required by “space component orthogonal to that axis of boost,” the local \(k^\mu\) is null/timelike-incompatible with the massive dispersion; Eq. (26) preserves the same nonzero transverse norm. Eq. (52) uses a *different* aggregate vector \(K_i^\mu=(\omega_0/c,0)\). The text acknowledges coarse-graining \(P^\mu=\chi K^\mu\) but never derives the local→aggregate relation or reconciles the two norms.
- **Severity:** Medium (W3 re-normalization; internal kinematics inconsistency; the local nonlinear phase gradient need not satisfy the free mass-shell, and the qualitative derivation still yields the standard free dispersion by construction). **[OBSERVED]/[DERIVED]**

### SYM-06 — Medium — Silent phase-frequency sign change across §§7–11 and the \(\omega\) redefinition in Eqs. (53)–(54)/(61)–(62) (confirms/extends first-wave 01 F-08)

- **Location:** p. 24 Eq. (23): \(\phi=\omega_0t'-\dots\); p. 30 Eqs. (34),(37): \(\theta=\omega_0\tau-\mathbf k\cdot\mathbf x+\theta_0,\ \psi=\sqrt\rho e^{i\theta}\); p. 34 Eq. (56)/(57): \(e^{-i(kx-\omega t)}/e^{+i(kx-\omega t)}\); p. 35 Eq. (62): \(i\partial_t\psi=-(\chi/2m)\nabla^2\psi\); p. 54 Eq. (138): \(\psi=\Psi e^{-i\omega_0t}\); p. 80 Eq. (204): \(\psi_i=\sqrt\rho e^{-i\omega_0t}\), Eq. (205): \(\psi_f=\sqrt\rho e^{i(k\cdot x-\omega t)}\).
- **Independent calculation:** For \(\psi=e^{i(\omega_0t-\mathbf k\cdot\mathbf x)}=e^{i\theta}\), \(i\partial_t\psi=-\omega_0\psi\), whereas Eq. (62)'s RHS for \(\psi\propto e^{i(\mathbf k\cdot\mathbf x-\omega t)}\) is \(+\omega\psi\). Thus Eqs. (34)/(37) use \(e^{+i\omega t}\) while Eqs. (56)–(57), (62), (138), (204)–(205) use \(e^{-i\omega t}\) (or \(e^{+i(kx-\omega t)}\)). Eq. (53) writes \(\omega=\omega_0+\chi k^2/(2m)\) but Eq. (54) reuses \(\omega\) for the envelope \(\chi k^2/(2m)\) after dropping \(\omega_0\).
- **Severity:** Medium (does not change standard PDE when conventions are fixed; does affect signs in current/Compton phase). **[OBSERVED]/[DERIVED]**

### SYM-07 — Low — Eq. (57) is not the inverse Fourier transform of Eq. (56)

- **Location:** p. 34 Eqs. (56)–(57).
- **Exact excerpt:** \(\bar\eta(k,\omega)=\iint\eta e^{-i(kx-\omega t)}dxdt\); \(\eta(x,t)=\iint\bar\eta e^{i(kx-\omega t)}dkd\omega\).
- **Independent calculation:** With the unnormalized forward transform Eq. (56), the inverse requires \((2\pi)^{-2}\). Without it, composition gives \((2\pi)^2\eta\). Derivative mapping \(\partial_t\to-i\omega,\ \partial_x\to ik\) is correct for the chosen convention.
- **Severity:** Low (PDE derivations are insensitive to overall normalization). **[OBSERVED]/[DERIVED]**

### SYM-08 — Low — Eq. (102) middle expression duplicates \(F^{\mu\nu}\) where \(F^{\nu\mu}\) is required

- **Location:** p. 48 Eq. (102).
- **Exact excerpt:** \(\partial_\mu\partial_\nu F^{\mu\nu}=\frac12(\partial_\mu\partial_\nu F^{\mu\nu}+\partial_\mu\partial_\nu F^{\mu\nu})=\frac12\partial_\mu\partial_\nu(F^{\mu\nu}+F^{\nu\mu})=0\).
- **Independent calculation:** The middle term should be \(\partial_\mu\partial_\nu F^{\nu\mu}\) after relabeling/swapping; the final conclusion 0 is correct by antisymmetry and commuting derivatives. Minor typographical derivation slip.
- **Severity:** Low. **[OBSERVED]/[DERIVED]**

### SYM-09 — Low/Medium — Eq. (100) omits \(1/\mu_0\) and \(\kappa\) present in Eq. (168); Eq. (104) includes \(\kappa\) (confirms first-wave 02 F-12)

- **Location:** p. 48 Eqs. (100),(104); p. 61 Eq. (168).
- **Exact excerpt:** Eq. (100): \(\partial_\mu F^{\mu\nu}=g_1j^\nu+2g_2A^\nu\rho+g_3\partial_\nu\rho\); Eq. (104): \(J_M^\mu=\kappa(g_1j^\mu+2g_2A^\mu\rho+g_3\partial^\mu\rho)\); Eq. (168): \(\frac1{\mu_0}\partial_\mu F^{\mu\nu}=\kappa g_1j^\nu+\frac\kappa2g_1^2A^\nu\rho\).
- **Independent calculation:** Variation of \(L_f+\kappa L_{\rm int}\) produces \(1/\mu_0\) and \(\kappa\) on the \(F\) equation; Eq. (100) is schematic only if \(\mu_0\kappa=1\), which is not stated. A reader cannot use Eq. (100) dimensionally as printed.
- **Severity:** Low/Medium (normalization/typo, repaired by Eq. 168). **[OBSERVED]/[DERIVED]**

### SYM-10 — Medium — Density conventions: \(\rho_t\) is used as charge density in Gauss's law but as number density \(n_s\) in Eq. (188) (confirms first-wave 03 F-06)

- **Location:** p. 61 Eqs. (170)–(171); p. 65 Eqs. (184)–(189).
- **Exact excerpt:** Eq. (170): \(\nabla\cdot E=\rho_t/\epsilon_0\); Eq. (171): \(\nabla\cdot E=J_t^0/(\epsilon_0c)\) with \(J_t^\mu=(c\rho_t,\mathbf J)\); p. 65: “again \(\rho_t=n_s\)” leading to \(\kappa g_1^2=2q^2n_s/(m\rho_t)\Rightarrow2q^2/m\).
- **Independent calculation:** Eq. (187) uses \(n_s\) as a carrier number density; Eq. (184) dimensional analysis \((\mu_0\kappa g_1^2\rho_t)\) requires \(\rho_t\) to have \(m^{-3}\) if \(\lambda_L^{-2}\) is \(m^{-2}\). If \(\rho_t\) is the charge density of Eq. (170), \(\rho_t=qn_s\), and Eq. (188) should carry an extra factor \(q\): \(\kappa g_1^2=2q/m\), not \(2q^2/m\). The paper never states whether the BCS carrier is an electron (\(q=e\)) or pair (\(q=2e\), \(m\approx2m_e\)), so Eq. (189) is convention-dependent.
- **Severity:** Medium (factor \(q\)/convention ambiguity in coupling fit). **[OBSERVED]/[DERIVED]**

### SYM-11 — Medium — Eq. (198) yields \(R_\infty\), not hydrogen \(R_H\); reduced mass omitted (confirms first-wave 03 F-08)

- **Location:** p. 71 Eq. (198); p. 68 Eq. (194).
- **Exact excerpt:** \(R_H=\frac{me^2g_1^2}{256\pi^3\epsilon_0^2c\chi}\).
- **Independent calculation:** With \(g_1=2e/\chi\), \(\chi=\hbar\):
  \[
  R=\frac{me^4}{64\pi^3\epsilon_0^2\hbar^3c}=1.0973731588\times10^7\ {\rm m}^{-1},
  \]
  which is \(R_\infty\) (CODATA 10,973,731.568 m⁻¹; difference from rounded \(\epsilon_0\) inputs). Replacing \(m_e\) by reduced mass \(m_r=m_em_p/(m_e+m_p)\) gives \(R_H=1.096775834\times10^7\) m⁻¹, lower by 0.05443%. The paper itself says Eq. (194) needs reduced-mass adjustment, but Eq. (198) uses \(m_e\) and is labeled \(R_H\).
- **Severity:** Medium. **[OBSERVED]/[DERIVED]**

### SYM-12 — Minor for Eq. (166) terminology (W3 false positive as an Eq. 166 defect); Figure 3 scale remains Medium — spectral energy density \(u_\nu\), not spectral radiance; Figure 3 vertical scale is off by ~\(9.3\times10^{17}\)

- **Location:** p. 58 text/Figure 3; p. 60 Eq. (166).
- **Exact excerpt:** p. 58 calls “peak spectral radiance (an expression of power per area per wavelength)”; Eq. (166) \(B(\nu,T)=\frac{8\pi h\nu^3}{c^3}\frac{1}{e^{h\nu/k_BT}-1}\); Fig. 3 y-axis “Spectral Energy Density (kJ/m³·nm)” with ticks up to \(8\times10^{11}\).
- **Independent calculation:** Eq. (166) is the standard spectral **energy density per Hz** \(u_\nu\); its integral is \(aT^4\) with \(a=8\pi^5k_B^4/(15h^3c^3)=7.5657\times10^{-16}\) J m⁻³ K⁻⁴. The radiance per sr is \(B_\nu=2h\nu^3/c^2/(e^x-1)\), a factor \(4\pi/c\) smaller. In wavelength units, \(u_\lambda\) at 5500 K peaks at 526.87 nm with \(8.64\times10^{-7}\) kJ/m³/nm. The plotted maximum \(8\times10^{11}\) kJ/m³/nm is larger by \(9.26\times10^{17}\). Curve peak ratios (e.g., 5500/5000 K peaks \(\approx1.62\)) match \(T^5\) for \(u_\lambda\), but the absolute scale/axis unit cannot be correct as printed.
- **Severity:** Medium for Figure 3 units/scale; Minor terminology for Eq. (166), which is the standard \(u_\nu\) formula (W3: not an Eq. 166 defect). **[OBSERVED]/[DERIVED]**

### SYM-13 — Medium — Figure 6 Balmer wavelength labels are wrong/misplaced (confirms first-wave 03 F-08)

- **Location:** p. 68 Figure 6.
- **Observed labels:** \(n=9\) 384 nm; \(n=8,7,6,5,4,3\) with ticks 428, 484, 557, 656 nm labeled along axis.
- **Independent calculation:** Air/vacuum Balmer \(n=2\) series: \(n=3\) 656.3 nm, \(n=4\) 486.1 nm, \(n=5\) 434.0 nm, \(n=6\) 410.2 nm, \(n=7\) 397.0 nm, \(n=8\) 388.9 nm, \(n=9\) 383.5 nm. 557 nm is not a Balmer line; 428 nm is not a Balmer line; 484 nm is close to \(n=4\) but is printed at the \(n=5\) position where 434 nm belongs; only 656 and 384 are approximately correct.
- **Severity:** Medium. **[OBSERVED]/[DERIVED]**

### SYM-14 — Medium — Table 1 uncertainty is scatter of three selected rows, not propagated error; Table 2 benchmark uses \(m_e\) and \(\hbar\) (confirms first-wave 03 F-03/F-04)

- **Location:** p. 85 Table 1, Eq. (237), Table 2; pp. 85–87 text.
- **Exact excerpts:** Table 1 rows as above; Eq. (237) \(\bar f_0=(122.1+128.2+120.8)/3=123.7\pm3.9\) EHz; Table 2 \(m_e=9.1093837139(28)\times10^{-31}\) kg, \(\hbar=1.054571817\dots\times10^{-34}\) J s, \(f_0=123.559\) EHz; text: “case (232) deals purely with functions ... independent of other measured constants.”
- **Independent calculation:** Exact row values: 122.146157, 128.244697, 120.796172 EHz; mean 123.729009, sample SD 3.968525 (population 3.240287); rounded-row SD 3.951. The quoted ±3.9 is not the propagated uncertainty: the stated \(\theta=\pm5^\circ\) alone changes row 1 by \(\pm10.66\) EHz and row 2 by \(\pm6.46\) EHz; \(f'\) errors add \(\pm1.55\) and \(\pm1.41\) EHz (quadrature \(\pm10.77,\pm6.61\)). Row 3 has no uncertainty. Table 2's \(f_0=m_ec^2/h=123.55899655\) EHz uses \(m_e\) and \(\hbar\); source energies 0.662 MeV and 2.614 MeV convert to 160.071 and 632.062 EHz only via \(h\).
- **Severity:** Medium. **[OBSERVED]/[DERIVED]**

### SYM-15 — Low — Missing \(1/c\) in Compton \(S^\mu\)/midpoint current time components; Eq. (223) drops phase \(\zeta\)

- **Location:** p. 81 Eqs. (213), (217); p. 82 Eq. (223).
- **Exact excerpt:** \(S^\mu=(\omega_0+\omega,\mathbf k)\); \(j_{if}\propto-\rho\cos((\omega-\omega_0)t-\mathbf k\cdot\mathbf x+\zeta)((\omega_0+\omega)/2,\mathbf k/2)\).
- **Independent calculation:** With \(\phi_i=-\omega_0t,\ \phi_f=\mathbf k\cdot\mathbf x-\omega t\) and \(S^\mu=-(\partial^\mu\phi_f+\partial^\mu\phi_i)\), using \(\partial^0=(1/c)\partial_t\), \(\partial^i=-\partial_i\), gives \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\), not \(((\omega_0+\omega),\mathbf k)\). Eq. (217)'s time component should be \((\omega_0+\omega)/(2c)\); spatial \(\mathbf k/2\) is correct. Eq. (223) omits the constant phase \(\zeta\) from the difference term; not relevant to k′ or frequency matching.
- **Severity:** Low (unless \(c=1\) implicit; not stated in this section, while Eq. 225 keeps \(c\) explicit). **[OBSERVED]/[DERIVED]**

### SYM-16 — Low — Eq. (185) boundary coordinate \(z=0\) but solution varies with \(x\)

- **Location:** p. 65 Eq. (185).
- **Exact excerpt:** “The solution then, at some boundary at \(z=0\) is: \(B_z=B_0e^{-x/\lambda_L}\).”
- **Independent calculation:** For boundary at \(z=0\), normal decay is \(e^{-z/\lambda_L}\). Minor typo.
- **Severity:** Low. **[OBSERVED]/[DERIVED]**

### SYM-17 — Low — Eq. (136) uses total \(E\) instead of \(E_0\) in the \(O(v^2)\) term

- **Location:** p. 54 Eq. (136).
- **Exact excerpt:** `E = γχω₀ = χω₀/√(1−v²/c²) ≈ χω₀ + ½χω₀v²/c² = E₀ + (E/2c²)v²`.
- **Independent calculation:** The expansion coefficient is \(E_0=\chi\omega_0\), so the last term should be \(E_0v^2/(2c^2)\), not \(Ev^2/(2c^2)\). Since \(E=E_0+O(v^2)\), Eq. (137) is unaffected to leading order. **[OBSERVED]/[DERIVED]**
- **Severity:** Low.

### SYM-18 — Low — Eq. (139) spatial component of \(D^\mu\) printed as \(+\nabla\) although \(\partial^\mu\) has \(-\nabla\)

- **Location:** p. 54 Eqs. (139)–(140).
- **Exact excerpt:** \(D^\mu=(\partial^t-i\frac{g_1\phi}{2c},\nabla)\), while the text expands \(\partial_\mu=(\frac1c\partial_t,\nabla)\) (so \(\partial^\mu=(\frac1c\partial_t,-\nabla)\)). Eq. (140) contraction \(D_\mu D^\mu=\frac1{c^2}(\partial_t-i g_1\phi/2)^2-\nabla^2\) is correct.
- **Severity:** Low (index-height/notation slip; final contraction right). **[OBSERVED]/[DERIVED]**

### SYM-19 — Low — Eq. (63) defines an undefined variable-coefficient d'Alembertian; Eq. (84) has mismatched free indices

- **Location:** p. 35 Eq. (63); p. 41 Eq. (84).
- **Exact excerpt:** \(\Box_{v_p(\mathbf x)}\psi=0\); \(\Box A^\mu-\partial^\nu(\partial_\mu A^\mu)=0\).
- **Analysis:** A d'Alembertian with position-dependent phase velocity inside the operator is not defined as written; the claimed equivalence to Schrödinger is left to the reader. In Eq. (84), free index \(\mu\) on \(A^\mu\) does not match the \(\nu\) derivative; intended \(\Box A_\mu-\partial_\mu(\partial_\nu A^\nu)=0\). **[OBSERVED]/[DERIVED]**
- **Severity:** Low.

### SYM-20 — Low — Eq. (60) introduces undefined \(\beta,L\) for the Woinowsky–Krieger term; Eq. (35) assumes \(\theta_0=0\)

- **Location:** p. 34 Eq. (60); p. 30 Eq. (35).
- **Exact excerpt:** \(\eta_{tt}+\alpha\eta_{xxxx}-\beta(\int_0^L(\eta_x)^2dx)\eta_{xx}=0\); \(S=mc^2\int d\tau=E_0\tau=\chi\theta\).
- **Analysis:** The Woinowsky–Krieger sign is standard-looking for positive \(\beta\), but \(\beta,L\) and dimensions are not defined. Eq. (35) equates \(E_0\tau=\chi\theta\) only if the arbitrary \(\theta_0=0\); the text later acknowledges \(\theta_0\) is arbitrary. **[OBSERVED]/[DERIVED]**
- **Severity:** Low.

### SYM-21 — Medium — Public/mirror fine-structure claims: exact verification and mismatches

- **Location:** Bluesky `3mai4ryerjr2o`, `3mai4ryerjs2o`, `3mai4v5mv4k26`, `3makfbtv2ns2c`, `3makfowjtwe2c`, `3makfbzw4fd2c`; paper p. 96 Eq. (254), p. 97 Eqs. (255)–(256).
- **Exact results:**
  - `1 = 8π α(ln(8/α) − 1.615)` root: \(\alpha=0.007410396143875\), \(1/\alpha=134.945552246\); relative to CODATA \(+1.5491\%\). At CODATA \(\alpha\), \(m_{pred}/m=8\pi\alpha(\ln(8/\alpha)-1.615)=0.987564586\) (98.7565%, 1.2435% low).
  - \(\alpha_{core}=1.5\): root \(\alpha=0.007220902\) (−1.048%); \(\alpha_{core}=2\): \(\alpha=0.008135072\) (+11.480%); not −3%/+7%.
  - `8/e^7 = 0.007295055724436`; absolute diff \(2.29684\times10^{-6}\); relative −0.031475%; `ln(8/α_CODATA)=6.9996852`.
  - `2 parts per million` is ambiguous: absolute difference is 2.30 ppm of unity, but 315 ppm relative to α.
  - Eq. (256) with \(\gamma=2\): argument \(-0.025006663\), \(W_{-1}=-5.369312922\), \(1/\alpha=134.945552\); with geometric \(\gamma=1/(2\pi)\), argument \(-3.94889394\) outside \([-1/e,0)\), so no real root. The paper itself rejects the \(\gamma=2\) ring model.
- **Severity:** Medium (public quantitative claims not supported as stated; formula algebra correct). **[OBSERVED]/[DERIVED]**

---

## Already covered by the first wave (cross-reference)

These items were independently confirmed in this pass; they were not treated as new discoveries:

| Topic | First-wave source |
|---|---|
| Eq. (9) dimension/typing; Eq. (63) undefined | 01-kinematics-wavefunction F-19; 03-experimental-claims F-12 |
| Eq. (23) vs. Eq. (51)/(52) transverse \(k\) contradiction | 01-kinematics-wavefunction F-06 |
| Phase/Fourier sign change (Eqs. 34,37,56–57,62,138,204–205) | 01-kinematics-wavefunction F-08; 00-foundations |
| Eq. (53)–(54) dropping \(\omega_0\)/reusing \(\omega\) | 00-foundations (numerical checks), 01-kinematics |
| Eq. (100)/(112)/(114)/(115) sign errors and cancellation; Eq. (100) missing \(1/\mu_0,\kappa\) | 02-lagrangian-qm F-02, F-07, F-12 |
| Eq. (147) sign error and Eq. (155) potential inconsistency | 02-lagrangian-qm F-03 |
| Eq. (166) Planck formula/radiance ambiguity; Figure 3 units | 03-experimental-claims F-01, F-12 |
| Eq. (185) \(x\) vs \(z\) boundary typo | 02-lagrangian-qm F-12; 03-experimental-claims F-12 |
| Eqs. (184)–(189) density/carrier convention | 03-experimental-claims F-06 |
| Eq. (198) \(R_\infty\) vs \(R_H\); Fig. 6 Balmer labels | 03-experimental-claims F-08 |
| Eq. (234) missing \(2\pi\); Eq. (238) consistency | 03-experimental-claims F-02 |
| Table 1/Table 2 independence and uncertainty | 03-experimental-claims F-03, F-04 |
| Eq. (247) dimension error | 03-experimental-claims F-12 |
| Eqs. (254)–(256) 98.75%, Lambert W, public C-02/C-03/C-09 | 00-foundations numerical checks; 03-experimental-claims F-10; 05-cirnosad-technical-claims F2/C-09 |

Items not found as explicit first-wave findings (new in this pass): the exact Eq. (102) duplicate-\(F^{\mu\nu}\) typo (SYM-08); Eq. (136) \(E\) vs. \(E_0\) slip (SYM-17); Eq. (139) spatial \(\nabla\) index slip (SYM-18); Eq. (213)/(217) missing \(1/c\) and Eq. (223) dropped \(\zeta\) (SYM-15); exact Figure 3 scale factor \(9.26\times10^{17}\) (SYM-12, extending first-wave qualitative note); exact Table 1 uncertainty propagation numbers (SYM-14, extending first-wave note); and the explicit Lambert-W domain failure for \(\gamma=1/(2\pi)\) (SYM-21, confirming/refining first-wave).

---

## Coverage statement, confidence, and gaps

- **Coverage:** All equations and items in the assigned list were read from the rendered PDF/layout and checked. Equations 1–8 and 156–183 were outside the assigned symbolic list except where needed for definitions; Eq. (166), (184)–(198), (203)–(256), Tables 1–2, Figures 3 and 6, and the public/mirror numeric claims were all checked. Every equation number in the assigned ranges appears in the tables above (some grouped when the same identity holds verbatim for a consecutive pair).
- **Confidence:** High for arithmetic, dimensions, local algebra, and numerical evaluations (SymPy/mpmath outputs shown). High for sign errors in Eqs. (147), (100), (112), (234), and the dimension errors in Eqs. (9)/(247). Medium for convention-dependent signs in Eqs. (112)–(115), (192), and the A↑/A↓ choices; the report states the exact convention assumed so the reader can re-evaluate. Medium for the interpretation of Eq. (166) as radiance vs. energy density; the formula is unambiguously standard \(u_\nu\), but the paper's terminology is inconsistent.
- **Gaps / inaccessible items:** (i) The paper does not provide numerical raw data or code for Figure 3 or Table 1; the Figure 3 scale factor is reconstructed from the printed axis and Planck formula, not from the plot's source data. (ii) Full X timeline is login-walled; public claims are taken from the captured mirror and `sources/cirnosad-claims.md`. (iii) C-01's “massive range of non-linear fields” and C-08's “two really stupid errors” do not specify a mathematical object/equation in the capture, so they are marked unsupported/unverifiable rather than assigned a fabricated formula. (iv) The paper's \(\rho_t\), \(|ψ|²\), \(n_s\), and carrier charge conventions are not uniquely specified; SYM-10 gives the alternative numerical factor under each convention rather than choosing one.
- **No claims of external experimental validation or peer review** are made here; this audit checks internal symbolic/numerical consistency only.

---

### Reproduction command summary

```sh
# Symbolic checks: see snippets in "Reproducibility"
/tmp/koro-venv/bin/python - <<'PY'
# ... snippets as above ...
PY
```

All code outputs quoted in this file were produced on 2026-12-24 with SymPy 1.14.0/Python 3.14.10; no output was fabricated.
