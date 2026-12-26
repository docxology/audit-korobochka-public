# 16 — Second-Pass Gap Hunt: *Relativistic Soliton Mechanics*

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; DOI `10.5281/zenodo.18109461`; 104-page draft, 31 Dec 2025). **Companion public record:** X `@cirnosad` root `2001336739877830780` and Bluesky mirror `@cirnosad.bsky.social`.
**Task:** Second-pass independent gap hunt over the whole paper and the first-wave audits `00`–`08` plus `RED_TEAM_AUDIT.md`. Read the paper and existing audits; independently verify suspect equations and audit statements; find issues not covered or only partially covered.
**Output:** this file only. No repository checks, tests, linters, formatters, git commands, or edits to other files were performed.
**Evidence labels:** `[OBSERVED]` = directly quoted/seen in the paper or an existing audit; `[DERIVED]` = independent algebra/logic/numeric check; `[INFERENCE]` = calibrated judgment; `[UNVERIFIED]` = not accessible/confirmed.

---

## 1. Bottom line

**The first-wave verdict survives unchanged: NO-GO on the advertised derivation of quantum mechanics, the electron soliton, the fine-structure constant, or the public “no postulates / first derivation” claims.** This second pass found no new soliton solution, no new empirical validation, and no rescue of the central identifications. It did find additional independent defects that the first wave either did not state or stated only in partial form:

1. **The entire dimension-3/dimension-4 Lagrangian-uniqueness proof is computed in the wrong field normalization (GAP-01, Critical).** Because Eqs. (33) and (37) set \(\int |\psi|^2d^3x=1\), the actual scalar has mass dimension \([\psi]=3/2\) in natural units, not 1. Every term of \(L_e\) and the paired \(L_{\rm int}\) terms has dimension 5 before the overall \(\kappa\); the single-\(\psi\) “dimension-3” list has half-integer dimension \(7/2\). The claimed operator basis/order cutoff is therefore not a well-defined 4D EFT basis, and the “unique” derivation in §10.3 is invalid independently of the already-noted heuristic cutoff.
2. **The effective complex scalar \(\psi\) is never derived from the electromagnetic field \(\Phi\), and its stress-energy tensor is never matched to the electromagnetic \(T^{00}\) used to define \(\rho\), energy, and momentum (GAP-02).** The paper moves from an unknown unified field \(\Phi\) (Eq. 75) to an independent complex Klein–Gordon field \(L_e\) (Eq. 88) by assertion, then multiplies it by \(\kappa=\chi^2/(2m)\). There is no collective-coordinate derivation, no equality of energy densities, and no derivation of the soliton mass \(m\) from the field.
3. **The model has no antiparticle/positron sector and cannot implement its own pair-creation/annihilation requirement (GAP-03).** Negative-frequency Klein–Gordon modes are dismissed as “spurious” (p. 54 n. 38), while §4 requires \(\gamma\gamma\to e^-e^+\) and §5.4/§11.7 rely on an “anti-soliton” with opposite vorticity. No antiparticle soliton, charge conjugation, or annihilation channel is constructed.
4. **The derived theory is a complex scalar (spin-0, bosonic) EFT, not a theory of spin-1/2 fermions (GAP-04).** “Spin is outside scope” is not merely an omitted topic: the scalar Lagrangian has no spinor/SU(2) representation, and the single “solitons pass through each other with a phase shift” sentence does not supply Fermi–Dirac exchange statistics, the Finkelstein–Rubinstein topological spin sector, or Pauli exclusion.
5. **Electric charge quantization is not derived from topology or from any quantized winding; \(q\) remains a free continuous coupling (GAP-05).** The normalized wavefunction fixes \(\int\rho d^3x=1\), so the total charge is \(q\int\rho=q\) by construction, independent of any phase winding. The global \(U(1)\) Noether charge and the \(S^1\) phase winding are different quantities, and the promised flux-sector connection is an empty placeholder.
6. **The full nonlinear theory’s Lorentz covariance, no-signaling, unitarity, and energy conditions are not established (GAP-06).** The unknown nonlocal stabilizing force that is said to bypass Derrick’s theorem has no action, kernel, retarded prescription, Hamiltonian, or positivity proof. The local \(L_e+L_{\rm int}\) is Lorentz-covariant, but the nonlocal sector needed for stability is not; “causality goes unpostulated” and “possibly non-causal” sit directly against the advertised Lorentz-invariant ontology.
7. **The Compton-scattering section contains independent mathematical/sign defects beyond the already-known missing \(2\pi\) in Eq. (234):** the initial-state phase \(e^{-i\omega_0t}\) is opposite to §8.2 and, through Eq. (48), reverses the sign of \(J^0\) (electron → positron-like charge); the mixing ansatz \(a_1,a_2\) is not normalized at \(|a_1|^2=|a_2|^2=1/2\) and its current formula omits \(\partial a_{1,2}\); \(S^\mu=(\omega_0+\omega,\mathbf k)\) is missing \(1/c\); and the “moving grating” wavevector is full \(\mathbf k\) in the cosine but \(\mathbf k/2\) in the preceding text (GAP-07, GAP-13, GAP-14). The claimed transfer function has no pole at \(\omega_0\) (GAP-16).
8. **The nonrelativistic expansion used to derive the Schrödinger equation fails precisely in the nuclear region invoked for the Lamb shift and \(l=0\) penetration (GAP-11),** and the hydrogen analysis treats the proton as a fixed external point Coulomb potential rather than a two-soliton bound state (GAP-12).
9. **The Born-rule claim is sign/normalization inconsistent and relies on an unstated hidden-variable equilibrium postulate (GAP-08):** the “ontic charge density” \(q|\psi|^2\) is negative and integrates to \(q=-|e|\), not 1; the probability-like \(\rho=|\psi|^2\) is a normalized energy-density proxy with no measurement model. At the same time the paper invokes Bohmian mechanics while Appendix B denies hidden variables.
10. **Minor but real numerical/notation defects remain:** the Table 1 rows individually miss the exact Compton prediction by \(-0.65\%\), \(+2.47\%\), and \(-2.04\%\); the sample SD is \(3.9685\) EHz (paper says \(3.9\)); Eq. (198) is one equation for two unknowns and, with \(g_1=2e/\hbar\), actually yields \(\chi=\hbar(R_\infty/R_H)\approx1.0005446\hbar\) if the true \(R_H\) is used; \(\kappa\), \(\gamma\), and \(\delta\) are reused with different meanings in Appendix C (GAP-15, GAP-17, GAP-24).

**Overall:** the first-wave audits are substantially accurate on the load-bearing defects (no soliton, calibration of \(\chi\), sign errors, Appendix C rejection, Pippard/Planck/Soffer citation errors, public-claim contradictions). This second pass adds the independent gaps above and corrects several minor statements in the audits (Section 3). The artifact remains a conditional, spinless, low-energy scalar reconstruction of known wave mechanics, not a derivation of quantum mechanics or an electron model.

---

## 2. What was already covered by the first wave (cross-reference, not re-litigated)

| Topic | First-wave finding(s) |
|---|---|
| No soliton constructed; unknown nonlocal force | 00 F-01/F-03/F-17; 01 F-02/F-16; 02 F-01; 07 L-03; 08 A-01 |
| \(\chi\equiv E_0/\omega_0\) definitional; \(E=\chi\omega\) kinematic | 00 F-03/F-16; 01 F-01/F-07/F-20; 07 L-12; 08 A-02 |
| KG reversed-engineered; heuristic dim-4 cutoff; dim-6 parameters | 02 F-01/F-05/F-11; 07 L-04; 08 A-05 |
| Exact sign errors in (100)/(112)/(114)/(147)/(168)/(190) | 02 F-02/F-03/F-07; 08 A-07 |
| Charge density \(\rho_q\propto T^{00}\) vs Coulomb flux; nonlinear stress/Poynting | 01 F-04/F-05; 08 A-09 |
| Local \(k^\mu\) vs coarse-grained \(K^\mu\); \(P^\mu=\chi K^\mu\) | 01 F-06/F-07 |
| Breather exclusion, vorticity-frequency claim, lifetime bounds | 00 F-12/F-14; 04 F-06 |
| London/room-temperature/superconductivity; Pippard contradiction | 02 F-04; 03 F-05/F-06/F-13; 04 F-01; 08 A-06 |
| Blackbody/Planck restatement | 03 F-01 |
| Compton formula \(2\pi\) error, selected data, “independent of \(\hbar\)” | 03 F-02/F-03/F-04; 05 F4; 07 L-11 |
| Appendix C ring model, 98.75%, sensitivity, \(8/e^7\) | 00 F-19; 05 F1–F3; 07 L-09 |
| Bell/nonlocality, photon antibunching, Appendix A/B | 00 F-04/F-18; 07 L-07/L-08; 08 A-03/A-11 |
| Process of elimination, spin/gravity omissions, history, citations | 00 F-01/F-02/F-05–F-22; 04 (all); 07 L-01/L-05/L-06 |
| Public claim record and retraction lag | 05 F1–F9; 06 V-01/V-05/V-08/V-11/V-13/V-14; 08 A-13 |

The findings below either have no first-wave equivalent or add a new derivation, equation-level consequence, or numerical check to a partially covered topic. Each says explicitly which prior finding it extends.

---

## 3. Corrections and qualifications to prior audits

I re-checked the suspect equations and numbers against the PDF (including rendered pages where layout extraction drops large parentheses). No substantive error was found in the core sign/citation findings of audits 02, 03, 04, 07, or 08. The following minor corrections/qualifications are warranted:

| Audit / location | Prior statement | Correction / qualification |
|---|---|---|
| 02 F-03 | Eq. (147) prints \(-(\omega_0-g_1\phi/2)^2\) where expansion gives \(-(\omega_0+g_1\phi/2)^2\) | **Verified exactly as stated** for the printed carrier \(e^{-i\omega_0t}\). It is not corrected by reading the carrier as \(e^{+i\omega_0t}\): the linear term in (147) matches \(e^{-i\omega_0t}\), while the quadratic term is wrong. The finding stands; the phase convention also needs correction because §8.2 uses \(e^{+i\omega_0t}\). |
| 01 F-06 | Title/body: Eq. (23) “contradicts the dispersion relation” | Body already notes local phase gradients need not satisfy the free dispersion. The cleaner statement: Eq. (23) treats a local phase-gradient four-vector as if it had rest frequency \(\omega_0/c\) and allows \(k_y,k_z\ne0\); Eq. (51) applies to the coarse-grained \(K^\mu\), and §7 p. 25 itself distinguishes local from aggregate. The real defect is the unproved drop of \(k_y,k_z\) and the asserted \(P^\mu=\chi K^\mu\), not a direct mass-shell contradiction for a local nonlinear gradient. |
| 02 F-10 | “[ψ]=1 are standard mass dimensions… prose ‘square root of charge density’ is not consistent” | Extend as GAP-01: the actual construction fixes \([\psi]=M^{3/2}\), so \(L_e\) and paired \(L_{\rm int}\) terms are dimension 5 and the one-\(\psi\) “dimension-3” list is dimension \(7/2\). The issue is stronger than loose prose: the operator count is basis-inconsistent. |
| 00 F-19 | “root changes by ~11% in α over δ∈[1.5,2]” | The \(1/\alpha\) root decreases from 138.49 to 122.92 (≈11.2%); \(\alpha\) itself increases from 0.0072209 to 0.0081351 (≈12.7%). The paper’s public claim is −3%/+7%; relative to CODATA the range is −1.05%/+11.48% (audit 03/05/07 state this correctly). Minor wording correction. |
| 03 F-04 | “±3.9 is consistent with the sample standard deviation (computed 3.97)” | Exact unrounded sample SD is 3.9685; at one decimal place it is 4.0, so 3.9 is a truncation/1.7% low, not a strict rounding. The qualitative finding (scatter is not propagated error) is correct. |
| 06 V-06 / CH-04 | Mean matches CODATA to 0.11% | Using the exact extracted mean 123.7290 EHz and CODATA 123.5590 EHz the difference is +0.1376% (0.14%). The 0.11% figure comes from using the rounded 123.7; a minor rounding-dependent discrepancy. |
| 04 F-06 | Huntemann bound is “factor-100” weaker | The quoted \(10^{-18}\) versus \(1.6\times10^{-16}\,\mathrm{yr}^{-1}\) is a factor ≈160 (about two orders of magnitude). The substantive point is correct. |
| 06 P-T2 / V-12 | Sample SD 3.97 (unrounded) and 3.95 (rounded inputs) | Both calculations are consistent; exact is 3.9685 and rounded-input is 3.951. The paper reports 3.9. Already noted correctly by 06; no change needed beyond the rounding note. |

**Verified correct and not repeated:** Audit 02’s Eq. (147), (100)/(168)/(190), and (112)/(114) sign findings; audit 03’s missing \(2\pi\) in Eq. (234), R∞/R_H distinction, Figure 6 labels, and Table 1 angle-error propagation; audit 04’s Pippard/Planck/Soffer/Planck citation findings; audit 07’s N1–N7 numerical checks and electron-bound discussion; audit 08’s A-09 Coulomb/energy estimates. I also independently checked that Eq. (169) correctly gives \(\nabla\cdot\mathbf E=\kappa\mu_0g_1c j^0+\kappa\mu_0(g_1^2/2)\phi|\psi|^2\) from Eq. (168) (apart from the known sign error), that Eqs. (52), (65)–(67), (99), (184)–(189), (232)–(233), (240)–(245), and (254)–(256) are algebraically consistent, and that the Euler–Heisenberg coefficient \(4F^2+7G^2\) and Eq. (5) are standard.

---

## 4. New itemized findings (ranked)

### GAP-01 — **Critical** — The dimension-3/4 operator basis and “unique” Lagrangian proof use the wrong field normalization

**Location:** §8.2 pp. 29–30, Eqs. (33), (37); §10.2–10.3 pp. 42–47, Eqs. (88), (90), (97), (98); Eq. (189) p. 65.

**Evidence:**
- `[OBSERVED]` Eq. (33), p. 29: \(\rho(\mathbf x,t)=T^{00}/\int T^{00}d^3x\); Eq. (37), p. 30: \(\psi=\sqrt{\rho}e^{i\theta}\). Hence \(\int\rho\,d^3x=1\).
- `[OBSERVED]` p. 43: “Upon coupling, however, \(\psi\) acquires a unit of the square root of charge density, which complicates classification; the value 1 is taken for consistency.”
- `[OBSERVED]` Eq. (90), p. 43: \([A_\mu]:1,\ [\psi]:1,\ [\partial_\mu]:1,\ [F]:2\); p. 44: “As the dimension of charge has no concrete definition, the approach remains mainly heuristic.”
- `[OBSERVED]` Eq. (98), p. 47: \(L=L_f+\kappa(L_e+L_{\rm int})\); Eq. (189), p. 65: \(\kappa=\chi^2/(2m)\).

**Derivation:** `[DERIVED]` From \(\int|\psi|^2d^3x=1\), \([\rho]=[\psi^2]=M^3\) in natural units (\(c=\hbar=1\)), so \([\psi]=M^{3/2}\), not \(M^1\). Then:
- \([\partial_\mu\psi^*\partial^\mu\psi]=M^2\cdot M^3=M^5\);
- \([m^2c^2/\chi^2\,\psi^*\psi]=M^2\cdot M^3=M^5\);
- every paired- and two-\(\psi\) term in Eq. (97) has dimension \(M^5\);
- the paper’s “dimension-3” single-\(\psi\) monomials \(A^2\psi,\ A\partial\psi,\ (\partial A)\psi\) have dimension \(1+1+3/2=7/2\) or \(2+3/2=7/2\), i.e. half-integer, not 3.

Moreover \([\kappa]=M^{-1}\) (since \(\kappa L_e\) must have dimension 4), consistent with \(\kappa=\chi^2/(2m)\) only if \(\chi\) is dimensionless in natural units and \(m\) is a mass. The paper’s claim that \(L_e\) and \(L_{\rm int}\) are order 4 and only need a “dimensionless” overall factor is therefore false as applied to the physical \(\psi\). A canonical rescaling \(\phi=\sqrt{\kappa}\psi\) gives \([\phi]=M^1\) and \(L=\partial\phi^*\partial\phi-m^2\phi^2+\frac{g_1}{2}\cdots\); the theory then becomes ordinary scalar QED, while the “dimension-3” monomials become dimension \(7/2\) plus explicit \(m^{-1/2}\) coefficients and are not a homogeneous renormalizable operator class.

**Why new relative to first wave:** Audit 02 F-10 noticed that the prose “square root of charge density” is inconsistent with assigning \([\psi]=1\) and that \(\kappa\)’s dimensions are untracked. This finding derives the exact physical dimension, shows the one-\(\psi\) list has half-integer dimensions, and shows that the consequence is not a cosmetic normalization choice but a collapse of the dimension-4 cutoff proof.

**Severity:** Critical for the abstract’s “most general second-order Lagrangian” and §10.3 uniqueness claims (independent of the already-known heuristic-cutoff objection).

**Correction / next check:** Choose one normalization, state it, and redo the operator basis in canonical \(\phi=\sqrt{\kappa}\psi\). List every operator with its coefficient and mass dimension through dimension 6; do not call the same list “dimension 3/4” in the noncanonical \(\psi\) normalization. Re-derive or withdraw the uniqueness claim.

---

### GAP-02 — **High** — No derivation of \(\psi\) or its stress tensor from the electromagnetic field; two incompatible energy densities

**Location:** §10.2 pp. 38–40, Eq. (75); §8.2 p. 29, Eq. (33); §10.2 p. 42, Eq. (88); §10.3 p. 47, Eq. (98); §11.2 pp. 61–66.

**Evidence:**
- `[OBSERVED]` p. 38, Eq. (75): \(\Phi^{\mu\nu}=F^{\mu\nu}+\sum_i S_e[\psi_i]\); p. 38: “The dynamics behind \(\Phi\) are unknown and possibly highly nonlinear”; p. 39: “The electromagnetic structure of the soliton is unknown… The nonlinear interaction or ‘operators’ are unknown.”
- `[OBSERVED]` p. 29, Eq. (33): \(\rho=T^{00}/\int T^{00}d^3x\), where \(T^{00}\) is the electromagnetic stress-energy component of the soliton; p. 30, Eq. (37): \(\psi=\sqrt{\rho}e^{i\theta}\).
- `[OBSERVED]` p. 42, Eq. (88): \(L_e=\partial_\mu\psi^*\partial^\mu\psi-\frac{m^2c^2}{\chi^2}\psi^*\psi\). The mass \(m\) is inserted here, although §6.2 leaves the origin of mass out of scope.

**Analysis:** `[DERIVED]` The paper defines \(\rho\) from the **electromagnetic** \(T^{00}\), then later introduces an independent complex scalar Lagrangian with its own canonical stress-energy tensor
\[
T^{00}_{\rm scalar}=\kappa\left(\frac{1}{c^2}|\partial_t\psi|^2+|\nabla\psi|^2+\frac{m^2c^2}{\chi^2}|\psi|^2\right)
\]
with \(\kappa=\chi^2/(2m)\). For a formal normalized rest mode \(\psi=\sqrt{\rho}e^{-i\omega_0t}\) with \(\chi\omega_0=mc^2\), this integrates to \(mc^2\), which may explain the choice of \(\kappa\), but the paper never states or uses this identity; it does not show that the scalar energy density equals the electromagnetic \(T^{00}\) profile, that the scalar Noether charge equals \(e\), that \(\psi\) is a collective coordinate of \(\Phi\), or that the solution of the full nonlinear \(\Phi\) theory reduces to \(L_e\). The only link between \(F^{\mu\nu}\) and \(S_e[\psi]\) is the illustrative Eq. (75).

**Why new relative to first wave:** Audit 01 F-02 says \(\psi\) is constructed by fiat from \(T^{00}\) and \(\theta\); audit 01 F-05 says the nonlinear stress tensor is missing; audit 02 F-01 says the Klein–Gordon Lagrangian is reverse-engineered. What is new here is the **two-stress-tensor mismatch**: the energy density used for the boost/center-of-energy/charge-density argument (§§6–8) is electromagnetic, while the field whose equation of motion is varied (§10) is an independent scalar with a different stress tensor and a mass term that is not derived from the field energy.

**Severity:** High (undermines the “unique low-energy limit of nonlinear electromagnetism” and the use of \(\psi\) as the ontic order parameter; does not by itself disprove a future concrete model).

**Correction / next check:** Derive \(\psi\) as a collective coordinate/order parameter from an explicit \(\Phi\) action; derive the conserved \(T^{\mu\nu}\) from \(L\) and show its rest-frame energy density equals the electromagnetic \(T^{00}\) used to define \(\rho\); or state explicitly that the \(L_e\) theory is a phenomenological scalar EFT only formally motivated by the soliton picture.

---

### GAP-03 — **High** — No antiparticle/positron sector; negative-frequency Klein–Gordon modes are discarded while pair creation and annihilation are required

**Location:** §4 p. 15; §5.4 p. 18; §10.5 p. 54 n. 38; §11.7 pp. 78–80; §12 p. 88.

**Evidence:**
- `[OBSERVED]` §4 p. 15: “Creation-annihilation: A plausible mechanism must exist for pair-production and annihilation of electrons and positrons: \(\gamma+\gamma\to e^-+e^+,\ \gamma+N\to e^-+e^+,\ e^-+e^+\to\gamma+\gamma\).”
- `[OBSERVED]` §5.4 p. 18: “the singular event that may change the frequency of a soliton involves collision with its anti-soliton (for the electron, a positron), which possesses vorticity of opposite direction.”
- `[OBSERVED]` p. 54 n. 38: “The spurious negative ‘energy’ solutions of the Klein–Gordon equation are ignored. Interpreting them as negative ‘frequency’ arising from the Fourier transform process that yielded the dispersion relation is an obvious route.”
- `[OBSERVED]` p. 79–80: “the only object capable of annihilating it is its own anti-soliton (the positron)” and “the electron is not annihilated by any of the gamma rays.”

**Analysis:** `[DERIVED]` The complex Klein–Gordon equation has both signs of frequency; in the standard complex-field interpretation, one sign is the particle and the other is the antiparticle (with opposite \(U(1)\) charge). The paper’s \(\psi\) is defined with one sign of \(\theta\), and its charge current Eq. (42)/(48) has one fixed sign \(q=-|e|\). The negative-frequency branch is explicitly thrown away; the conjugate field \(\psi^*\) is treated only as a variational variable representing the same particle (“they represent one whole particle,” p. 42), not as an independent positron soliton. No charge-conjugation transformation, no positron field, no \(\gamma\gamma\to e^-e^+\) amplitude, and no soliton-antisoliton annihilation channel are constructed.

**Why new relative to first wave:** Audit 00 F-12 notes the inconsistency of invoking Dirac Zitterbewegung while discarding negative-energy KG modes; audit 08 A-07 notes negative-energy solutions are ignored. Neither audit states the full consequence: discarding the negative-frequency/complex-conjugate sector eliminates the positron/anti-soliton needed by §4 and §5.4, and the paper never provides the charge-conjugate soliton or pair-production mechanism.

**Severity:** High (the model fails its own §4 creation-annihilation requirement and cannot represent the electron–positron sector).

**Correction / next check:** Construct the charge-conjugate soliton (opposite \(q\), opposite vorticity, same mass), identify it with \(\psi^*\) or a separate field mode, define the \(C\) transformation, and compute at least a kinematic/effective mechanism for \(\gamma\gamma\to e^-e^+\) and \(e^-e^+\to\gamma\gamma\); otherwise remove the positron/anti-soliton claims and the §4 requirement from the advertised program.

---

### GAP-04 — **High** — The derived scalar EFT is bosonic and does not supply spin-1/2, Fermi–Dirac statistics, or the Finkelstein–Rubinstein topological sector

**Location:** §1 p. 5; §4 p. 15; §10.5 p. 57 n. 40; §11.7.8 p. 86; §12 p. 89; references pp. 100–104.

**Evidence:**
- `[OBSERVED]` §1 p. 5: “spin lies outside the present scope… Finkelstein–Rubinstein derived spin statistics for soliton-like solutions, yet this also lies beyond this paper’s remit — the essential ingredient already exist. Solitons pass through each other unchanged, gaining only a phase shift; from this property, an open path toward Fermi–Dirac statistics on ontological grounds is available.”
- `[OBSERVED]` §4 p. 15: “Spin: The electron must generate the experimentally measured spin dynamics and match the observed gyromagnetic ratio of the electron.”
- `[OBSERVED]` p. 57 n. 40: “The Pauli equation would of course cover spin.” p. 89: “Spin has not been accounted for at all, as a way to control scope.”
- `[OBSERVED]` Eq. (88), p. 42 and Eq. (127)/(134), p. 52: the wave equation is the complex scalar Klein–Gordon equation; no spinor, Clifford algebra, or SU(2) doublet appears. “Finkelstein–Rubinstein” is absent from the reference list.

**Analysis:** `[DERIVED]` A classical complex scalar field carries integer spin (spin-0) in its standard representation; the derived low-energy equation is a scalar wave equation. Half-integer spin in a soliton model requires a nontrivial topological sector (e.g., a configuration-space \(\pi_1\) or a Hopf/hedgehog twist) and the Finkelstein–Rubinstein spin-statistics mechanism; the paper gives no topology, no Hopf invariant/winding number, no rotational zero mode, and no exchange calculation. The statement that two solitons “pass through each other unchanged, gaining only a phase shift” is a generic elastic/integrable scattering statement (indeed bosonic phase shifts are generic); it is not the fermionic exchange phase \((-1)\) under particle exchange or a \(2\pi\) spinor rotation, and it does not imply Pauli exclusion. `[INFERENCE]` The paper’s own §4 condition on spin is therefore not met even before the omission of \(g-2\) and SU(2).

**Why new relative to first wave:** Audit 00 F-02/F-09 and 07 L-10 note that spin/statistics are omitted and the pass-through claim is overbroad. This finding identifies the structural incompatibility: the derived field is scalar/bosonic, and the specific Finkelstein–Rubinstein theorem invoked in §1 has hypotheses that are never checked or even cited bibliographically.

**Severity:** High (electron ontology cannot be spin-1/2/fermionic; spin is used to eliminate rivals in §§3.1–3.3).

**Correction / next check:** Either derive a topological spin-1/2 sector with explicit configuration-space topology and exchange phase, or restrict the claim to a spinless scalar reconstruction and remove spin-based elimination and “electron” language. Add the Finkelstein–Rubinstein reference and state its hypotheses.

---

### GAP-05 — **High** — Electric charge quantization/topology is not derived; \(q\) remains a free continuous coupling and winding number is unrelated to charge

**Location:** §6.1 p. 20 Eq. (6); §8.2 p. 29 Eq. (33); §8.3 p. 32 Eqs. (42), (48); §5.4 p. 18; §11.3 p. 66; §12 p. 88.

**Evidence:**
- `[OBSERVED]` Eq. (6), p. 20: \(\int_{S(\bar\lambda_c)}\mathbf D\cdot d\mathbf S=q=-|e|\).
- `[OBSERVED]` Eq. (33), p. 29: \(\rho=T^{00}/\int T^{00}d^3x\); Eq. (42), p. 32: \(J^\mu=\rho_q u^\mu=q\rho u^\mu\), with \(\rho_q=q|\psi|^2\).
- `[OBSERVED]` §5.4 p. 18: “the shift results in decay because the process can be repeated continuously until the charge vanishes”; “the same unknown nonlinear and nonlocal restorative force… must also conserve its vorticity, and hence its frequency.”
- `[OBSERVED]` §12 p. 88: “charge is quantized, which is why electrons only come in one variety. Just as a vortex’s charge and vorticity are conserved, so are electrons.”
- `[OBSERVED]` §11.3 p. 66 is a placeholder: “Here I will demonstrate how the spinless soliton creates the same ‘magnetic flux quantum’… \(\oint \nabla\theta\cdot dl=2\pi n\).”

**Analysis:** `[DERIVED]` Because \(\int\rho\,d^3x=1\) is imposed in Eq. (33), the total electric charge is identically
\[
Q=\int \rho_q\,d^3x=q\int\rho\,d^3x=q,
\]
with no dependence on any phase winding. The global \(U(1)\) phase symmetry \(\psi\to e^{i\alpha}\psi\) has Noether charge \(Q\) (or a multiple of it), while the compact phase \(\theta\in S^1\) can have an integer spatial winding \(n=(2\pi)^{-1}\oint\nabla\theta\cdot d\mathbf l\). Nothing in the Lagrangian or the current maps \(n\) to \(q\); \(q=-|e|\) is inserted by hand in Eq. (6), and \(g_1=2q/\chi\) carries \(q\) as a free continuous parameter. The paper’s “vorticity” conservation is therefore not electric-charge quantization; the only section that could connect winding to flux quantization is an empty placeholder.

**Why new relative to first wave:** Audit 00 F-02/F-11 and 07 L-02 note that charge quantization is assumed; audit 00 F-14 notes the vorticity-frequency argument is flawed. This finding gives the explicit charge normalization identity and distinguishes the \(U(1)\) Noether charge from the phase winding, showing that no topological quantization of \(q\) exists in the model as written.

**Severity:** High (the paper claims to explain why charge is quantized and why only one electron variety exists; it does not).

**Correction / next check:** Either derive \(Q\propto n\) from a specified topological charge and compact gauge group, or state explicitly that \(q\) is an empirical continuous parameter and remove “charge quantization follows from vorticity.” Complete the flux-quantization section with an actual vortex configuration and show how the electric charge/soliton winding relates to \(h/(2e)\).

---

### GAP-06 — **High** — Full nonlinear Lorentz covariance, causality/no-signaling, unitarity, and energy conditions are not established; the nonlocal sector has no action

**Location:** §5.1 p. 17; §8.1 p. 29 n. 17; §10.2 p. 40 Eq. (80); §10.3.2 p. 43; §11.7.8 p. 86 n. 64; §12 p. 89.

**Evidence:**
- `[OBSERVED]` p. 43: “the true ontic Lagrangian must be nonlocal… an infinite search space regardless of the target Lagrangian’s order.”
- `[OBSERVED]` p. 17: “Hopfions prove unstable when governed by simple Lagrangians (see Derrick’s theorem) though nonlocality in the field dynamics bypasses the restriction.”
- `[OBSERVED]` p. 29 n. 17: “causality goes unpostulated”; p. 86 n. 64: “Possibly non-causal at least at the length scale of the electron.”
- `[OBSERVED]` p. 40 Eq. (80): the Wheeler–Feynman nonlocal action \(S_f=-\frac{\mu_0}{8\pi}\int d^4x\,J_\mu(x)\delta((x-x')^2)J^\mu(x')d^4x'\), described as “a non-causal kernel”; it is then abandoned on p. 40 (“retaining \(A_\mu\) is necessary henceforth”).
- `[OBSERVED]` p. 89: the nonlocal restoring force is “described but not prescribed” and “the analysis does not depend on either; they are deduced to exist as a necessity but do not participate directly in the calculations.”

**Analysis:** `[DERIVED]/[INFERENCE]` The local terms \(L_f+L_e+L_{\rm int}\) are Lorentz-covariant, but the paper’s stability mechanism explicitly invokes a **nonlocal** force outside that Lagrangian. No covariant nonlocal action/kernel is given; the one candidate Eq. (80) uses the symmetric \(\delta((x-x')^2)\) kernel without a retarded prescription, depends on future times, and is abandoned. There is no proof that the required nonlocal operator: (i) preserves Lorentz covariance of the full nonlinear solution, (ii) has a well-posed initial-value formulation or no superluminal signaling, (iii) has a bounded-below Hamiltonian/unitary evolution, or (iv) satisfies weak/null/dominant energy conditions (or even positive total energy density). The paper mentions Ostrogradsky ghosts only for higher-derivative \(\psi\) terms (p. 43), not for the nonlocal sector; a Lorentz-invariant nonlocal theory generically faces ghost/unitarity or preferred-frame problems. The field-only Poynting/stress conservation in Eq. (13) also omits the source/cohesive-stress contribution, so the total stress tensor of the proposed soliton is never defined. Thus “Lorentz invariance plus nonlocality” is asserted, not a consistent dynamical framework.

**Why new relative to first wave:** Audits 00 F-04/F-17, 01 F-12, 07 L-07, and 08 A-11 document the nonlocality assertion and its conflict with Bell/Lorentz. This finding adds the explicit **unitarity/energy-condition/Hamiltonian** gap, the abandoned Eq. (80), and the absence of a total stress tensor for the nonlocal sector.

**Severity:** High (a stable Lorentz-covariant soliton is the paper’s central premise; the only mechanism offered is unformulated).

**Correction / next check:** Specify the nonlocal action/kernel (or a local stabilizing term), prove covariance/no-signaling/unitarity and energy positivity/boundedness, and derive the total stress tensor from it; or state explicitly that the model is a local EFT with no claim of stability and remove the nonlocal-evasion argument.

---

### GAP-07 — **High** — Compton section uses the opposite phase convention from §8.2, reversing the sign of the electron current (positron-like charge)

**Location:** §8.2 p. 30 Eqs. (34), (37); §8.3 p. 32 Eqs. (47), (48); §11.7.1 p. 80 Eqs. (204), (205); §11.7.2 p. 80 Eq. (207).

**Evidence:**
- `[OBSERVED]` Eq. (34), p. 30: \(\theta(x=0,\tau)=\omega_0\tau+\theta_0\); Eq. (37): \(\psi=\sqrt{\rho}e^{i\theta}\); Eq. (47), p. 32: \(j^\mu=\rho\partial^\mu\theta\); Eq. (48): \(J^\mu=(q\chi/m)j^\mu\), with \(q=-|e|\) from p. 20.
- `[OBSERVED]` Eq. (204), p. 80: \(\psi_i=\sqrt{\rho_i}e^{-i\omega_0t}\); Eq. (205): \(\psi_f=\sqrt{\rho_f}e^{i(\mathbf k\cdot\mathbf x-\omega t)}\).
- `[OBSERVED]` p. 80: “Equation (48) may now be used to calculate the 4-current (and thus both charge density and motion of the electron).”

**Derivation:** `[DERIVED]` For the initial state in (204), the phase is \(\theta_i=-\omega_0t\), so
\[
j_i^0=\rho_i\partial^0\theta_i=\rho_i\left(-\frac{\omega_0}{c}\right),\qquad
J_i^0=\frac{q\chi}{m}j_i^0=-\frac{q\chi\omega_0}{mc}\rho_i=-q c\rho_i.
\]
Using \(\chi\omega_0=mc^2\), this is \(J_i^0=-q c\rho_i\). For \(q=-|e|\), \(J_i^0=+|e|c\rho_i>0\), the sign of a **positron**, not an electron. The final state (205) has the same negative-frequency phase and also reverses the sign of the spatial current relative to a positive-energy electron. The final Compton shift algebra does not depend on this sign, but the claimed “charge density and motion of the electron” in Eqs. (207)–(208) has the wrong charge conjugation.

**Why new relative to first wave:** Audit 01 F-08 identifies the global phase/Fourier sign inconsistency between §8.2 and Eq. (62); audit 02 F-03 identifies the nonrelativistic potential sign. Neither audit follows the phase change into §11.7 and notes that Eq. (48) then gives an opposite-sign electron current. This is a concrete consequence for the scattering current.

**Severity:** High (the current used in the Compton derivation is not the electron current under the paper’s own definitions; the central derivation is internally inconsistent, even though the final frequency-shift formula is standard).

**Correction / next check:** Fix one global phase convention. If \(\psi=\sqrt{\rho}e^{i(\omega t-\mathbf k\cdot\mathbf x)}\), use the corresponding positive-energy states and sign of \(j^\mu\); otherwise use \(\psi_i=\sqrt{\rho_i}e^{+i\omega_0t}\) and \(\psi_f=\sqrt{\rho_f}e^{+i(\omega t-\mathbf k\cdot\mathbf x)}\) and recheck Eq. (48). Then recompute \(j^\mu_{if}\) and the density/current interpretation.

---

### GAP-08 — **Medium** — Born rule/measurement is sign- and normalization-inconsistent; Bohmian hidden variables are both invoked and denied

**Location:** §1 p. 4; §8.2–8.3 pp. 29–32 Eqs. (33), (37), (42); §10.5 p. 54 n. 38; §11.4.8 p. 75; Appendix B p. 92.

**Evidence:**
- `[OBSERVED]` p. 4: “the Born rule follows as a corollary via the ontic charge density—not via postulate. The latter assertion follows the path of Bohmian mechanics—repeating the derivation here would be redundant, so any standard reference suffices.”
- `[OBSERVED]` p. 31: “\(\rho_q=q|\psi|^2\) represents a source term… constituting the charge-weighted presence by definition.” p. 32: “\(|\psi|^2\) is the charge density and obeys continuity.”
- `[OBSERVED]` Eq. (33), p. 29: \(\rho=T^{00}/\int T^{00}d^3x\ge0\), \(\int\rho d^3x=1\); \(q=-|e|\) p. 20.
- `[OBSERVED]` p. 75: “An analysis of transition probabilities lies beyond the present scope.”
- `[OBSERVED]` Appendix B p. 92: “There are no hidden variables beneath the field ontology for Bell’s theorem to constrain.” Yet p. 4 appeals to Bohmian mechanics, which is explicitly a nonlocal hidden-variable theory.

**Analysis:** `[DERIVED]` There are two different densities: \(\rho=|\psi|^2\ge0\) with \(\int\rho=1\), and \(\rho_q=q\rho\) with \(q=-|e|\), hence \(\int\rho_q=q=-|e|\). The “ontic charge density” \(\rho_q\) is negative and cannot be a probability density; the normalized positive \(\rho\) is a mass/energy-density proxy, not a derived probability of detection. The paper never writes a Born-rule formula \(P(A)=\int_A \rho\,d^3x\) with a detector/measurement model, nor derives stochasticity, collapse, or interference probabilities. Instead it delegates the Born rule to Bohmian mechanics, whose quantum-equilibrium distribution \(|\psi|^2\) is itself a postulate, and then Appendix B denies hidden variables. The “epistemic \(\psi\)” admission (p. 31) further undercuts the claim that the probability rule is a corollary of the ontic density.

**Why new relative to first wave:** Audit 00 F-16, 07 L-02, and 08 A-03 establish that no Born-rule/measurement derivation exists. This finding adds the explicit sign/normalization conflict between \(\rho\) and \(\rho_q\), and the direct contradiction between relying on Bohmian hidden variables and Appendix B’s “no hidden variables beneath the field ontology.”

**Severity:** Medium (the no-postulates/Born-rule claim is already a first-wave Critical; this is a sharper internal inconsistency).

**Correction / next check:** Distinguish \(\rho\), \(|\psi|^2\), and \(\rho_q\) in every sentence; derive or state as a postulate how the normalized positive density gives measurement probabilities; state explicitly that Bohmian equilibrium is an extra postulate and reconcile it with Appendix B; or drop the Born-rule claim.

---

### GAP-09 — **Medium** — The \(\theta_0\) “gauge” is global \(U(1)\) electric charge, not time-translation/energy conservation; multi-soliton relative phases create tension

**Location:** §10.3.1 p. 46 footnote 34; §10.3.3 pp. 49–50 Eqs. (105)–(115); §8.2 p. 30; §11.2.2 p. 64.

**Evidence:**
- `[OBSERVED]` p. 46: “the physics of the coupled equations being derived should never depend on the choice of \(\theta_0\). That is not a benign symmetry, since the soliton behaves like a perfect clock in its rest frame, and the phase represents time—meaning this symmetry is equivalent to time-translation symmetry, i.e., energy conservation.”
- `[OBSERVED]` footnote 34: “QFT circles call this ‘global U(1) symmetry,’ but here it is imposed by the construction itself, not by choice or decree.”
- `[OBSERVED]` §10.3.3 p. 49: the conserved current \(j_N^\mu\) is derived from a constant phase shift \(\psi\to e^{i\alpha}\psi\); Eq. (112) is then used as the current that must be compatible with the Maxwell current.
- `[OBSERVED]` p. 64: superconductivity is explained by all solitons “phase locked” with no phase gradient; p. 46 says only phase differences between solitons are physical.

**Analysis:** `[DERIVED]` A constant shift of the phase \(\theta\to\theta+\alpha\) at fixed spacetime is a global internal \(U(1)\) transformation, not a spacetime translation. Its Noether current \(j_N^\mu\) is the electric/particle-number current, whereas energy conservation follows from invariance under spacetime translations \(x^\mu\to x^\mu+a^\mu\) and is encoded in \(T^{\mu\nu}\), not in \(j_N^\mu\). For a single-frequency rest mode, an internal phase shift happens to equal a shift of the proper-time origin by \(\alpha/\omega_0\), but it does not shift the external field \(A_\mu\), the proton, or other solitons; it is not time-translation symmetry. Treating it as energy conservation conflates the charge current with the stress-energy current. In a multi-soliton system, relative phases are physical (as the paper acknowledges), so independent \(\theta_{0,i}\) are not gauge redundancies; the single-soliton \(\theta_0\) invariance cannot justify forbidding all absolute-phase terms in an interacting multi-soliton effective theory (though total \(U(1)\) invariance still allows relative-phase couplings).

**Why new relative to first wave:** Audit 02 F-06 distinguishes global \(\theta_0\) from local gauge invariance, but does not identify the false equivalence with time-translation/energy conservation or the multi-soliton phase-locking tension. This is a conceptual/Noether-theorem gap.

**Severity:** Medium.

**Correction / next check:** Identify \(\theta_0\) as the global \(U(1)\) of electric charge (not spacetime translation); derive energy-momentum from \(T^{\mu\nu}\) and time-translation invariance; if a multi-soliton phase-locking mechanism is claimed, write the relative-phase effective interaction in a total-\(U(1)\)-invariant way.

---

### GAP-10 — **Medium** — Figure 2 identifies a constant-phase wavefront with the particle worldtube; constant-phase surfaces move superluminally

**Location:** Fig. 2 p. 28; §7 p. 24 Eq. (25); §9 p. 33 Eq. (55).

**Evidence:**
- `[OBSERVED]` Fig. 2 caption p. 28: “An example wavefront is plotted centrally, where phase remains constant while \(x\) and \(t\) trace a continuous path showing the connected particle. This corresponds to the rest frame of the soliton at that instant.”
- `[OBSERVED]` Eq. (25), p. 24, for a boost \(v\): \(\theta=\gamma\omega_0 t-\gamma\omega_0 vx/c^2-k_y y-k_z z\).

**Derivation:** `[DERIVED]` Along a constant-phase surface with \(k_y=k_z=0\), \(\theta=\) const implies
\[
\frac{dx}{dt}=\frac{c^2}{v},
\]
the de Broglie phase velocity. For every \(0<v<c\), this is superluminal (\(c^2/v>c\)); in the rest frame \(v=0\), a constant-phase surface is spatially extended/undefined rather than a localized worldline. The soliton’s center-of-energy/worldtube follows the envelope/group velocity (\(\le c\), Eq. (18)/(55)), not a constant-phase wavefront. The figure’s “connected particle” path therefore corresponds to a superluminal phase surface, not the rest frame of the soliton at that instant.

**Why new relative to first wave:** Audit 01 F-06/F-07 address local vs aggregate wavevectors and F-11 addresses phase-frequency/clock language; none examines Figure 2’s identification of constant phase with the worldtube or notes the superluminal phase-velocity consequence.

**Severity:** Medium (conceptual core of the “worldtube” representation; does not directly change the algebraic dispersion but misrepresents the ontology).

**Correction / next check:** Plot the energy-density/envelope centroid or a group-velocity worldtube; label constant-phase surfaces as phase fronts with velocity \(\omega/k\), not the particle trajectory. Distinguish phase coherence from envelope motion.

---

### GAP-11 — **Medium** — The nonrelativistic expansion fails in the nuclear region invoked for the Lamb shift and \(l=0\) penetration

**Location:** §10.5 p. 55 n. 39, Eqs. (151)–(155); §11.4.5 pp. 72–73; §4 p. 15.

**Evidence:**
- `[OBSERVED]` p. 55: “For non-relativistic setups with relatively moderate potentials \(\phi\), the terms that lack a \(\omega_0\) prefactor are eliminated”; n. 39: “Dimensional analysis justifies this especially for the second-order derivative in time.”
- `[OBSERVED]` §11.4.5 p. 72–73: the ground-state electron “appears inside the nucleus too”; “the soliton is simply stretched out across the distance of \(2a_0\) from end to end and interacts with the proton producing the Lamb shift.”
- `[OBSERVED]` Eq. (151)/(152) retain only terms with an \(\omega_0\) prefactor and drop the \(g_1^2\phi^2/4\) term and the second time derivative.

**Derivation:** `[DERIVED]` The expansion requires \(|q\phi|\ll mc^2\) (equivalently \(|g_1\phi/2|\ll\omega_0\)). For a point proton Coulomb potential \(q\phi=-e^2/(4\pi\epsilon_0 r)\):
- at the proton charge radius \(r\approx0.84\) fm, \(|q\phi|\approx1.714\) MeV \(=3.35\,mc^2\);
- at the classical electron radius \(r_e=2.82\) fm, \(|q\phi|\approx0.511\) MeV \(=1.00\,mc^2\);
- at the reduced Compton wavelength \(\bar\lambda_C=386\) fm, \(|q\phi|\approx3.73\) keV \(=0.0073\,mc^2\);
- at the Bohr radius \(a_0=5.29\times10^{-11}\) m, \(|q\phi|\approx27.2\) eV \(=5.3\times10^{-5}\,mc^2\).

Thus the expansion is valid at atomic radii but fails precisely in the \(r\lesssim r_e\) nuclear-overlap region that the paper cites for the \(l=0\) Lamb shift and the “soliton passing through the nucleus.” The dropped \(A^2\) term is of order \((q\phi/mc^2)^2\), which becomes \(O(1)\)–\(O(10)\) there. The derivation also assumes a static electrostatic potential, no magnetic vector potential, and one positive-frequency branch; it cannot justify using the Schrödinger equation in that region.

**Why new relative to first wave:** Audit 02 F-08 notes moderate-potential/static-electrostatic assumptions; audit 03 F-08 notes the missing reduced mass and R∞/R_H; neither computes the Coulomb potential at the proton radius or connects the breakdown of the nonrelativistic expansion to the Lamb-shift/nuclear-penetration claim.

**Severity:** Medium (the Schr equation remains correct at atomic radii, but the paper’s claim that the same expansion explains nuclear-overlap/Lamb physics is unsupported).

**Correction / next check:** State the domain of validity explicitly and use the full Klein–Gordon/Dirac/QED equation in the nuclear region; do not use the nonrelativistic expansion to derive a Lamb shift. Include reduced mass and a numerical error estimate.

---

### GAP-12 — **Medium** — Hydrogen analysis treats the proton as an external point Coulomb potential, not a two-soliton bound state; no quantitative Lamb shift; 2p Lamb-shift statement is false

**Location:** §11.4.4 pp. 71–72 Eq. (195)–(198); §11.4.5 pp. 72–73; §4 p. 15; §12 p. 88.

**Evidence:**
- `[OBSERVED]` §11.4.4 Eq. (195): \(-\frac{\chi^2}{2m}\nabla^2\Psi+\frac12g_1\chi\phi\Psi=i\chi\partial_t\Psi\), with \(\phi\) an external electrostatic potential; Eq. (198) uses \(m\) (electron mass) and labels the result \(R_H\).
- `[OBSERVED]` p. 72–73: “the soliton is simply stretched out across the distance of \(2a_0\) from end to end and interacts with the proton producing the Lamb shift”; “The orbits do not pass through the nucleus so do not experience a Lamb shift.”
- `[OBSERVED]` §4 p. 15 requires the soliton to reproduce “spectra and intensities predicted by quantum mechanics, and also all observed nonlinear interactions of fields such as the Lamb shift and so-called screening charge in QED.”

**Analysis:** `[DERIVED]/[INFERENCE]` The theory’s own ontology says all particles are solitons of the field; yet the hydrogen calculation introduces the proton only as a fixed external Coulomb potential. No proton soliton, no two-soliton stationary solution, no reduced mass \(m_e m_p/(m_e+m_p)\), and no electron self-field backreaction are constructed. Eq. (198) gives \(R_\infty=10{,}973{,}731.57\ \mathrm{m^{-1}}\), not \(R_H=10{,}967{,}758.34\ \mathrm{m^{-1}}\) (0.0544% lower). The Lamb shift \(2S_{1/2}-2P_{1/2}\approx1.057\) GHz (\(\approx4.37\times10^{-6}\) eV) is not computed. The statement that 2p “orbits do not pass through the nucleus so do not experience a Lamb shift” is incorrect as a description of QED: the Lamb shift is dominated by electron self-energy and vacuum polarization; \(P_{1/2}\) states have small but nonzero shifts, and the \(2S\)–\(2P\) splitting is not solely a nuclear-penetration effect. Finite nuclear size is a separate, smaller contribution.

**Why new relative to first wave:** Audit 08 A-07 and 03 F-08 cover the Lamb-shift misattribution and R∞/R_H algebra. This finding adds the external-proton/two-soliton gap and the false 2p statement; it also notes that the paper’s §4 requirement includes spectra/intensities/Lamb shift, so the hydrogen section cannot be a demonstration of the soliton ontology.

**Severity:** Medium (affects the central hydrogen evidence section and the claim of matching QED phenomena).

**Correction / next check:** Construct or explicitly approximate a two-soliton proton–electron bound state; include reduced mass; compute at least one Lamb-shift contribution from a specified soliton model; correct the \(2p\) statement and identify the QED mechanisms.

---

### GAP-13 — **Medium** — Compton mixing ansatz is not normalized at mid-scatter and its current formula omits \(\partial a_{1,2}\)

**Location:** §11.7.1–11.7.2 pp. 80–81, Eqs. (204)–(208); §11.7.3 p. 81.

**Evidence:**
- `[OBSERVED]` p. 80: “using complex mixing functions \(a_1\) and \(a_2\) that keep the transitional wavefunction \(\psi\) normalized: \(\psi=a_1\psi_i+a_2\psi_f\)” (Eq. 206).
- `[OBSERVED]` p. 81: “Now consider the transition surface where the mixing between the pair of states is maximized, i.e., where \(|a_1|^2=|a_2|^2=\frac12\).” At that point “\(\rho_i\approx\rho_f\equiv\rho\) is expected” because the distributions overlap.
- `[OBSERVED]` Eq. (208), p. 81: \(j^\mu=|a_1|^2j_i^\mu+|a_2|^2j_f^\mu+j_{if}^\mu\), with Eq. (209) for \(j_{if}^\mu\).

**Derivation:** `[DERIVED]` If \(\psi_i,\psi_f\) are individually normalized and \(\psi=a_1\psi_i+a_2\psi_f\), then
\[
\int|\psi|^2d^3x=|a_1|^2+|a_2|^2+2\,\mathrm{Re}\!\left(a_1a_2^*\int\psi_i^*\psi_f\,d^3x\right).
\]
At \(|a_1|^2=|a_2|^2=\frac12\) the first two terms already sum to 1; normalization requires the cross overlap to vanish. The paper simultaneously assumes the two densities overlap (\(\rho_i\approx\rho_f=\rho\)), so the cross overlap is generally nonzero. Thus the stated normalization condition and the mid-scatter choice are incompatible unless an additional orthogonal-phase/orthogonality condition is proved (not given). Second, the current (207) derived from Eq. (48) contains terms proportional to \(\partial_\mu a_1,\partial_\mu a_2\) because \(a_1,a_2\) are space/time-dependent mixing functions; Eq. (208) keeps only \(|a_1|^2j_i+|a_2|^2j_f\) and a cross term with constant coefficients, dropping all \(\partial a\) terms. For a transition over finite time these terms are required by current conservation; \(\partial_\mu j^\mu=0\) fails with Eq. (208) alone.

**Why new relative to first wave:** Audit 08 A-10 notes that the Compton derivation assumes a two-state mixing and sets \(|a_1|^2=|a_2|^2=1/2\); it does not derive the normalization contradiction or the missing \(\partial a\) terms. This is a concrete mathematical defect in the “Scattering Current” section.

**Severity:** Medium.

**Correction / next check:** Parameterize \(a_1,a_2\) with an explicit normalization constraint including the overlap, include \(\partial_\mu a_{1,2}\) in the current, and check continuity; or state a constant-amplitude/orthogonal-state approximation and justify it.

---

### GAP-14 — **Medium** — Compton \(S^\mu\) is missing \(1/c\); Eq. (217) mixes frequency and wavenumber units; the “halfway” grating wavevector conflicts with the cosine

**Location:** §11.7.2 p. 81 Eqs. (210)–(217); §11.7.3 p. 81.

**Evidence:**
- `[OBSERVED]` Eq. (213), p. 81: \(S^\mu=(\omega_0+\omega,\mathbf k)\), called a four-vector alongside \(R^\mu=\frac12\partial^\mu\ln(\rho_f/\rho_i)\); Eq. (217): \(j_{if}^\mu\propto-\rho\cos((\omega-\omega_0)t-\mathbf k\cdot\mathbf x+\zeta)\left(\frac{\omega_0+\omega}{2},\frac{\mathbf k}{2}\right)\).
- `[OBSERVED]` p. 81 text: “a beat frequency of \(\Omega\equiv\omega-\omega_0\), a \(\mathbf k\) vector halfway to the final wavenumber (and thus momentum), and a frequency which is mid-way as well since \(\frac{\omega_0+\omega}{2}=\omega_0+\frac{\Omega}{2}\).”

**Derivation:** `[DERIVED]` With the paper’s metric \((+,-,-,-)\), \(\partial^\mu=(c^{-1}\partial_t,-\nabla)\). For \(\phi_i=-\omega_0t\) and \(\phi_f=\mathbf k\cdot\mathbf x-\omega t\),
\[
\partial^\mu\phi_i+\partial^\mu\phi_f=\left(-\frac{\omega_0+\omega}{c},-\mathbf k\right).
\]
In Eq. (210), \(A=\psi_i\psi_f^*[R^\mu-i(\partial^\mu\phi_f+\partial^\mu\phi_i)]\), so Eq. (214) requires
\[
S^\mu=\left(\frac{\omega_0+\omega}{c},\mathbf k\right),
\]
not \((\omega_0+\omega,\mathbf k)\). Eq. (217)’s temporal component should therefore be \((\omega_0+\omega)/(2c)\), not \((\omega_0+\omega)/2\). As written, \(j_{if}^0\) is not \(c\rho\) or \(\rho\partial^0\theta\); it has mixed frequency/wavenumber units and does not satisfy the four-current continuity/dimension relation of Eq. (48). Separately, the oscillatory factor in Eq. (217) contains \(\mathbf k\cdot\mathbf x\) (the full final-electron wavevector difference), while the prefactor/current direction uses \(\mathbf k/2\). The actual grating phase has wavevector \(\mathbf k\) and frequency \(\Omega\), not a wavevector \(\mathbf k/2\) and midpoint frequency; the text’s “k vector halfway” is either describing only the amplitude prefactor or is inconsistent with Eq. (221)/(224), which use the full \(\mathbf k\) to obtain the standard Compton relation.

**Why new relative to first wave:** Audit 03 F-02/F-10 and 08 A-10 treat the Compton derivation as a kinematic rederivation and focus on the missing \(2\pi\) and selected data. They do not check the dimensional consistency of the intermediate four-vector \(S^\mu\) or the \(\mathbf k/2\)-vs-\(\mathbf k\) mismatch.

**Severity:** Medium (the final frequency-shift formula survives because it is standard kinematics, but the claimed scattering current and “moving grating” derivation are not internally consistent).

**Correction / next check:** Replace Eq. (213) by \(S^\mu=((\omega_0+\omega)/c,\mathbf k)\) and propagate \(1/c\) through Eqs. (216)–(217); distinguish the amplitude prefactor from the phase wavevector and state whether the grating wavevector is \(\mathbf k\) or \(\mathbf k/2\). If \(\mathbf k/2\) is intended, recompute Eq. (221)/(224) and the Compton relation.

---

### GAP-15 — **Low–Medium** — Table 1 rows individually disagree with the exact Compton prediction; the reported scatter is not the sample standard deviation of the printed data

**Location:** §11.7.7 p. 85, Table 1 and Eq. (237).

**Evidence:**
- `[OBSERVED]` Table 1 rows: \((f,f',\theta)=(160.07,69.28,90^\circ)\), \((160.07,55.73,120^\circ)\), \((632.06,55.13,180^\circ)\) EHz; reported \(\bar f_0=(122.1+128.2+120.8)/3=123.7\pm3.9\) EHz.
- `[OBSERVED]` p. 85: “The dataset was larger but some representative data that were not subject to systematic errors… were picked for purely demonstrative purposes.”

**Derivation:** `[DERIVED]` Using \(f_0=123.5589965\) EHz and the standard Compton transfer \(f'_{\rm pred}=f/[1+(f/f_0)(1-\cos\theta)]\):
| row | predicted \(f'\) (EHz) | listed \(f'\) (EHz) | deviation |
|---|---:|---:|---:|
| Cs-137, 90° | 69.7323 | 69.28 | \(-0.65\%\) |
| Cs-137, 120° | 54.3856 | 55.73 | \(+2.47\%\) |
| Tl-208, 180° | 56.2786 | 55.13 | \(-2.04\%\) |

Extracted \(f_0\) values: 122.146, 128.245, 120.796 EHz; mean 123.7290; exact sample SD 3.9685 EHz (population 3.2403). The paper’s ±3.9 is therefore not the printed-data sample SD rounded normally (3.9685→4.0 at one decimal) and is not a propagated uncertainty; audit 03 F-04 notes angle errors ±10.7/±6.5 EHz dominate. All three rows individually miss the standard prediction at the stated angles, not only the Tl-208 row noted by audit 07 N5.

**Why new relative to first wave:** Audit 03 F-04 and 05 F4 cover the provenance, angle errors, and ±3.9 as scatter; audit 07 N5 computes the Tl-208 row discrepancy. This finding supplies the other two row deviations and the exact SD, and notes that the rows are mutually inconsistent at the percent level, not just noisy.

**Severity:** Low–Medium (the data are explicitly a demonstration; the issue is the claimed accuracy/robustness, not a new physics derivation).

**Correction / next check:** Report the full table including all rows and propagated angle/frequency errors; do not call 123.7±3.9 a measurement of \(\omega_0\) to better than the row scatter; use inverse-variance weighting only with a proper covariance/error model.

---

### GAP-16 — **Low** — The Compton transfer function Eq. (235) has no pole at \(\omega_0\)

**Location:** §11.7.7 p. 84, Eq. (235) and following sentence.

**Evidence:**
- `[OBSERVED]` Eq. (235): \(\omega'_\gamma/\omega_\gamma=1/[1+(\omega_\gamma/\omega_0)(1-\cos\theta)]\).
- `[OBSERVED]` p. 84: “An experiment utilizing polychromatic gamma rays via synchrotron radiation could sweep this transfer function to produce a logarithmic chart with a pole exactly at this frequency.”

**Derivation:** `[DERIVED]` For \(\omega_\gamma\ge0\), \(\omega_0>0\), and \(0\le1-\cos\theta\le2\), the denominator is \(1+(\omega_\gamma/\omega_0)(1-\cos\theta)\ge1\); the ratio is smooth, decreases monotonically from 1 at \(\omega_\gamma=0\) to 0 as \(\omega_\gamma\to\infty\), and has **no pole** at \(\omega_0\) (at \(\omega_\gamma=\omega_0\) the ratio is \(1/[1+(1-\cos\theta)]\in[\frac13,1]\)). The scale \(\omega_0\) is where the shift becomes \(O(1)\) in the ratio, not a singularity.

**Why new relative to first wave:** Audit 03 F-03 and 05 F4 reconstruct the formula and the data but do not examine the “pole” sentence. This is a small but clear analytic error.

**Severity:** Low.

**Correction / next check:** Replace “pole” with “crossover/knee” or plot a variable whose singularity is real (e.g., save the sentence); state that the transfer function is bounded and monotonic.

---

### GAP-17 — **Medium** — Eq. (198) is one equation for two unknowns; “fixing \(g_1=2e/\hbar\) to obtain \(\chi\)” is circular and yields \(\chi=1.0005446\hbar\) if the true \(R_H\) is used

**Location:** §11.4.4 p. 71, Eq. (198) and following text.

**Evidence:**
- `[OBSERVED]` Eq. (198): \(R_H=\dfrac{m e^2 g_1^2}{256\pi^3\epsilon_0^2 c\chi}\).
- `[OBSERVED]` p. 71: “Then, by fixing \(\chi=\hbar\) through other experiments, one can obtain \(g_1\), or by fixing \(g_1=2e/\hbar\) one can obtain \(\chi\). If both have been fixed, then this serves as a verification of the model.”
- `[OBSERVED]` §11.4.4 uses \(m\) (electron mass) and labels the result \(R_H\); §11.4.2 p. 68 acknowledges the Rydberg formula requires reduced mass.

**Analysis:** `[DERIVED]` Eq. (198) contains two unknown couplings, \(g_1\) and \(\chi\); one measured number \(R_H\) cannot determine both. Fixing \(\chi=\hbar\) and \(g_1=2e/\hbar\) uses both constants, so substituting them into Eq. (198) produces only the identity \(R_\infty=m e^4/(64\pi^3\epsilon_0^2c\hbar^3)\); it is not an independent test. Moreover, if one literally fixes \(g_1=2e/\hbar\) and uses the **actual hydrogen** \(R_H=10{,}967{,}758.34\ \mathrm{m^{-1}}\) to solve Eq. (198) for \(\chi\), the result is
\[
\chi=\hbar\,\frac{R_\infty}{R_H}\approx1.0005446\,\hbar
\]
(0.054% above \(\hbar\)); the discrepancy is the omitted reduced-mass factor. Thus the proposed “verification” fails at the 0.054% reduced-mass level even before spin/Dirac/QED corrections.

**Why new relative to first wave:** Audit 03 F-08 notes the R∞/R_H label error and reduced mass; audit 02 F-03 notes the charge convention. This finding shows the two-unknown circularity and the numerical consequence of using the true \(R_H\).

**Severity:** Medium.

**Correction / next check:** Use the reduced-mass Rydberg constant; state that Eq. (198) is a one-parameter relation, not a verification of both \(\chi\) and \(g_1\); independently determine \(g_1\) from a specified soliton observable before calling it a test.

---

### GAP-18 — **Medium** — The derived \(A^2|\psi|^2\) coefficient makes the photon massive inside the soliton (Proca self-screening); no self-consistent solution is attempted

**Location:** §11.2 pp. 61–66, Eqs. (168), (184)–(189); §6.1 p. 20 Eq. (6).

**Evidence:**
- `[OBSERVED]` Eq. (168), corrected sign: \(\frac1{\mu_0}\partial_\mu F^{\mu\nu}=\kappa g_1j^\nu-\frac{\kappa}{2}g_1^2A^\nu\rho\), with Eq. (188) \(\kappa g_1^2=2q^2/m\) (using their \(\rho_t=n_s\) convention) and \(g_2=g_1^2/4\).
- `[OBSERVED]` Eq. (6), p. 20: exact Coulomb flux \(q\) through a sphere at \(\bar\lambda_C\), requiring a Coulomb field beyond that radius.

**Derivation:** `[DERIVED]` In a static region with no current, the corrected covariant equation gives
\[
\nabla^2\phi=\mu_0\frac{q^2}{m}\rho\,\phi.
\]
If \(\rho\) is of order \(1/\bar\lambda_C^3\) in the soliton interior, the screening wavenumber is
\[
k_{\rm screen}=\sqrt{\mu_0\frac{q^2\rho}{m}}\approx\sqrt{4\pi\alpha}\,\bar\lambda_C^{-1},
\]
so the screening length is \(\bar\lambda_C/\sqrt{4\pi\alpha}\approx3.30\,\bar\lambda_C\approx1.28\) pm. This is not negligible compared with the Compton scale; the soliton’s own electric field is Yukawa-screened inside the density profile rather than the pure \(1/r^2\) Coulomb field assumed in Eq. (6)–(7). The paper never solves the coupled nonlinear Proca–KG system or checks the resulting charge profile; the same term is what produces the London screening in §11.2.2.

**Why new relative to first wave:** Audit 02 F-02/F-04 and 08 A-06 analyze the sign and London interpretation of the \(A^2|\psi|^2\) term. This finding points out its direct consequence for the single soliton: an effective photon mass/self-screening length of order a few reduced Compton wavelengths, which conflicts with the assumed Coulomb far field at \(\bar\lambda_C\) unless \(\rho\) is arranged/renormalized; no such solution is given.

**Severity:** Medium (order-of-magnitude `[DERIVED]/[INFERENCE]`; the exact factor depends on the unspecified soliton density profile, but the term cannot be ignored).

**Correction / next check:** Solve the coupled static equations for a specified \(\rho\) profile and show the far-field Coulomb condition; otherwise state that the \(A^2\) term is absent in vacuum/normal matter only by an unproved cancellation (see first-wave A-06).

---

### GAP-19 — **Medium** — Functional-analytic domain, boundary conditions, and regularization are missing: \(\psi\) is nondifferentiable at \(\rho=0\), \(\theta\) is multivalued, and the nonlocal action is distributional

**Location:** §8.2 p. 30 (phase undefined at \(\rho=0\)); §8.3 pp. 31–32; §10.2 p. 40 Eq. (80); §10.3.2 pp. 46–47 Eqs. (92)–(94); §10.6 pp. 56–57.

**Evidence:**
- `[OBSERVED]` p. 30: “except for the case \(\rho=0\) where the phase \(\theta\) is undefined. The latter property alters the outcome of any loop integral containing an undefined point or region.”
- `[OBSERVED]` Eq. (39), p. 30 reconstructs \(\theta\) from \(\psi/\sqrt{\rho}\), which is singular at \(\rho=0\); Eq. (47)/(48) uses \(\partial^\mu\theta\).
- `[OBSERVED]` Eqs. (92)–(94), pp. 46–47: dimension-4 terms are dropped as total derivatives using “\(\psi\) is normalized… tends to zero as infinity” and Stokes’ theorem; Eq. (99) similarly drops total derivatives by varying on a compact support; Eq. (80) is a distributional \(\delta((x-x')^2)\) double integral.

**Analysis:** `[DERIVED]` The paper never defines a function space or boundary conditions for \(\psi,\theta\): at \(\rho=0\) the phase is undefined, so \(\psi=\sqrt{\rho}e^{i\theta}\) fails to be differentiable where the density vanishes; \(\partial^\mu\theta\) has vortex singularities, and the Hamilton–Jacobi/current relations (40)–(48) are distributional. The variational principle for \(L_e+L_{\rm int}\) requires boundary conditions for \(\psi,\psi^*\) and \(A_\mu\); the total-derivative elimination in (92)–(94) and (99) assumes fall-off of \(A_\mu\psi\psi^*\) and \(F_{\mu\nu}\), which is not derived from the soliton model (the Coulomb \(A^0\sim1/r\) and \(\psi\sim r^{-2}\) give a certain fall-off, but the paper does not state it or check the \(F\) boundary term). The nonlocal action (80) has a distributional kernel; for a self-interacting current it requires a regularization/self-energy prescription and a retarded/advanced prescription (which the paper explicitly calls non-causal), neither of which is supplied. The operator \(L_S=i\partial_t+\frac{\chi}{2m}\nabla^2\) in §10.6 is never given a domain/self-adjointness statement, and the transition-probability/Hilbert-space structure is not derived. These are not merely formalities: they determine whether the claimed current conservation, orthogonality, and eigenstate expansion are well-defined.

**Why new relative to first wave:** Audit 01 F-13/F-14 note the phase multivaluedness and nondifferentiability; audit 02 F-12 notes the nonlocal action was not independently verified. This finding consolidates the missing operator/domain/boundary/regularization conditions and connects them to the total-derivative and nonlocal-action steps.

**Severity:** Medium.

**Correction / next check:** Specify function spaces, fall-off/boundary conditions, and a regularization/self-energy prescription; define \(\theta\) and currents distributionally around vortices; state the domain of \(L_S\); show that total-derivative and compact-support steps are valid for the stated class.

---

### GAP-20 — **Medium** — The paper’s own effective theory has no renormalization/EFT matching; the QED-renormalization critique applies to its own UV completion

**Location:** §3.2 p. 10; §10.3 pp. 42–44; §10.3.4 p. 51–52; §12 p. 89; Appendix C p. 93.

**Evidence:**
- `[OBSERVED]` p. 10: “Renormalization becomes necessary, absorbing infinities with arbitrary cutoffs. Such a divergence management procedure has neither explanatory power nor mathematical legitimacy.”
- `[OBSERVED]` p. 43: “the true ontic Lagrangian must be nonlocal… an infinite search space”; p. 44: the dimension cutoff is “mainly heuristic”; p. 51–52: dimension-6 terms leave three new parameters “determined experimentally,” to be set to zero if experiment matches.
- `[OBSERVED]` p. 89: the paper disclaims particle-physics/QED claims and says no soliton solution was produced.

**Analysis:** `[INFERENCE]` If the effective \(L_e+L_{\rm int}\) is quantized after canonical normalization, it is scalar QED (plus higher-dimension operators), which requires renormalization and has its own UV issues (e.g., a Landau pole in pure scalar QED); the paper’s dismissal of renormalization as illegitimate therefore cuts against its own quantized description. If the theory is purely classical (as the paper mostly presents), it cannot generate quantum loop effects such as the electron \(g-2\) or the Lamb shift, and the “derivation” of quantum mechanics must explain why no quantum loops appear. In either case, no Wilsonian matching between the unknown nonlocal \(\Phi\) theory, the mass \(m\), the couplings \(g_1,\kappa\), and the dimension-6 coefficients is supplied; the dimension-6 parameters are simply dropped by assertion, and no cutoff scale is tied to the Schwinger scale or any experiment.

**Why new relative to first wave:** Audit 07 L-06 criticizes the paper’s unfair characterization of QED renormalization; audit 02 F-05/F-11 critiques the dimension cutoff. This finding reverses the critique: the paper’s own scalar-QED EFT is renormalizable only after canonical normalization, and its required nonlocal UV completion is outside the EFT; no matching or loop-consistency argument is given.

**Severity:** Medium (conceptual; does not invalidate the low-energy algebra but blocks any claim of a fundamental “no-renormalization” theory).

**Correction / next check:** State whether the model is classical or quantized; if quantized, supply the renormalization/EFT matching and acknowledge the Landau pole/UV completion; if classical, explain how quantum loop observables are recovered and stop contrasting with QED renormalization.

---

### GAP-21 — **Low** — §6.1’s “the radius proves infinite” is vacuous: a point charge’s Coulomb field also extends to infinity

**Location:** §6.1 p. 20.

**Evidence:**
- `[OBSERVED]` p. 20: “Under the present treatment, however, the radius proves infinite, spanning all of spacetime (for an infinitely old electron, at least), because the electron constitutes the field creating the interactions—and the field possesses no outward limit.”

**Analysis:** `[DERIVED]` Every charged object with a \(1/r^2\) Coulomb tail—including a point particle and a rigid charged sphere—has a field extending to infinity. Field extent therefore does not distinguish the soliton from the point/rigid alternatives the paper seeks to eliminate; the relevant “radius” is the support of the charge/energy density (or the form-factor scale), not the field’s infinite tail. The paper later defines \(\rho_q=q\rho\) with \(\rho\propto T^{00}\), which returns to a localized density; that makes the “infinite radius” sentence rhetorical rather than a physical distinction.

**Why new relative to first wave:** Audit 01 F-04 treats the charge-density/Coulomb-tail inconsistency quantitatively; audit 00 F-05 treats the electron-radius bounds. Neither flags this specific logical non sequitur in §6.1.

**Severity:** Low.

**Correction:** Replace “radius proves infinite” with “the field (and its Coulomb tail) extends to infinity; the charge/energy density has a finite core scale,” and define the relevant radius.

---

### GAP-22 — **Low** — “A static electric field implies a static magnetic field” is false

**Location:** §11.2.2 p. 63.

**Evidence:**
- `[OBSERVED]` p. 63: “Yet, if the electric field was zero, how could that be? A static electric field implies a static magnetic field.”

**Analysis:** `[DERIVED]` Maxwell’s equations allow a static magnetic field with \(\mathbf E=0\) (e.g., a permanent magnet or a persistent current), and a static electric field does not imply a magnetic field. Faraday’s law gives \(\nabla\times\mathbf E=-\partial_t\mathbf B\); \(\mathbf E=0\) implies \(\partial_t\mathbf B=0\), not \(\mathbf B=0\). Ampère’s law in a superconductor with no current gives \(\nabla\times\mathbf B=0\), still allowing a constant \(\mathbf B\); the Meissner condition \(\mathbf B=0\) in the bulk is an additional empirical boundary condition, not a consequence of \(\mathbf E=0\). The sentence is a conceptual slip in the historical setup of the London derivation (the subsequent algebra is unaffected).

**Why new relative to first wave:** Audit 02 F-04/F-05 and 03 F-05 treat the London derivation assumptions; none flags this sentence.

**Severity:** Low.

**Correction:** Replace with the correct Maxwell statement: \(\mathbf E=0\) makes \(\mathbf B\) static; the Meissner effect requires the separate observed condition \(\mathbf B_{\rm bulk}=0\) (and, in the paper, the phase-locked condensate assumption).

---

### GAP-23 — **Low** — The London derivation assumes \(\nabla\times\nabla\theta=0\) (no vortices), while §11.3’s promised flux-quantum section relies on \(\oint\nabla\theta\cdot d\mathbf l=2\pi n\)

**Location:** §11.2.2 p. 65 Eq. (181); §11.3 p. 66.

**Evidence:**
- `[OBSERVED]` p. 65, Eq. (181): “\(\mathbf j=\rho\nabla\theta\Rightarrow\nabla\times\mathbf j=\nabla\times(\rho_t\nabla\theta)=\rho_t\nabla\times(\nabla\theta)=0\).”
- `[OBSERVED]` §11.3 p. 66 placeholder: “the spinless soliton creates the same ‘magnetic flux quantum’… due to phase coherence, but from the phase function only and because of its undefined nature when \(\rho=0\), much like a vortex integral, \(\nabla\theta\cdot d\mathbf l=2\pi n\).”

**Analysis:** `[DERIVED]` Eq. (181) explicitly assumes \(\nabla\times\nabla\theta=0\), i.e., a vortex-free, simply connected phase; it cannot describe Abrikosov vortices or the phase-singular core where \(\rho=0\) and \(\oint\nabla\theta\cdot d\mathbf l=2\pi n\). The London screening derivation also assumes constant \(\rho_t\) and \(\nabla\theta=0\) in the ground state (p. 64–66), so it cannot support the promised flux-quantum/vortex calculation without a new solution including vortex cores. Since §11.3 is a placeholder, the paper has no derivation of either the Meissner screening with vortices or the flux quantum.

**Why new relative to first wave:** Audit 03 F-07 notes that §11.3 is absent; audit 00 F-19 notes the ring model. This finding identifies the inconsistent assumption in the existing London derivation (Eq. 181) relative to the planned vortex section.

**Severity:** Low (the missing section is already noted; this adds the equation-level conflict).

**Correction / next check:** Either restrict the London derivation explicitly to the vortex-free Meissner state and drop any flux-quantum claim, or include vortex-core boundary conditions and derive \(\oint\nabla\theta\cdot d\mathbf l=2\pi n\) before using Eq. (181).

---

### GAP-24 — **Low** — Notation/unit collisions and index slips: \(\kappa\), \(\gamma\), \(\delta\), \(f/\omega\), \(D^\mu\), \(\lambda_C/\bar\lambda_C\), and the hydrogen “cannot be in motion” claim

**Location:** Eq. (98)/(189) vs Eq. (253); §7 Lorentz \(\gamma\) vs Eq. (252) ring \(\gamma\); Eq. (246) \(\delta\) vs Appendix C; Eq. (139); Eq. (238)/(244); §8.1 p. 27 vs §11.4.5 p. 72–73.

**Evidence/analysis:**
- `[OBSERVED]` \(\kappa\) is the overall Lagrangian coupling in Eq. (98)/(189) (dimensionful) and the dimensionless core-size parameter in Eq. (253) \(a=\kappa\alpha R\). `[OBSERVED]` \(\gamma\) is the Lorentz factor in §§7–10 (Eq. 20, 24) and the ring-current factor in Eq. (252) \(I=\gamma e c/R\); \(\delta\) is the Kelvin core constant and then the BEC core parameter in Eq. (253). `[OBSERVED]` \(f\) (Hz) and \(\omega\) (rad/s) are interchanged; p. 55 calls \(\omega_0\) “around \(10^{20}\) Hz,” whereas \(\omega_0=mc^2/\hbar=7.763\times10^{20}\,\mathrm{rad\,s^{-1}}\) and \(f_0=1.236\times10^{20}\) Hz. `[OBSERVED]` Eq. (139) writes \(D^\mu=(\partial^t-i g_1\phi/2c,\nabla)\), but with metric \((+,-,-,-)\) the contravariant spatial component of \(\partial^\mu\) is \(-\nabla\); the sign is harmless after squaring in the electrostatic case but inconsistent with Eq. (134)/(135). `[OBSERVED]` compact and reduced Compton lengths \(\lambda_C\), \(\bar\lambda_C\) are used without a consistent distinction; Eq. (238) \(\omega_0=2\pi c/\lambda_C\) uses the ordinary Compton wavelength while Eq. (244) defines \(\bar\lambda_C=\hbar/(mc)\).
- `[OBSERVED]` §8.1 p. 27: “The circulation of energy within a soliton travels at light speed \(c\).” §11.4.5 p. 72–73: “If the electron were in motion, it would match the behaviour of a dipole antenna. Hence, it cannot be in motion… As it does not radiate, it does not move either.” The paper never distinguishes the internal energy circulation (claimed at \(c\) even at rest) from center-of-mass/envelope motion; a time-dependent internal current distribution can radiate unless symmetry/source cancels it, and the bound-state argument does not address this.

**Why new relative to first wave:** Audit 00 F-23 notes f/ω and some notation slips; this finding adds the \(\kappa\)-coupling vs \(\kappa\)-core parameter, \(\gamma\) Lorentz vs ring-current, \(\delta\), \(D^\mu\) spatial sign, \(\lambda_C/\bar\lambda_C\), and the rest-circulation/no-motion contradiction. These are fixable presentation defects but matter for cross-section reproducibility.

**Severity:** Low.

**Correction / next check:** Rename Appendix C parameters (\(\kappa_{\rm core}, \gamma_{\rm ring}, \delta_{\rm core}\)), define \(f\) vs \(\omega\) and \(\lambda_C\) vs \(\bar\lambda_C\) once, fix \(D^\mu\) spatial sign, and distinguish internal circulation from envelope motion.

---

## 5. Coverage matrix for the requested audit areas

| Requested area | What this pass checked | New GAP / first-wave status |
|---|---|---|
| Stress-energy conservation/signs | Eq. (10)–(13), (15)–(22), (168), (179), (190); field-only vs total \(T^{\mu\nu}\); source term; total stress for nonlocal sector | **GAP-02, GAP-06**, GAP-18; prior 01 F-05/F-10, 02 F-02 |
| Lorentz covariance of full nonlinear theory | Local covariant \(L\), unknown \(\Phi\), nonlocal kernel, Eq. (80), preferred-frame/no-signaling, transformed phase/density | **GAP-06**, GAP-10; prior 00 F-04/F-17, 01 F-12, 07 L-07 |
| Causality/unitarity/energy conditions | No Hamiltonian, ghost/Ostrogradsky beyond higher derivatives, positivity/boundedness, energy conditions, retarded prescription | **GAP-06** new; only literature mention in prior 07 §3.2 |
| Charge quantization/topology | Eq. (6), (33), (42), (48), \(S^1\) winding, flux placeholder, Noether charge vs vorticity | **GAP-05**, GAP-23; prior 00 F-02/F-11/F-14, 07 L-02 |
| Soliton spin/statistics | Complex scalar EFT, Finkelstein–Rubinstein, pass-through phase shift, Pauli/Fermi–Dirac, \(g-2\), SU(2) | **GAP-04** new detail; prior 00 F-02/F-09, 07 L-10 |
| Renormalization/EFT consistency | Dimension counting, \(\kappa\) dimensions, dim-6 parameters, scalar-QED loops/UV, no canonical matching | **GAP-01, GAP-20**; prior 02 F-05/F-10/F-11, 07 L-06 |
| Nonrelativistic reduction assumptions | Static electrostatic \(A=0\), positive frequency, moderate \(\lvert q\phi\rvert\), dropped \(A^2\), \(\partial_t\phi=0\), nuclear domain | **GAP-11**; prior 02 F-08, 03 F-08 |
| Classical/quantum correspondence | No \(\hbar\to0\)/eikonal limit; \(\chi\) fixed not parameter; double-slit/measurement; scalar bosonic field | **GAP-08**, GAP-04; prior 00 F-16, 07 L-02, 08 A-03 |
| Born rule/measurement | \(\rho\ge0\) vs \(\rho_q<0\), normalization, no detector/collapse, Bohmian hidden variables vs Appendix B | **GAP-08**; prior 00 F-04/F-16, 07 L-02, 08 A-03 |
| Semiclassical limits | No derivation of classical trajectories/rays, no limit showing quantum effects vanish at large action; Lamb/hydrogen expansion | **GAP-08, GAP-11, GAP-12**; prior 03 F-01/F-09 |
| Hidden variable/Bell details | Field as beable; nonlocal dynamics absent; Bohm reliance; measurement independence/superdeterminism; no-signaling; Appendix B | **GAP-06, GAP-08**; prior 00 F-04, 07 L-07, 08 A-11 |
| Physical dimensions of \(\chi,\psi,g_1,\kappa\) | \(\chi=J\,s\), \(g_1=2q/\chi\), \([\psi]=M^{3/2}\), \([\kappa]=M^{-1}\), \(g_1\) dimensionless in canonical scalar QED | **GAP-01**; prior 02 F-10; \(\chi,g_1\) dimensions otherwise consistent |
| Definitions of \(\rho,q,m,\omega_0\), \(q=-\lvert e\rvert\) | Eq. (6), (33), (37), (42), (48), (136)–(138), (198); sign/flip in Compton; mass origin | **GAP-02, GAP-05, GAP-07, GAP-17**; prior 01 F-04/F-17, 02 F-03, 03 F-06 |
| Maxwell sign conventions | Eq. (49), (168), (169), (178), (179), (190), (191); verified Eq. (169) c factor and Eq. (178)-(179) signs with corrected \(A^2\) | No new sign error beyond 02 F-02/F-03/F-07; Eq. (190) wrong known |
| Units/SI | c factors in \(T\), Poynting, \(S^\mu\), \(D^\mu\), Compton; \(f/\omega\); \(A^0=\phi/c\) | **GAP-14, GAP-16, GAP-24**; prior 00 F-23 |
| Tensor/index conventions | Metric (+---), \(P^\mu\), \(F^{\mu\nu}\), \(T^{\mu0}\), \(\partial^\mu\phi\); \(D^\mu\) spatial sign | **GAP-14, GAP-24**; prior 01 F-17; Eq. (52) verified |
| Missing operator/domain conditions | \(\psi\) at \(\rho=0\), \(\partial\theta\) singular, \(L_S\) domain, Hilbert/self-adjointness, measurement | **GAP-19**; prior 01 F-13/F-14 |
| Gauge-fixing choices | Lorenz gauge, residual gauge, \(g_3\), global U(1) vs local, \(\theta_0\) | **GAP-09**; prior 02 F-06/F-12 |
| Boundary conditions/falloff | Total-derivative drops Eq. (92)–(94), (99), Coulomb tail, nonlocal action, compact support | **GAP-19**; verified total derivatives under stated falloff, but boundary/falloff not derived |
| Total derivatives | Eq. (92)–(94), (99); identities correct; assumptions on \(\psi,A,F\) at infinity | No new algebra error; **GAP-19** covers missing boundary conditions |
| Unaddressed experimental bounds | Electron size/contact/g-2/EDM/lifetime covered by 07; Lamb/hyperfine/2p; positron annihilation; Proca/photon mass; electron scattering/cross-sections; preferred-frame/Lorentz tests | **GAP-03, GAP-12, GAP-18**; prior 07 L-05/L-13, 08 A-09; see list below |
| Cross-section/internal contradictions | \(\Phi\)/ψ, two \(T\), θ0 symmetry, Fig. 2 phase, Compton phase/current/mixing, \(R_H\), Proca | **GAP-02, GAP-07, GAP-09, GAP-10, GAP-13, GAP-14, GAP-17, GAP-18** |

**Experimental/phenomenological bounds not quantitatively addressed by the paper (and only partially by first wave):** electron charge radius/compositeness and contact interactions (07 L-05, 08 A-09); electron \(g-2\) and EDM (07 L-05); electron lifetime and \(m_p/m_e\) drift (00 F-12, 04 F-06); Lamb shift and hyperfine structure (08 A-07; now GAP-11/GAP-12); positron/positronium and pair-production/annihilation (GAP-03); photon mass/plasma screening from the Proca \(A^2|\psi|^2\) term (GAP-18); electron–electron/electron–photon scattering cross-sections beyond the Compton shift; and Lorentz-invariance/no-signaling tests of the unspecified nonlocal force (GAP-06). The paper provides no parameter-free prediction for any of these.

---

## 6. Independent calculations performed

- **Operator dimensions:** \([\rho]=M^3\), \([\psi]=M^{3/2}\), \([L_e]=M^5\), \([\kappa]=M^{-1}\); dimensions of Eq. (97) terms; confirmed GAP-01.
- **Coulomb nuclear potentials:** \(e^2/(4\pi\epsilon_0r)=1.714\) MeV at \(r=0.84\) fm (\(3.35m_ec^2\)), \(0.511\) MeV at \(r_e=2.82\) fm, \(3.73\) keV at \(\bar\lambda_C=386\) fm; confirmed GAP-11.
- **Table 1:** exact Compton predictions 69.732, 54.386, 56.279 EHz vs listed 69.28, 55.73, 55.13 EHz (deviations \(-0.65\%\), \(+2.47\%\), \(-2.04\%\)); extracted mean 123.7290 EHz, sample SD 3.9685 EHz, population 3.2403; confirmed GAP-15.
- **Rydberg:** Eq. (198) yields \(R_\infty=10{,}973{,}731.57\ \mathrm{m^{-1}}\); \(R_H=R_\infty/(1+m_e/m_p)=10{,}967{,}758.34\ \mathrm{m^{-1}}\); using \(g_1=2e/\hbar\) and true \(R_H\) gives \(\chi=1.0005446\hbar\); confirmed GAP-17.
- **Compton intermediate quantities:** \(S^\mu\) dimensional check and phase/current sign; \(j_i^0=-q c\rho_i\); normalization cross-term; transfer-function denominator no zero; confirmed GAP-07/13/14/16.
- **Proca screening:** \(k_{\rm screen}\bar\lambda_C=\sqrt{4\pi\alpha}=0.3028\), screening length \(3.30\bar\lambda_C\approx1.28\) pm for \(\rho\sim\bar\lambda_C^{-3}\); confirmed GAP-18 (order-of-magnitude `[DERIVED]/[INFERENCE]`).
- **Previously verified (not repeated):** Eq. (147) sign error (02 F-03); Eq. (100)/(168)/(190) sign error (02 F-02); Noether/current sign (02 F-07); Eq. (234) missing \(2\pi\) (03 F-02); R∞/R_H (03 F-08); Appendix C ring roots/limits (00 F-19/05 F1–F3); Table 1 angle error propagation (03 F-04/05 F4); electron-size/g-2/EDM bounds and numerical estimates (07 L-05, 08 A-09).

---

## 7. Confidence and remaining gaps

**Confidence:**
- **High** on the textual/equation-level findings that depend only on the paper: GAP-01, GAP-03, GAP-04, GAP-05, GAP-07, GAP-09, GAP-10, GAP-11, GAP-13, GAP-14, GAP-16, GAP-17, GAP-21, GAP-22, GAP-23, GAP-24. These rest on direct quotes/equations and independent algebra.
- **High** on the numerical re-checks in §6 (Table 1, Rydberg ratio, Coulomb potentials, operator dimensions, current signs, transfer-function monotonicity).
- **Medium** on the physical/inferential consequences that depend on the unspecified soliton density or nonlocal dynamics: GAP-02, GAP-06, GAP-12, GAP-18, GAP-19, GAP-20. These identify missing derivations/consistency conditions rather than proving no possible completion exists.
- **Low** on any claim about whether a future explicit nonlocal Lorentz-invariant model could be stable or unitary; the present paper does not specify one, so the audit can only say it is unproved, not impossible.

**Gaps/limits of this pass:**
- The full X/Bluesky timeline was not re-read post-by-post; public-claim findings rely on the supplied claim register and first-wave audits, and are not repeated here.
- The original Campion lab report [71] and Knoll textbook [72] are not in the source folder; Table 1 row checks use the printed values only, as did the first wave.
- External literature/prior-art references and experimental bounds were not re-searched from scratch; where cited, they are the previously audited references (07 L-05/L-06/L-10, 04). No new bibliographic claims are fabricated.
- No full re-derivation of every equation in §§1–12 was attempted; the new findings focus on the assigned conceptual/consistency areas and on targeted algebra. Selected PDF pages were rendered to verify that large parentheses and factors omitted by `pdftotext -layout` were not mistaken for paper errors (e.g., Eqs. 142–152 on p. 55–56; Eq. 169 p. 61; Eq. (52) p. 33; Fig. 2 p. 28).
- The paper’s central unknown—an explicit nonlinear/nonlocal \(\Phi\) action and soliton solution—remains unspecified, so questions of exact stability, unitarity, energy conditions, and topology cannot be settled from the artifact; they are recorded as gaps, not asserted impossibilities.

**Bottom-line recommendation:** Keep the first-wave NO-GO for the headline claims. Treat the paper as a conditional spinless scalar reconstruction with a number of new internal inconsistencies (GAP-01, GAP-05, GAP-07, GAP-14, GAP-17) and missing foundational derivations (GAP-02, GAP-03, GAP-04, GAP-06, GAP-13, GAP-18, GAP-19, GAP-20). Do not cite the paper as a derivation of quantum mechanics, a spin-1/2 electron model, a charge-quantization mechanism, a nonlocal Lorentz-invariant completion, or a measurement/Born-rule derivation.
