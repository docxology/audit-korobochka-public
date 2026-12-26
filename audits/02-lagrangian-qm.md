# Audit 02 — Lagrangian and wave-equation derivations

**Target:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461), Section 10, pp. 37–57, and §11.2 (London equation), pp. 61–66.

**Auditor scope:** Mathematical and conceptual validity only. Public claim IDs refer to `sources/cirnosad-claims.md`. Evidence labels: `[OBSERVED]` (directly seen/quoted in the artifact), `[DERIVED]` (my calculation/logic), `[INFERENCE]` (judgment), `[UNVERIFIED]` (not checkable from supplied evidence).

---

## 1. Bottom line

**Verdict: major defects; the central “most general second-order Lagrangian / no postulation / unique derivation” claim is not sustained.** The derivations are best read as a reconstruction of standard minimally coupled scalar Klein–Gordon theory, not as an independent derivation from the stated premises.

What survives algebraically, conditionally or after correction:

- The free complex-scalar Lagrangian (88) and the coupled Klein–Gordon equation (134) are algebraically the standard minimally coupled scalar Klein–Gordon system, once one accepts the assumptions and fixes the sign convention. Eq. (134) is correct given L (95)–(97) with \(g_2=g_1^2/4\) and \(g_3=0\).
- The nonrelativistic reduction (136)–(156) is the standard envelope expansion of Klein–Gordon theory in a **static electrostatic** background, up to an exact sign error in (147) that flips the sign of the potential in the final Schrödinger equation.
- The London/Proca form \(J_s=-(n_s q^2/m)A\), \(\nabla^2B=\mu_0 n_s q^2 B/m\), \(\lambda_L^2=m/(\mu_0 n_s q^2)\) follows **conditionally** from the \(A^2|\psi|^2\) term if one imports a rigid, neutral, constant-density superconducting condensate with zero phase gradient, and if the covariant sign error in (190) is ignored.
- The dimension-3/4 mixed-monomial list is complete only within a restricted basis (\(A_\mu,\psi,\psi^*\), at most one derivative per field, no explicit \(F\), linear/bilinear in \(\psi\), no nonlinear terms). It is not a “most general” Lagrangian.

What fails or is unsupported:

- The Klein–Gordon equation is put in by hand in (86)/(88) and then “recovered” by varying a Lagrangian reverse-engineered from it (F-01).
- The coupled Maxwell/Proca equation has an internal sign contradiction: (100)/(168)/(190) have the **wrong sign** for the \(A^2\) (mass) term relative to the variation of the stated Lagrangian and relative to (179)/(191) (F-02).
- The nonrelativistic reduction has an exact sign error in (147); Eq. (155) has the opposite potential sign from the nonrelativistic limit of the paper’s own Klein–Gordon equation with its stated covariant derivative (F-03).
- The London derivation imports the superconducting condensate, phase rigidity, constant \(n_s\), and the measured London relation; in the route actually written it solves for the coupling constants using those inputs, so it is a consistency check, not a postulation-free derivation (F-04).
- The “maximal coupling”/uniqueness claim omits gauge-invariant dimension-6 bilinear operators and relies on an undocumented dim-6 enumeration and an unsupported parity claim (F-05).
- Global \(U(1)\) phase invariance is conflated with local electromagnetic gauge invariance; the resulting \(g_2=g_1^2/4\) is exactly minimal coupling, so “no minimal coupling ansatz was needed” is misleading (F-06).
- There are additional exact sign errors in the Noether current/compatibility derivation (F-07), and the Schrödinger/London derivations rely on unstated approximation and mean-field assumptions (F-08, F-09).

These findings bear directly on public claims **C-12** (“unique low-energy limit of nonlinear electromagnetism”), **C-14** and **C-15** (“derived … without postulation”), and **C-16** (“most parsimonious possible derivation … deriving the Schrödinger equation from scratch”).

---

## 2. Itemized findings

### F-01 — Critical — The Klein–Gordon equation is an input, not a derived output; “most general second-order Lagrangian” is not established

**Evidence.**

- `[OBSERVED]` p. 41, immediately before (86): “The source-free Klein–Gordon equation has a form very similar to the wave equation for the potential field but exhibits a potential term (mass):” Eq. (86) is then written as a known equation.
- `[OBSERVED]` p. 41: “How does one express this as a Lagrangian? Consider the Euler-Lagrange equation in reverse: what Lagrangian would produce such dynamics?” and pp. 41–42: “The covariant form of the Klein–Gordon equation makes it easy to see what the Lagrangian should be …”.
- `[OBSERVED]` p. 1, abstract: “the most general second-order Lagrangian, yields—via physical constraints, electromagnetic gauge invariance, and internal consistency—the London and Klein–Gordon equations.”
- `[OBSERVED]` pp. 42–43: nonlinear terms are excluded because “The aim here is to determine the linear EOM for low-energy field–single-soliton interaction … The goal of finding a bilinear interaction precludes leaving nonlinear terms in any of the coupled systems.”
- `[OBSERVED]` p. 89: “one objection might be that a soliton solution was never actually produced. Fair …”.

**Analysis.** `[DERIVED]` The logical direction of §10.2–§10.4 is: assume KG (86) → construct \(L_e\) (88) by inspection so that Euler–Lagrange returns KG → add coupling → vary and recover a coupled KG equation. This is a valid consistency construction, but it is not a derivation of KG from Lorentz invariance plus a most-general Lagrangian. The kinetic and mass structure of \(L_e\) is fixed a priori by matching (86); the only genuinely constructed part is the coupling \(L_{\text{int}}\).

`[DERIVED]` The exclusion of nonlinear terms removes the very terms that could support a localized soliton. A free massive complex scalar in \(3+1\) dimensions has no stable localized static soliton (Derrick-type scaling; the paper itself cites Derrick on p. 16 and admits on p. 89 that no solution was produced). The “soliton wave equation” is therefore a linear effective equation for an unspecified background/collective mode, not the soliton’s own nonlinear equation. The abstract’s “most general second-order Lagrangian” is also not what is analyzed: the free quadratic structure is assumed, and the field content, derivative order, linearity and dimension cutoff are all restricted.

**Correction / next check.** Recast Section 10 explicitly as an effective-field-theory construction: state KG as the assumed free dispersion/kinetic term, then classify admissible couplings. If the soliton ontology is claimed, supply the nonlinear potential/background that produces the soliton and show that the linear KG equation is its low-energy collective-coordinate limit. Replace “most general” with the exact restricted class and list the restrictions; remove the “no postulation” framing for KG itself.

---

### F-02 — High — Sign inconsistency in the coupled Maxwell/Proca equation: (100)/(168)/(190) contradict the variation of (95)+(97) and the London sign in (179)/(191)

**Evidence.**

- `[OBSERVED]` Eq. (100), p. 48: \(\partial_\mu F^{\mu\nu}=g_1 j^\nu+2g_2A^\nu\psi^*\psi+g_3\partial^\nu(\psi^*\psi)\).
- `[OBSERVED]` Eq. (168), p. 61: \(\frac{1}{\mu_0}\partial_\mu F^{\mu\nu}=\kappa g_1 j^\nu+\frac{\kappa}{2}g_1^2A^\nu|\psi|^2\).
- `[OBSERVED]` Eq. (179), p. 64: \(\nabla\times B=\mu_0\!\left(\kappa g_1 j-\frac{\kappa}{2}g_1^2A\rho\right)\).
- `[OBSERVED]` Eq. (190), p. 65: \(\frac{1}{\mu_0}\partial_\mu F^{\mu\nu}=J^\nu+\frac{q^2}{m}\rho A^\nu\).
- `[OBSERVED]` Eq. (191), p. 66: \(\nabla\times B=\mu_0\!\left(\frac{q\chi}{m}j-\frac{q^2}{m}A\rho\right)\).

**Analysis.** `[DERIVED]` Varying \(L=L_f+\kappa L_{\text{int}}\) from (95), (97), with \(L_f=-F_{\mu\nu}F^{\mu\nu}/(4\mu_0)\) and \(L_{\text{int}}=g_1\frac{i}{2}A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)+g_2A_\mu A^\mu\psi^*\psi+g_3(\partial_\mu A^\mu)\psi^*\psi\), gives, with \(g_2=g_1^2/4\),

\[
\frac{1}{\mu_0}\partial_\mu F^{\mu\nu}
=\kappa\!\left(g_1j^\nu-\frac{g_1^2}{2}A^\nu\rho\right)
\quad (\text{for }g_3=0),
\]

not the \(+\) sign printed in (100)/(168). I verified the sign independently with SymPy: in a static 1D truncation \(L=(\partial_xA_0)^2/(2\mu_0)+g_2A_0^2\rho\), the Euler–Lagrange equation is

\[
\partial_x^2A_0=2\mu_0g_2\rho A_0,
\]

i.e. the covariant equation is \(\frac{1}{\mu_0}\partial_\mu F^{\mu 0}=-2g_2\rho A^0\), producing exponential screening; the paper’s \(+2g_2\) would produce \(\nabla^2A_0+\mu_0(2g_2\rho)A_0=0\), an oscillatory/anti-screened equation. The same sign error appears in the covariant Proca form (190): the correct mass term is \(-q^2\rho A^\nu/m\), not \(+\).

`[DERIVED]` By contrast, after lowering spatial indices, the correct variation gives exactly the minus sign in (179)/(191), and hence the standard London result (192)–(193). Thus the spatial vector equations (179)/(191) and the covariant equations (168)/(190) have inconsistent signs for the same \(A^2\) term. Eq. (169) inherits the wrong sign in its \(|\psi|^2\) term as well.

**Correction / next check.** Flip the sign of the \(A^2\) term in (100), (168), (169), and (190) (or define \(g_2\) with the opposite sign consistently throughout). Redo the variation and confirm that the static scalar sector screens, \(\nabla^2\phi=m_A^2\phi\), while the London vector equation retains its minus sign. Check the sign of the charge current in (42)/(168) against the \(q<0\) convention on p. 19, Eq. (6).

---

### F-03 — High — Exact sign error in the nonrelativistic reduction (147), and the final Schrödinger potential is sign-inconsistent with the stated Klein–Gordon/charge convention

**Evidence.**

- `[OBSERVED]` Eq. (147), p. 55: the operator acting on \(\Psi e^{-i\omega_0t}\) is printed as
  \[
  \left(\partial_t^2-ig_1\phi\partial_t-\frac{g_1^2\phi^2}{4}\right)\Psi e^{-i\omega_0t}
  =\left[\partial_t^2\Psi-i(2\omega_0+g_1\phi)\partial_t\Psi-\left(\omega_0-\frac{g_1\phi}{2}\right)^2\Psi\right]e^{-i\omega_0t}.
  \]
- `[OBSERVED]` Eq. (155), p. 56: \(-\frac{\hbar^2}{2m}\nabla^2\Psi+V\Psi=i\hbar\partial_t\Psi\), with \(V=q\phi\) and \(g_1=2q/\hbar\).
- `[OBSERVED]` Eq. (134), p. 53: \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\), with \(D_\mu\equiv\partial_\mu-iqA_\mu/\hbar\) in (135).
- `[OBSERVED]` p. 19, Eq. (6): \(q=-|e|\).

**Analysis.** `[DERIVED]` Direct expansion gives

\[
\left(\partial_t-i\frac{g_1\phi}{2}\right)^2\Psi e^{-i\omega_0t}
=e^{-i\omega_0t}\left[\partial_t^2\Psi-i(2\omega_0+g_1\phi)\partial_t\Psi-\left(\omega_0+\frac{g_1\phi}{2}\right)^2\Psi\right].
\]

SymPy confirms the coefficient is \(-(\omega_0+g_1\phi/2)^2\), not \(-(\omega_0-g_1\phi/2)^2\). Expanding the paper’s expression gives \(+\omega_0g_1\phi\Psi\), whereas the correct expansion gives \(-\omega_0g_1\phi\Psi\). The error propagates through (148), (150), (151), (153) and (154), flipping the sign of the potential term. The correct nonrelativistic limit of the paper’s own Eq. (134) with \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) is

\[
\left[-\frac{\hbar^2}{2m}\nabla^2-q\phi\right]\Psi=i\hbar\partial_t\Psi,
\]

i.e. \(V=-q\phi\), whereas (155) has \(V=+q\phi\). Equivalently, with metric \((+,-,-,-)\) and \(A_0=\phi/c\), the usual minimal coupling for charge \(q\) is \(D_\mu=\partial_\mu+iqA_\mu/\hbar\) (since \(p_\mu-qA_\mu=i\hbar D_\mu\)); the paper’s \(D_\mu=\partial_\mu-iqA_\mu/\hbar\) corresponds to the opposite charge sign. With \(q=-|e|\), (155) is the conventional attractive electron Schrödinger equation, but (134) then predicts the repulsive sign; one of the two conventions must be wrong.

**Correction / next check.** Choose one convention consistently:

- If keeping \(D_\mu=\partial_\mu-iqA_\mu/\hbar\), change (147) to \((\omega_0+g_1\phi/2)^2\); the reduced equation has \(V=-q\phi\). Then update (150)–(156) and §10.6/§11.2 accordingly.
- If keeping \(V=+q\phi\) and \(q=-|e|\) for an electron, use \(D_\mu=\partial_\mu+iqA_\mu/\hbar\), which flips signs in (128)/(134) and in the Maxwell source consistency.

Recheck the plane-wave dispersion: with (134) as printed, \(\omega\simeq mc^2/\hbar - q\phi/\hbar\) for constant \(\phi\), not \(mc^2/\hbar+q\phi/\hbar\). This is a direct [DERIVED] check independent of the expansion algebra.

---

### F-04 — High — The London equation is a conditional mean-field consistency check; superconducting assumptions and the measured \(\lambda_L\) relation are imported, contrary to “derived without postulation”

**Evidence.**

- `[OBSERVED]` p. 63: “applying nothing but 1800s mathematics and physical principles so far, the London equation has in actuality already been derived—it is the \(g_2\) term!”
- `[OBSERVED]` p. 64: “No reliance on such a theory is necessary”; “At some critical temperature \(T_c\) … the low-energy electrons begin to lock onto each other’s phases”; “there will be no macroscopic soliton density gradient or twist … \(\rho_t\) will be constant”.
- `[OBSERVED]` p. 65, Eq. (187): \(\lambda_L^2=\frac{m}{\mu_0n_sq^2}\), followed by “Substituting (184) and the above:” Eq. (188), \(\kappa g_1^2=\frac{2q^2}{m}\frac{n_s}{\rho_t}\Rightarrow\frac{2q^2}{m}\).
- `[OBSERVED]` p. 66: “The ‘un-derivable’ London equation was derived without any postulation.”
- `[OBSERVED]` p. 66, §11.2.3: “The coupling term \(g_1\) can be measured from the hydrogen spectrum after \(\chi\) is measured … If this were done, \(\kappa\) would be defined by the room-temperature condition, bypassing the entire London equation derivation.”

**Analysis.** `[DERIVED]` The \(A^2|\psi|^2\) term is the standard Proca/minimal-coupling mass term. With the correct spatial sign, static \(E=0\), constant \(\rho=n_s\), and \(\nabla\theta=0\), one obtains

\[
J_s=-\frac{n_sq^2}{m}A,\qquad
\nabla^2B=\frac{\mu_0n_sq^2}{m}B,\qquad
\lambda_L^2=\frac{m}{\mu_0n_sq^2}.
\]

So the functional London/Proca form follows conditionally and is equivalent to standard mean-field London/Anderson–Higgs physics. But the derivation as written imports:

1. a rigid, phase-coherent condensate with no phase gradient (\(\nabla\theta=0\)) and constant density \(\rho=n_s\), i.e. exactly the superconducting order-parameter assumptions, not derived from the single-soliton Lagrangian;
2. the spinless Cooper-pair identification (p. 64), without deriving pairing;
3. \(E=0\) in the bulk (p. 64), i.e. the observed infinite-conductivity/Meissner phenomenology;
4. the standard/measured London relation (187) as an input. Combining (175) (room-temperature Coulomb calibration, \(\kappa g_1=q\chi/m\)) with (184)+(187) gives \(g_1=2q/\chi\) and \(\kappa=\chi^2/(2m)\). Thus in the route written in §11.2.2 the London penetration depth is used to determine the coupling constants; the later London equation is then a consistency check, not an independent prediction;
5. no neutralizing positive-ion background. A uniform charged condensate with \(\rho=n_s\) and \(E=0\) is not a solution of Gauss’s law without a compensating background; Eq. (168)/(190) contains only the electron current/density.

`[INFERENCE]` §11.2.3 does outline an alternative where \(g_1\) is measured from hydrogen and \(\kappa\) from room-temperature Coulomb data, after which \(\lambda_L\) would be predicted. That would remove the direct fit to (187), but it is only a one-paragraph assertion; no hydrogen calculation is supplied in §11.2.3, and the condensate assumptions (1)–(3) remain imported. Therefore “derived without any postulation” is not supported.

**Correction / next check.** Recast §11.2 as a conditional mean-field derivation/consistency check, explicitly listing the condensate, neutrality and phase-rigidity assumptions and citing the Anderson–Higgs/Proca mapping. Do not use the measured \(\lambda_L\) relation (187) as an input while calling the result unpostulated; either derive \(g_1,\kappa\) independently (and show the hydrogen route) or present the London relation as an independent consistency check. Add a neutralizing background to the Maxwell equation and fix the sign in (190).

---

### F-05 — High — “Maximal coupling” and the dimension cutoff are heuristic and non-exhaustive; dimension-6 gauge-invariant bilinear operators and parity/CPT checks are missing

**Evidence.**

- `[OBSERVED]` p. 44: Eq. (90) assigns orders \([A_\mu]=1,\ [\psi]=1,\ [\partial_\mu]=1,\ [F]=2\), then says “Is this a unique choice? No upper limit exists … As the dimension of charge has no concrete definition, the approach remains mainly heuristic.”
- `[OBSERVED]` p. 51: “Dimension 6 is interesting … Overall, 7 monomials survive the selection rules and combine into 4 terms, with 3 new independent parameters … Repeating the procedure by hand is impractical, so software was developed to investigate the forms.”
- `[OBSERVED]` p. 52: “From dimension 7 onward, there are only monomials that leave behind nonlinear terms in one of the PDEs, so the search ends there.”
- `[OBSERVED]` p. 45: “Only 6 possible monomials exist with dimension 3, and 10 possible monomials with dimension 4.”

**Analysis.** `[DERIVED]` The dimension-3 and dimension-4 lists are complete only for scalar monomials built from \(A_\mu,\psi,\psi^*\) with at most one derivative per field, no explicit \(F_{\mu\nu}\), and no nonlinear \(\psi\) terms. That restricted list is not a “most general” basis; nonlinear \(\psi^4\) (dimension 4) and \(F\)-dependent operators are excluded by fiat, and at dimension 6 gauge-invariant, Lorentz-scalar, \(U(1)\)-invariant bilinear operators certainly exist, e.g.

\[
F_{\mu\nu}F^{\mu\nu}\,\psi^*\psi,\qquad
F_{\mu\nu}\tilde F^{\mu\nu}\,\psi^*\psi,\qquad
A_\mu A^\mu\,\partial_\nu\psi^*\partial^\nu\psi,
\]

with the first two dimension \(2+2+1+1=6\) and the third \(1+1+2+2=6\). If the author intends to exclude operators quadratic in \(F\) by “bilinear in \(F\) and \(S_e\)”, that restriction is not stated precisely, and it would still need to be reconciled with the retained \(A^2|\psi|^2\) term. The paper gives no list, code, or derivation of the claimed “7 monomials / 4 terms / 3 parameters”; this specific count is `[UNVERIFIED]` from the supplied artifact.

`[DERIVED]` The statement that only nonlinear monomials remain from dimension 7 onward is also not established: gauge-invariant bilinear operators with additional derivatives and \(A\) factors (e.g. derivative generalizations of \(F^2|\psi|^2\), or \(A\)-current couplings at higher dimension) are not obviously absent, and no operator-basis proof is given. The dimension-5 “parity restrictions” claim (p. 51) is unsupported: no parity transformation for \(\psi\) or \(A\) is defined, and no CPT analysis appears in Section 10.

**Correction / next check.** Define a complete EFT operator basis and symmetry requirements (Lorentz, local \(U(1)\), \(C/P/T\), linearity in \(\psi\), derivative order, and whether \(F^2|\psi|^2\) is to be excluded). Enumerate all operators through dimension 6, including the \(F\)-dependent classes above, and publish the enumeration code/list. Then either include the induced corrections or state the cutoff and suppression explicitly. Remove “maximal/unique” until the basis is exhaustive.

---

### F-06 — High — Global phase symmetry, local gauge invariance, and minimal coupling are conflated; the final Lagrangian is minimal coupling with a compensating phase transformation never stated

**Evidence.**

- `[OBSERVED]` p. 45: “The class of all transformations \(A\to A+\partial_u\lambda\) must produce the same physics”.
- `[OBSERVED]` p. 46: “any combination of monomials sensitive to this overall phase shift cannot participate in the Lagrangian … This proves that all six dimension-3 monomials are eliminated together.”
- `[OBSERVED]` p. 51: “A significant result emerges that is identical to what arises from the postulation of ‘local U(1) symmetry’ …”
- `[OBSERVED]` p. 53: “No ‘minimal coupling’ ansatz was needed here; the result was reached through pure deduction.”
- `[OBSERVED]` Eq. (121), p. 51: \(g_2=\frac14g_1^2,\ g_3=0\); Eq. (134), p. 53: \(D_\mu D^\mu\psi+\frac{m^2c^2}{\hbar^2}\psi=0\), with \(D_\mu=\partial_\mu-i\frac{g_1}{2}A_\mu\).

**Analysis.** `[DERIVED]` The dimension-3 elimination uses invariance under the **global** phase shift \(\psi\to e^{i\alpha}\psi\) (the “\(\theta_0\) gauge”), not local electromagnetic gauge invariance \(A\to A+\partial\lambda\). The retained terms \(A^2|\psi|^2\) and \(A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)\) are not separately gauge invariant. With \(g_2=g_1^2/4\) and \(g_3=0\), the full combination is exactly

\[
L_{\text{kin+coup}}
=\left(\partial_\mu+\frac{i g_1}{2}A_\mu\right)\psi^*
\left(\partial^\mu-\frac{i g_1}{2}A^\mu\right)\psi,
\]

which is invariant under

\[
\psi\to e^{i g_1\lambda/2}\psi,\qquad A_\mu\to A_\mu+\partial_\mu\lambda.
\]

The paper never states this compensating transformation and instead argues via the non-gauge-invariance of \(\partial_\nu(A^\nu\rho)\) that \(g_2=g_1^2/4\) is forced. Thus the final Lagrangian is gauge invariant only as a whole, and the condition \(g_2=g_1^2/4,\ g_3=0\) is precisely the minimal-coupling relation. Calling this “no minimal coupling ansatz” is misleading: the compatibility/gauge argument constructs minimal coupling, it does not derive a new coupling from independent principles. If local \(U(1)\) invariance had been imposed as an axiom, \(g_2\) and \(g_3\) would have been fixed immediately.

**Correction / next check.** Separate the global \(\theta_0\) symmetry from local gauge invariance; write down the compensating transformation and verify the invariance of the full \(L\) term by term. Acknowledge that the result is standard minimal coupling in disguise, and state whether local gauge invariance is a postulate or a derived consistency condition.

---

### F-07 — Medium — Sign errors in the Noether current and compatibility algebra (112)–(115); the final \(g_2\) survives only by cancellation with the Maxwell sign error

**Evidence.**

- `[OBSERVED]` Eq. (112), p. 50: \(j_N^\mu=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)+g_1A^\mu\rho\).
- `[OBSERVED]` Eq. (114), p. 50: \(g_1\partial_\mu j^\mu=-\frac12g_1^2\partial_\mu(A^\mu\rho)\).
- `[OBSERVED]` Eq. (115), p. 50: \(\left(2g_2-\frac12g_1^2\right)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\).

**Analysis.** `[DERIVED]` With \(L_{\text{int}}=g_1\frac{i}{2}A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)+g_2A^2\rho\), the momenta are \(\Pi^\mu=\partial^\mu\psi^*+\frac{i}{2}g_1A^\mu\psi^*\) and \(\Pi^{*\mu}=\partial^\mu\psi-\frac{i}{2}g_1A^\mu\psi\). Therefore

\[
j_N^\mu=i(\Pi^\mu\psi-\Pi^{*\mu}\psi^*)
=i(\psi\partial^\mu\psi^*-\psi^*\partial^\mu\psi)-g_1A^\mu\rho,
\]

i.e. the **minus** sign in the \(g_1A^\mu\rho\) term; SymPy confirms the coefficient of \(A\psi^*\psi\) is \(-g_1\). Consequently \(\frac{g_1}{2}j_N^\mu=g_1j^\mu-\frac12g_1^2A^\mu\rho\), and current conservation gives \(g_1\partial_\mu j^\mu=+\frac12g_1^2\partial_\mu(A^\mu\rho)\), opposite to (114).

`[DERIVED]` The Maxwell equation from the same \(L\) has \(-2g_2\) rather than \(+2g_2\) (F-02). Substituting the correct signs into the corrected continuity equation yields, up to an overall sign, the same condition \(\left(2g_2-\frac12g_1^2\right)\partial_\nu(A^\nu\rho)+g_3\Box\rho=0\). Thus the final \(g_2=g_1^2/4,\ g_3=0\) is correct, but the intermediate printed derivation is wrong in two compensating places. The cancellation validates the final minimal-coupling value only if one redoes the derivation with consistent signs.

**Correction / next check.** Correct the sign in (112) and (114); rederive (115) from the corrected Maxwell equation (F-02) and Noether current; state explicitly that the two sign errors cancel in the final \(g_2\). Check the \(g_3\) elimination with the corrected continuity equation.

---

### F-08 — Medium — The Schrödinger “derivation” is a restricted envelope/electrostatic expansion, not a general derivation; the dropped \(g_2/A^2\) term is leading order for magnetic fields

**Evidence.**

- `[OBSERVED]` p. 54: “The complete magnetic field and potential coupled Schrödinger equation could be recovered, but only the electrostatic one is needed for present purposes—the one most people are familiar with. So to simplify matters, take \(A^\mu=(\phi/c,0)\).”
- `[OBSERVED]` Eq. (138), p. 54: \(\psi(x,t)=\Psi(x,t)e^{-i\omega_0t}\).
- `[OBSERVED]` footnote 38, p. 54: “The spurious negative ‘energy’ solutions of the Klein–Gordon equation are ignored.”
- `[OBSERVED]` Eq. (152), p. 55: “the terms that lack a \(\omega_0\) prefactor are eliminated”; p. 55: “Dimensional analysis justifies this especially for the second-order derivative in time.”
- `[OBSERVED]` p. 56: “The next-order term vanishes under the non-relativistic approximation (i.e. the \(g_2\) or \(g_1^2\) term as it eventually appears).”

**Analysis.** `[DERIVED]` The reduction uses (i) a single positive-frequency carrier \(\Psi e^{-i\omega_0t}\) and discards the negative-frequency branch; (ii) a static electrostatic potential \(A_0=\phi/c,\ \mathbf A=0\), ignoring the magnetic vector potential; (iii) the assumption \(\partial_t\phi=0\) (otherwise the expansion of \((\partial_t-i g_1\phi/2)^2\) has an extra \(-ig_1(\partial_t\phi)\) term); (iv) \(\Psi''\) and all \(O(\omega_0^{-1})\) terms dropped, requiring \(|q\phi|\ll mc^2\); and (v) identification \(\chi=\hbar,\ g_1=2q/\chi,\ V=q\phi\).

Thus (155) is standard only in the static electrostatic nonrelativistic limit. It is not a derivation of the general Schrödinger equation with an electromagnetic vector potential. More importantly, the dropped \(g_1^2\phi^2/4\) term is the \(A^2|\psi|^2\) term; for a magnetic field \(\nabla\times\mathbf A\ne0\), the nonrelativistic minimal-coupling kinetic term \((\mathbf p-q\mathbf A)^2/(2m)\) contains \(q^2\mathbf A^2/(2m)\) at leading order, and this term is essential for gauge invariance and for the London/Meissner derivation. The claim that the \(g_2\) term “vanishes under the non-relativistic approximation” is therefore false in general; it is suppressed only in the electrostatic scalar-potential sector.

**Correction / next check.** Derive the general nonrelativistic limit with \(\mathbf A\ne0\) and time-dependent \(\phi\), retaining the \(q^2\mathbf A^2/(2m)\) term and the \(\dot\phi\) term; show the resulting electromagnetic Schrödinger/Pauli-free equation. State explicitly the static-electrostatic, moderate-potential, single-carrier envelope approximations and their error order. Distinguish an external potential from a self-consistent field.

---

### F-09 — Medium — §10.6 “bilinear property” and “\(g_2\) vanishes” hold only for an external static electrostatic potential; \(L_{\text{int}}\) is cubic/quartic and the self-consistent system is nonlinear

**Evidence.**

- `[OBSERVED]` p. 56, Eqs. (157)–(159): \(L_S\equiv i\partial_t+\frac{\chi}{2m}\nabla^2\), \(L_S\Psi=0\), and \(L_S\Psi=\frac12g_1\phi\Psi\) “to couple this wave equation with a space-varying electrostatic source”.
- `[OBSERVED]` p. 56: “The next-order term vanishes under the non-relativistic approximation (i.e. the \(g_2\) or \(g_1^2\) term as it eventually appears).”
- `[OBSERVED]` p. 57: “multi-body interaction is another class of problem and the bilinear property fails.”
- `[OBSERVED]` Eq. (97), p. 47: \(L_{\text{int}}\) contains \(A^\mu(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)\) (cubic in fields) and \(A_\mu A^\mu\psi^*\psi\) (quartic).

**Analysis.** `[DERIVED]` Eq. (159) follows algebraically from (156) (up to the F-03 sign): \(i\partial_t\Psi+\frac{\chi}{2m}\nabla^2\Psi=\frac12g_1\phi\Psi\). However, this is linear only because \(\phi\) is treated as a **fixed external** source. In the full theory, \(\phi\) is determined by Maxwell’s equation with source \(|\psi|^2\), making the coupled system nonlinear even for one soliton. The Lagrangian terms are not bilinear in the strict sense: \(A^2|\psi|^2\) is quartic and \(A\psi^*\partial\psi\) is cubic. The “bilinear property” is therefore a statement about the single-particle Schrödinger equation with a prescribed potential, not about the EM–soliton field theory. Also, the statement that the \(g_2\) term vanishes is limited to the electrostatic \(O(\omega_0^{-1})\) expansion (F-08); in the magnetic case it contributes at leading order.

**Correction / next check.** Define “bilinear” precisely (bilinear in what variables?) and distinguish external-source linearity from self-consistent nonlinearity. Retain the \(A^2\) term in the general nonrelativistic equation. Do not present the \(g_2\) term as generally vanishing.

---

### F-10 — Medium — The dimensional/power-counting scheme is heuristic and not consistently applied to \(\psi\) and \(\kappa\)

**Evidence.**

- `[OBSERVED]` p. 43: “Upon coupling, however, \(\psi\) acquires a unit of the square root of charge density, which complicates classification; the value 1 is taken for consistency.”
- `[OBSERVED]` p. 44, Eq. (90): \([A_\mu]:1,\ [\psi]:1,\ [\partial_\mu]:1,\ [F]:2\), followed by “the approach remains mainly heuristic.”
- `[OBSERVED]` Eq. (98), p. 47: \(L=L_f+\kappa(L_e+L_{\text{int}})\); Eq. (189), p. 65: \(\kappa=\chi^2/(2m)\).

**Analysis.** `[DERIVED]` The assignments \([A]=1,\ [\psi]=1,\ [\partial]=1,\ [F]=2\) are the standard mass dimensions of a 4D scalar and vector field in natural units (\(c=\hbar=1\)). But the prose “square root of charge density” is not consistent with \([\psi]=1\): the \(U(1)\) Noether current \(j_\mu=i(\psi^*\partial_\mu\psi-\psi\partial_\mu\psi^*)\) has dimension 3, while \(\psi^*\psi\) has dimension 2. The cutoff argument is therefore a heuristic EFT power-counting choice, not a derivation. In addition, the dimensions of \(\kappa\) are never tracked: if \(L_e\) and \(L_{\text{int}}\) are both order 4 under (90), then \(\kappa\) in (98) must be dimensionless, whereas \(\kappa=\chi^2/(2m)\) in (189) is not shown to be dimensionless under the same convention (with \([\chi]=0\) from \(E=\chi\omega\) and \([m]=1\), it has order \(-1\)). This may reflect a rescaling/unit choice, but the paper does not state it, so the relation between the dimension-4 cutoff and physical energy suppression is not established.

**Correction / next check.** Use explicit EFT normalization: state \([\psi]\), the normalization of the kinetic term, and write operators as \(c_i/\Lambda^{d-4}\mathcal O_i\). Check that \(\kappa\), \(g_1\) and \(g_2\) carry the advertised dimensions. Replace “square root of charge density” with the actual current normalization or define the charge density separately.

---

### F-11 — Medium — “Unique non-dissipative second-order PDE” is not proved; the exclusions are phenomenological and the dispersion relation already encodes Klein–Gordon

**Evidence.**

- `[OBSERVED]` p. 5, outline: “the Klein–Gordon equation emerges as the unique non-dissipative second-order PDE linear in both electromagnetic and wave domains.”
- `[OBSERVED]` pp. 43–44: “The source-free Klein–Gordon equation is the unique linear, local, stable, low-energy, source-free equation that obeys the soliton dispersion relations \(E=\chi\omega,\ p=\chi k\) and \(E^2=p^2c^2+m^2c^4\) when the field vanishes everywhere.”
- `[OBSERVED]` p. 42: the terms \(2\epsilon(\psi^2+(\psi^*)^2)\) and \(\eta^2(\partial_\mu\psi\partial^\mu\psi+\partial_\mu\psi^*\partial^\mu\psi^*)\) are excluded because they produce “two effective dispersion relations” / “two particles”, and \(\lambda\psi^*\psi(\psi+\psi^*)\) is excluded as nonlinear.
- `[OBSERVED]` p. 44: “Adding any terms would, intuitively, violate the relation derived from Lorentz invariance alone. Here, however, reliance falls not on intuition but on absolute mathematical certainty.”

**Analysis.** `[DERIVED]` The uniqueness statement is a theorem only within a narrow class: linear, local, Hermitian, quadratic in \(\psi\), at most first derivatives, with a single positive-frequency massive dispersion and no additional real/imaginary mass splitting. Within that class, the free KG Lagrangian is the standard unique option up to field redefinition and total derivatives. But:

- the \(\epsilon\) and \(\eta\) terms are excluded by requiring a single observed dispersion/stable particle, which is a physical premise (not a consequence of Lorentz invariance alone);
- “stable” and “non-dissipative” are not defined mathematically;
- the condition \(E^2=p^2c^2+m^2c^4\) already is the KG dispersion, so “obeys the soliton dispersion relations” encodes the answer rather than deriving it;
- higher-derivative or nonlocal equations can be non-dissipative and second order in some variables; excluding them requires the separate Ostrogradsky/locality assumptions.

Thus the phrase “absolute mathematical certainty” overstates what is proved.

**Correction / next check.** State the precise class of Lagrangians/PDEs, prove the uniqueness theorem within that class, and distinguish physical selection criteria (single dispersion, stability) from mathematical consequences of Lorentz invariance. Define “non-dissipative” and “stable” or drop the adjectives.

---

### F-12 — Low — Transcription and conceptual defects

**Evidence and analysis.**

- `[OBSERVED]` Eq. (100), p. 48 omits the factors \(1/\mu_0\) and \(\kappa\) that are present in the correctly scaled Maxwell equation (168), p. 61. It appears schematic, but it is presented as the Maxwell equation after adding \(L_f+\kappa(L_e+L_{\text{int}})\); the normalization should be stated.
- `[OBSERVED]` Eq. (185), p. 65: “The solution then, at some boundary at \(z=0\) is: \(B_z=B_0e^{-x/\lambda_L}\).” The normal coordinate is \(x\) while the boundary is specified as \(z=0\); likely a typo.
- `[OBSERVED]` Eq. (128), p. 53 substitutes \(\chi=\hbar\) and \(g_1=2q/\hbar\) before those are “determined experimentally”; the text acknowledges “the temptation … proves irresistible,” so this is a presentation-order issue, not hidden circularity by itself.
- `[OBSERVED]` p. 45: “these create the same inhomogeneous conditions as before, though a gauge choice on \(A\) can remove them”. A gauge transformation \(A\to A+\partial\lambda\) cannot generally remove an \(A_\mu A^\mu\psi\) term unless the field strength vanishes; the dimension-3 terms are actually eliminated by the global \(\theta_0\) phase symmetry, not by a gauge choice on \(A\).
- `[OBSERVED]` p. 40: “No local Lagrangian suffices—none in which energy depends only on the canonical coordinate value being integrated over.” This is contradicted by the local Maxwell Lagrangian \(L_f=-\frac{1}{4\mu_0}F_{\mu\nu}F^{\mu\nu}\) in (79)/(82) and by the remainder of Section 10; the nonlocal Wheeler–Feynman action (80) is then abandoned and plays no role in the derivation.
- `[DERIVED]` The algebraic identities (92)–(94) are correct product-rule identities; the expansion (99) of \(F^2\) is correct up to the displayed total derivative; the \(D^2\) expansion giving (128)/(134) is correct. The factors \(\chi/(2m)\) in (151), the multiplication by \(\chi\) in (154), and the final prefactors in (155) are algebraically correct once the sign error in (147) is fixed; the nonrelativistic chain’s factor/sign defect is the \((\omega_0\mp g_1\phi/2)^2\) sign in F-03, not a missing factor of \(2m\) or \(\chi\).

**Correction / next check.** Fix the normalization/typos, clarify that (100) is unscaled and (168) is the actual equation, and remove the inaccurate “gauge can remove” and “no local Lagrangian” statements or explain their intended restricted meaning.
These checks confirm that the central problems are not random algebra but the assumptions and the signs identified above.

---

## 3. Derivation status summary

| Derivation | Location | Status | Reason |
|---|---|---|---|
| Point-particle action / nonrel limit | §10.1, pp. 37–38, Eqs. (68)–(74) | **Valid** (standard, conditional) | Standard invariant-interval point-particle action; \(\alpha=mc\) from Newtonian limit. Assumes point particle and no internal degrees of freedom. |
| Free Klein–Gordon Lagrangian | §10.2, pp. 41–42, Eqs. (86)–(88) | **Circular / assumed** (algebra valid) | \(L_e\) is reverse-engineered from the already-written KG equation (86); variation recovers (86). Not an independent derivation. |
| Dimension-3/4 mixed monomials | §10.3.1–10.3.2, pp. 45–47 | **Conditional complete** | Complete only in the restricted basis \(A,\psi,\psi^*\), first derivatives, no explicit \(F\), linear/bilinear; not “most general.” |
| Compatibility / Noether conditions | §10.3.3, pp. 48–51, Eqs. (101)–(121) | **Wrong as printed; final condition correct by cancellation** | Maxwell sign error (F-02) and Noether sign error (F-07) cancel in (115), giving \(g_2=g_1^2/4,\ g_3=0\). |
| Coupled Klein–Gordon equation | §10.4, pp. 52–53, Eqs. (122)–(135) | **Algebraically valid conditional; sign convention inconsistent** | Eq. (134) is standard minimally coupled KG once \(g_2=g_1^2/4,\ g_3=0\); but its \(D\) sign gives \(V=-q\phi\), opposite to (155); also assumes minimal-coupling structure from compatibility. |
| Coupled Maxwell equation | §10.3.2/§11.2, pp. 47–48, 61, 65, Eqs. (100), (168), (190) | **Wrong sign** | \(+2g_2\) in (100)/(168) and \(+q^2/m\) in (190) contradict the variation of the stated \(L\) and the spatial equations (179)/(191). |
| Schrödinger equation | §10.5, pp. 54–56, Eqs. (136)–(156) | **Conditional; exact sign error** | Valid standard nonrel limit in static electrostatic, moderate-potential, single-carrier approximation after correcting (147) and the charge convention; final potential sign inconsistent as printed (F-03). |
| Bilinear property | §10.6, pp. 56–57, Eqs. (157)–(159) | **Conditional / external-source only** | Algebra follows (156) (with its sign); only for fixed external potential; \(g_2\) term does not vanish generally. |
| London equation | §11.2, pp. 61–66, Eqs. (176)–(193) | **Conditional / circular in the route written** | Standard Proca/London form follows from \(A^2\lvert\psi\rvert^2\) with imported condensate, phase rigidity, constant \(n_s\), \(E=0\), neutral background, and (in §11.2.2) measured \(\lambda_L\) relation; not “without postulation.” |
| “Unique non-dissipative” / “maximal coupling” | §10.3.4, pp. 51–52; outline p. 5 | **Not established** | Restricted class, heuristic cutoff, unverified dim-6 enumeration, omitted gauge-invariant operators, undefined parity/CPT and stability criteria. |

---

## 4. Compact dependency map

```
Earlier, outside Section 10 (assumed as premises):
  c, metric (+,-,-,-), complex scalar ψ=√ρ e^{iθ}
  χ (later ℏ): E=χω, p=χk, E²=p²c²+m²c⁴
  j^μ = i/2(ψ∂^μψ* − ψ*∂^μψ), J^μ = (qχ/m) j^μ, q=-|e| (p.19)
  Maxwell ∂μF^{μν}=μ0 J^ν; ψ sourced by soliton ontology
        │
        ▼
§10.1  point-particle action S=−α∫ds → L=−mc²√(1−v²/c²), α=mc
        │  (assumes invariant-interval point particle; no internal modes)
        ▼
§10.2  known KG (86) ──reverse-engineered──► L_e (88)
        │  (assumes free KG, linear complex scalar, mass m, χ; no nonlinearity)
        ▼
§10.3  monomial search over A,ψ,ψ* up to order 4
        │  assumes: Lorentz scalar, local, ≤1 derivative/field,
        │  linear/bilinear in ψ, global U(1) θ0, heuristic cutoff 4
        ├─ eliminate dim3 by θ0
        ├─ dim4: keep A²|ψ|², (∂·A)|ψ|², current term
        ├─ compatibility (with F-02/F-07 sign errors) → g3=0, g2=g1²/4
        └─ local gauge invariance is invoked but compensating ψ phase not written
        ▼
§10.4  L = L_f + κ(L_e + L_int), g1=2q/ℏ
        │  variation w.r.t ψ* → KG (128)/(134) (standard minimal coupling)
        │  assumes g2,g3 from compatibility; ℏ,q already substituted
        ▼
§10.5  KG + carrier ansatz ψ=Ψ e^{−iω0t}, static electrostatic A0=φ/c
        │  assumes: single positive-frequency branch, moderate potential,
        │  drop Ψ'', drop O(ω0^{-1}) (incl. g2/A²), χ=ℏ, g1=2q/χ, V=qφ
        ├─ sign error in (147) → flips V sign relative to (134)
        ▼
§10.6  L_S=i∂t+χ/(2m)∇², L_SΨ=½g1φΨ (external potential only)
        │
        ▼
§11.2  Maxwell with A² + room-temp Coulomb calibration (175): κg1=qχ/m
        │  superconducting E=0, phase lock ∇θ=0, constant ρ=n_s,
        │  Cooper-pair spinless assumption, Eq. (187) λ_L²=m/(μ0 n_s q²)
        ├─ (184)+(187) → κg1²=2q²/m → g1=2q/χ, κ=χ²/(2m)
        ├─ (179)/(191) spatial signs → London J_s, λ_L
        └─ (190) covariant sign inconsistent; no neutralizing background
        ▼
§11.3  flux quantization [not completed in artifact]
```

---

## 5. Coverage, unverified points, and confidence

**Covered.** All of Section 10 (pp. 37–57) and §11.2 (pp. 61–66), including the equations below Eq. (134) and the London derivation through (193). Extracted both layout text and raw PDF; ran standalone SymPy checks in an ephemeral environment (no repository checks or git commands). Only this assigned output file was edited.

**SymPy checks performed.**

- Eq. (147): actual coefficient of \(\Psi\) is \(-(\omega_0+g_1\phi/2)^2\), confirming the sign error.
- Noether current from \(L_{\text{int}}\): coefficient of \(A\psi^*\psi\) is \(-g_1\), confirming the sign error in (112).
- Static Maxwell variation from \(L_f+L_{\text{mass}}\): E-L yields \(\partial_x^2A_0=2\mu_0g_2\rho A_0\), confirming the covariant sign should be \(-2g_2\rho A^0\), opposite to (168)/(190).
- Expansion of \(D_\mu D^\mu\psi\) with \(D_\mu=\partial_\mu-iqA_\mu/\hbar\): confirms Eq. (128)/(134) expansion terms \(-2iqA^\mu\partial_\mu\psi-iq(\partial_\mu A^\mu)\psi-q^2A^2\psi/\hbar^2\).
- Product-rule identities (92)–(94) and the \(F^2\) expansion (99) were checked algebraically; they are correct up to total derivatives.

**Unverified / not checked.**

- `[UNVERIFIED]` The claimed dimension-6 enumeration (“7 monomials … 4 terms … 3 independent parameters,” p. 51) and the dimension-5 parity claim; no list, code, or derivation is supplied in the artifact.
- `[UNVERIFIED]` Whether the earlier §§7–9 derivation of \(E=\chi\omega\), \(p=\chi k\), and \(E^2=p^2c^2+m^2c^4\) is valid; those are taken as premises here (out of assigned scope).
- `[UNVERIFIED]` The full §11.2.1 room-temperature empirical derivation beyond the algebra of (173)–(175); the room-temperature averaging/decoration assumptions were not independently tested.
- `[UNVERIFIED]` External literature/novelty of the claimed “no postulation” route; no independent peer review or replication was accessed.
- `[OBSERVED, via register]` Public claim wording is taken from `sources/cirnosad-claims.md`; direct X access was login-walled in the capture and was not re-queried.

**Confidence.**

- **High** for the exact algebraic/sign findings F-02, F-03, F-06, F-07 and for the structural reading F-01 (direct equation comparisons and SymPy checks).
- **High** for F-04’s textual claim that superconducting assumptions and (187) are imported; **medium** for the judgment that this makes the route circular, because §11.2.3 offers an alternative calibration route (though only as an assertion).
- **Medium** for F-05/F-11’s incompleteness conclusions: the specific dim-6 count is unverified, but the omission of gauge-invariant dim-6 operators and the heuristic nature of the cutoff are directly observable.
- **Medium** overall on charge/sign interpretation: the paper’s index placement and \(q\) convention are loose; however, the internal contradiction between (134) and (155), and between (168) and (179)/(191), is independent of any single convention once the paper’s own stated definitions are used.
- **Low** for any claim about the exact number of higher-dimension operators or the author’s intended normalization of \(\kappa\), for the reasons above.
