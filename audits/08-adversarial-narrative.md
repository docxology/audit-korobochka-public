# 08 — Adversarial Narrative / Red-Team Read: *Relativistic Soliton Mechanics*

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (Zenodo 18109461; DOI 10.5281/zenodo.18109461; 31 Dec 2025; 104 PDF pages).
**Public record:** `@cirnosad` X root `2001336739877830780` and Bluesky mirror claims in `cirnosad-claims.md`.
**Scope:** Independent adversarial read of the whole artifact (all sections and appendices; PDF pages checked for key equations), the public claim register, and the X root capture. No other audit outputs were read. Labels: **[OBSERVED]** = directly quoted/seen; **[DERIVED]** = local calculation/logic; **[INFERENCE]** = judgment; **[UNVERIFIED]** = could not access.

**Third-wave validation note (`audits/26-redteam-foundations-validation.md`):** headline verdict stands. Normalizations: `A-04` (“no new result/unfalsifiable”) is **Major** rather than Critical (the model is incomplete/unspecified, not logically unfalsifiable; public overclaim is already D-01/A-13); `A-12` duplicates Critical `F-01` and should not be counted separately as Medium; `A-11` normalizes **Medium** (largely extends F-02/F-04/GAP-06). All other required-tier findings validated; audit 26 adds `W3-FND-01`–`05`.

---

## 1. Bottom-line verdict

**Verdict: NO-GO on the headline claims as stated.** The paper is a mixed artifact: (i) a largely standard relativistic wave-mechanics/effective-field-theory reconstruction written with `χ` in place of `ℏ`; (ii) an unconstructed and ultimately unspecified soliton ontology; and (iii) a historical/philosophical narrative and a rejected toy calculation of `α`. It does **not** establish that quantum mechanics is derived from classical nonlinear electromagnetism without postulates, that the electron is the sole permissible ontology, or that the abstract/headline claims are supported at the stated level.

**What survives:** The standard algebraic pieces—relativistic stress-tensor kinematics, the free Klein–Gordon equation, scalar-QED minimal coupling, the Rydberg formula algebra, and the London screening algebra—are mostly correct or salvageable. The paper has real pedagogical and interpretive interest as a *conditional* reconstruction: *if* one assumes a stable single-frequency charged soliton with rest frequency `ω0` and identifies `χ = ℏ`, then standard spinless relativistic wave mechanics follows. But that is a very large "if," and it is not the claim made by the abstract, conclusion, or public posts.

**Why the headline fails (compounding chain):**
1. **A-01** No soliton solution or nonlinear Lagrangian is constructed; the existence, stability, mass, charge, spin, and single frequency are assumed.
2. **A-02** `χ` is defined as `E0/ω0`, so `E = χω` is a kinematic identity for one assumed object, not a derivation of the Planck relation.
3. **A-03** The "quantum mechanics" delivered is a spinless local wave equation without Born-rule/measurement dynamics, spin/Dirac/statistics, or entanglement; the local Lagrangian contradicts the nonlocality invoked to dismiss Bell.
4. **A-04** The paper admits it derives no new result and rejects its only novel `α` construction, so the framework has no demonstrated falsifiable content beyond standard QM.
5. **A-13** The live public "fine structure mystery solved" root uses the exact `γ = 2` branch that Appendix C calls "physically impossible," and other public claims (Dirac derivation, chapter 11 derivation, 0.03% result) do not match the artifact.

**Recommendation:** NO-GO for publication as a physics derivation with the present headline claims. GO-WITH-CONDITIONS only for a reframed interpretive/pedagogical essay after: (a) retracting/correcting the public overclaims and adding an erratum mapping; (b) removing "most general/unique," "without postulates," "sole ontology," and "independent of `ℏ`" until defined/proven; (c) fixing the nonrelativistic algebra and the normal-metal/Cooper-pair conventions; and (d) clearly separating the conditional reconstruction from any physical soliton model.

---

## 2. Ranked objections (A-01 – A-14)

| Rank | ID | Severity | Objection (short) | Primary headline attacked |
|---:|---|---|---|---|
| 1 | A-01 | Critical | No soliton solution; existence/stability assumed; derived equations are linear and contain no soliton | Soliton ontology; "electron is sole permissible" |
| 2 | A-02 | Critical | Planck/de Broglie derivation is definitional/kinematic; single-frequency assumption; one species; `χ = ℏ` fitted | Derivation "without postulation"; `χ` |
| 3 | A-03 | Critical | No Born rule/measurement, spin/Dirac/statistics, or multiparticle/entanglement; local Lagrangian vs Bell nonlocality | "Quantum mechanics emerges" |
| 4 | A-04 | Critical | Unfalsifiable/no new prediction; self-admitted; only novel `α` claim rejected; public claims overrun artifact | Whole program |
| 5 | A-05 | High | "Unique Lagrangian" proof is incomplete and conditional; heuristic cutoff; true theory is stated to be nonlocal/nonlinear | "Most general ... uniquely yields" |
| 6 | A-06 | High | Room-temperature `\|ψ\|²` cancellation is wrong; London/Cooper-pair conventions ambiguous; `λ_L` fit, not derivation | London equation; coupling `g1` |
| 7 | A-07 | High | KG→Schrödinger algebra has a sign/convention error; KG admits wrong fine structure; Lamb-shift misattribution | Schrödinger derivation; hydrogen analysis |
| 8 | A-08 | High | Mass, charge magnitude/sign, spin, quantization, `g≈2` not derived; paper's own §4 criteria unmet | "Sole ontology"; no postulates |
| 9 | A-09 | High | Energetics/stability: pure-EM soliton has no allowed size; field at Compton radius is only `αE_c`; `r_e` field is `E_c/α` | "Near Schwinger limit" |
| 10 | A-10 | High | Blackbody/photoelectric/Compton are qualitative/kinematic; `ω0` extraction is standard Compton frequency; Table 1 error propagation | Experimental validation; `ω0` independent of `ℏ` |
| 11 | A-11 | Medium–High | Hidden contradictions: `B=0` at rest vs magnetic moment; acausality vs Lorentz invariance; AB dismissive; worldtube unspecified | Lorentz invariance; ontology |
| 12 | A-12 | Medium | "Process of elimination" is philosophical/incomplete; false trichotomy; QFT/renormalization dismissed; priority claims unsupported | "Sole permissible" |
| 13 | A-13 | High | Public X/Bluesky claims contradict the artifact (live root `γ=2`; chapter 11 absent; 0.03% not in paper; Dirac out of scope) | Public headline; credibility |
| 14 | A-14 | Medium | Appendix C ring "rejection" is parameter-dependent, not a theorem; `γ=2` fit is a choice; `α` remains unexplained | Appendix C; fine-structure claims |

---

### A-01 — [Critical] No soliton is constructed, and the derived equations contain no soliton

**Headline target:** Electron as stable localized EM soliton; "sole physically and logically permissible ontology."

**Evidence [OBSERVED]:**
- Abstract p. 1: *"Through a process of elimination, the sole physically and logically permissible ontology of particles emerges: vortex-type solitons emerging from the nonlinearity of the medium near the theoretically suggested Schwinger limit."*
- p. 4: *"The aim here lies not in 'proving' electrons are solitons. The demonstration proceeds differently: solitons represent the only viable ontological candidate..."*
- p. 16: *"Since a convergent nonlinear description of electrodynamics remains unavailable, elimination of all candidates with certainty proves impossible."* And: *"Hopfions prove unstable when governed by simple Lagrangians (see Derrick's theorem) though nonlocality in the field dynamics bypasses the restriction."*
- p. 21: *"The origin of mass is therefore left out of the remit of this paper."*
- p. 89: *"Now one objection might be that a soliton solution was never actually produced. Fair, but unreasonable."*
- p. 89: *"the question that should be haunting the mind of the reader is what form the nonlinear nonlocal Lorentz-invariant restorative force takes."* The answer is never given.
- §10.6 p. 57: *"The bilinear property fails"* for multi-body; *"It cannot deal with the soliton passing through the nucleus..."*

**Why fatal/damaging [INFERENCE]:** The central object is assumed rather than constructed. No nonlinear field equation, energy functional, or static solution is exhibited; no stability, no topology, no quantization of charge, no spin, and no mass are derived. The equations actually derived—free Klein–Gordon and then Schrödinger—are linear wave equations and have no stable localized soliton solutions of their own; a localized solution disperses. The unknown nonlocal nonlinear sector is said to do all the binding work, but it never appears in any equation. The Newton analogy fails: `F=ma` is a closed dynamical law with predictive consequences; here the dynamical law for the soliton is precisely what is missing. Calling the soliton "deduced to exist as a necessity" (p. 89) is a philosophical premise, not a construction.

**What the author must prove:** Specify a Lorentz-covariant nonlinear (and if needed nonlocal) action for the unified field `Φ`; exhibit a finite-energy, static (or stationary) solution with charge `e`, mass `m_e`, spin 1/2, `g≈2`, and a single rest frequency; prove spectral and nonlinear stability, and show the low-energy effective description reduces to the derived equations. Without a solution, the entire conditional chain has no physical premise.

**Remediable within stated program?** No in the present paper. It requires a substantive new nonlinear model and stability proof. A paper that merely assumes such a solution may be a programmatic essay, not a derivation.

---

### A-02 — [Critical] Planck/de Broglie derivation is a kinematic tautology; single frequency and one species assumed

**Headline target:** Planck and de Broglie relations derived without postulation; `χ` becomes a constant ratio via Lorentz invariance alone.

**Evidence [OBSERVED]:**
- Eq. (14), p. 23: *"χ ≡ E0/ω0"*—the definition.
- Eqs. (21)–(30), pp. 24–25: boost of `P^μ` gives `E=γE0`, `p=γE0v/c²`; boost of a local phase gives `ω=γω0`, `k∥=γω0v/c²`; dividing gives `E=χω`, `p=χk`.
- p. 25: *"Strictly speaking, the p and k entering (31) are defined at different levels... Comparison requires definition of an effective wave 4-vector K^μ... the averaging preserves proportionality"*—an acknowledged gap patched by assertion.
- p. 25: *"the derivation applies to only one soliton species; no claims about universality of internal-frequency relations between species have been put forward."*
- p. 17: breather exclusion rests on *"One may speculate strong nonlinearities near the Schwinger limit permit 'dark' internal modes..."* and *"Since zero such framework exists, a single phase frequency of energy constitutes the prudent deduction."*
- pp. 97–98: *"It would not be surprising if people discover that ℏ is very specific to electrons at some point in the distant future..."*

**Why fatal/damaging [DERIVED]:** Once one assumes (i) a localized soliton with a rest-frame scalar phase oscillating at `ω0`, (ii) energy transforms as `E=γE0`, and (iii) `χ` is *defined* as `E0/ω0`, the relation `E=χω` is algebraically unavoidable. It is a definition plus a boost identity for a single object, not a derivation of quantization or of Planck's constant. The existence of a well-defined single rest frequency is an input; the paper itself admits dark/breather modes could evade the single-frequency argument but excludes them by absence of a framework. The derivation is explicitly electron-only; no universality of `ℏ` across species is derived, and Appendix C even suggests `ℏ` could be species-dependent. That is the opposite of deriving quantum mechanics, whose `ℏ` is universal. Also, the local 4-vector in Eq. (26), `k^μ=(ω0/c,0,ky,kz)`, is not on the rest-frame mass shell when the transverse terms are nonzero; the subsequent coarse-graining (`K^μ`) is asserted to preserve the boost relation, not proven.

**What the author must prove:** A dynamical reason for a single quantized rest frequency (not an assumption); a derivation of a conserved, universal `χ` across species; and a proof that the coarse-grained phase gradient transforms as the massive four-vector used in Eqs. (27)–(31). Alternatively, state plainly that `E=χω` is a definitional/kinematic identity for one species, not a derivation of the Planck relation.

**Remediable within stated program?** Partly by relabeling; the universality/quantization claim is not remediable without a real soliton dynamics.

---

### A-03 — [Critical] "Quantum mechanics emerges" is not delivered: no Born rule/measurement, no spin/Dirac/statistics, no entanglement

**Headline target:** Derivation of quantum mechanics from classical nonlinear electromagnetism without quantum postulates.

**Evidence [OBSERVED]:**
- p. 4: *"As an equivalent density and current emerge from a field-coupled Lagrangian formulation, the Born rule follows as a corollary via the ontic charge density—not via postulate."* And: *"One caveat: spin lies outside the present scope..."*
- p. 31: *"ψ ceases to function ontically and becomes an epistemic object... The epistemic ψ suffices for many applications."*
- p. 54, n. 38: *"The spurious negative 'energy' solutions of the Klein–Gordon equation are ignored."*
- p. 57, n. 40: *"The Pauli equation would of course cover spin."*
- p. 57: *"The bilinear property fails"* for multi-body; *"It cannot deal with the soliton passing through the nucleus..."*
- p. 70: Born's rule *"was demonstrated to be trivially true by construction."*
- p. 89: *"the realist view has... been restored up until 1928"*; spin/Dirac excluded.
- Appendix B, p. 92: *"Bell's theorem is not relevant here; the framework does not deal with local 'hidden variables' but a continuous spacetime-filling ontic field."*
- p. 29, n. 17: *"causality goes unpostulated"*; *"Lorentz invariance possesses zero temporal directional preference either."*
- p. 76: transition probabilities *"lies beyond the present scope"*; §11.4.8 critiques Fermi's golden rule without replacing it.

**Why fatal/damaging [INFERENCE]:** Quantum mechanics is not merely the free Schrödinger equation. Its empirical content includes superposition and interference, Born-rule probabilities for outcomes, measurement/localization, spin-1/2 and Dirac fine structure, fermionic statistics/Pauli exclusion, and multiparticle entanglement. The paper derives a classical complex scalar wave equation for one spinless object; it does not derive measurement outcomes, the Born rule as a probability law, or spin/statistics. Declaring the theory nonlocal to dismiss Bell is not enough: the only derived Lagrangian (Eqs. 95–98) is local, and no nonlocal term is specified; a local field theory cannot reproduce Bell-violating correlations. The paper's "epistemic ψ" admission further undercuts the claim that the wavefunction is ontic; it does not supply the measurement dynamics. Discarding negative-frequency KG solutions and declaring the Pauli equation will "of course cover spin" are undeveloped placeholders, not derivations.

**What the author must prove:** A dynamical derivation of definite outcomes and Born probabilities from the soliton ontology; a derivation of spin/SU(2), Dirac/Pauli structure, and spin-statistics; and a Lorentz-invariant nonlocal formulation that reproduces Bell correlations while showing no-signaling (or explicitly abandon Lorentz-invariant dynamics beyond kinematics). Until then, the claim must be restricted to a nonrelativistic spinless wave equation.

**Remediable within stated program?** Not within the present paper. It is a multi-decade program; the abstract should not claim "quantum mechanics."

---

### A-04 — [Critical] No new result/falsifiable prediction; self-admitted and public claims overrun the artifact

**Headline target:** Game-changing derivation/solution; "sole permissible ontology"; public "proven" claims.

**Evidence [OBSERVED]:**
- p. 89: *"the strongest objection would be that no new results have been derived, just a restructuring of how old ones are reached—which is precisely correct."*
- p. 90: *"no claim is made to get further than that point"* (1928).
- Appendix C, p. 93: the mechanics *"renders no claims about subatomic interactions and cannot classify or predict all the masses, decays, structures, group isomorphisms and symmetries..."*
- p. 97: *"The toy ring electron theory must be rejected as physically impossible on geometric grounds."* This is the only novel quantitative attempt.
- Public C-01 (17 Dec 2025): *"History is made: Fine structure mystery solved?"*; *"my model may have solved... the origin of the fine structure constant"*; *"This will be in chapter 11 of my paper."* Public C-14/C-15 (15 Jan 2026): *"I disprove this directly in the paper"* / *"I prove that it is a required relation for an electron."* Public C-08: *"I've introduced zero new physics in it."*

**Why fatal/damaging [INFERENCE]:** The paper itself concedes it derives no new empirical result; the only novel number (ring-model `α`) is rejected; the framework contains free constants (`χ`, `g1`, `κ`, an unspecified nonlocal force, and higher-dimension terms) that can be adjusted. There is no parameter-free prediction that distinguishes the soliton ontology from standard spinless QM. "No new physics" also contradicts the introduction of a new nonlocal nonlinear restoring force, `χ`, and nonlocal hidden-variable-like ontology. A theory that accommodates any discrepancy by deferring to an unspecified nonlinear sector is not falsifiable as stated. At the same time, the public record claims a solved fine-structure constant and proof of quantum mechanics. This gap between artifact and public claim is itself a headline-level failure.

**What the author must prove:** At least one parameter-free, discriminating prediction (beyond known QM) with a specified model and error budget; otherwise, relabel the work as an interpretive/pedagogical reconstruction. Public claims must be corrected/retracted to match the artifact.

**Remediable within stated program?** Reframing/retraction yes; genuine falsifiable physics requires a specified model and prediction.

---

### A-05 — [High] The "most general/unique Lagrangian" proof is incomplete, heuristic, and outside the paper's own true theory

**Headline target:** "The most general second-order Lagrangian... uniquely yields the London and Klein–Gordon equations" (abstract, p. 1).

**Evidence [OBSERVED]:**
- p. 43: *"the true ontic Lagrangian must be nonlocal."*
- p. 44: *"As the dimension of charge has no concrete definition, the approach remains mainly heuristic."* Also *"the value 1 is taken for consistency."*
- p. 45: *"the search is restricted to terms up to dimension 4."*
- p. 51: *"for this linearized coupling to be unique, the analysis cannot simply stop at dimension 4 but must continue to dimension ∞, because the dimensional argument was purely heuristic."*
- p. 51: dimension 6 leaves *"7 monomials... 4 terms, with 3 new independent parameters whose values must be determined experimentally"*; these are discarded because *"spin corrections and soliton-soliton interaction would dominate."*
- p. 51: *"From dimension 7 onward, there are only monomials that leave behind nonlinear terms... so the search ends there."*
- p. 50–51: `g2 = g1^2/4` is fixed by requiring compatibility with gauge choices; global `θ0` symmetry and gauge invariance are imposed.

**Why damaging [INFERENCE]:** The theorem is conditional on a truncated, local, bilinear EFT with a heuristic operator dimension and unspecified symmetry assumptions. The author explicitly acknowledges that the true ontic Lagrangian is nonlocal and nonlinear—exactly the class excluded from the uniqueness proof. Higher-dimension terms are dropped by assertion, and the cutoff is admitted to be "mainly heuristic." What remains is essentially standard scalar QED minimal coupling, whose `A²|ψ|²` coefficient `g1²/4` is well known. "Unique" is therefore true only in a tautological/truncated sense, not as a derivation from the soliton ontology. The abstract's "most general" claim is unsupported by the paper's own text.

**What the author must prove:** Define the EFT class and symmetry assumptions explicitly; include all dimension-6 terms and show they are negligible/decouple for the electron; or derive the nonlocal nonlinear theory and show its low-energy limit. Otherwise, remove "most general/unique" from the abstract and call it a conditional low-energy construction.

**Remediable within stated program?** By weakening claims and adding an EFT qualification, yes; genuine uniqueness requires the UV completion.

---

### A-06 — [High] Room-temperature `|ψ|²` cancellation is wrong; Cooper-pair conventions ambiguous; London derivation is a fit

**Headline target:** Derivation of London equation and determination of `κ`, `g1` from room-temperature Coulomb + superconductivity.

**Evidence [OBSERVED]:**
- Eq. (168)–(173), pp. 61–62: Maxwell equation includes `κ g1²/2 A_ν |ψ|²`; at room temperature the paper writes *"Interference results, along with overall cancellation of |ψ|², rendering the density indistinguishable from thermal noise"* and sets `E[ψ*ψ]` term to zero.
- p. 64: *"At room temperatures... the ρt term cancels out, leaving only the transport current."*
- p. 64: *"a 'Cooper pair' acting as a composite spinless particle. No reliance on such a theory is necessary..."*
- Eqs. (187)–(189), p. 65: `λ_L² = m/(μ0 n_s q²)`; `κ g1² = 2q²/m`; `g1 = 2q/χ`, `κ = χ²/(2m)`.
- Eq. (192), p. 66: `J_s = (n_s q/m)(χ∇θ - qA)`.
- p. 66: *"The 'un-derivable' London equation was derived without any postulation."*
- §11.3, p. 66: *"Flux Closure — [To be completed in the final revision of this paper...]"*

**Why damaging [DERIVED/INFERENCE]:**
1. **Decoherence does not cancel `|ψ|²`.** For a sum of solitons with random phases, the *off-diagonal interference* terms average to zero, while `Σ|ψ_i|²` (the positive diagonal density) remains. Thus the `A_ν|ψ|²` term in Eqs. (168)/(173) does not vanish as claimed. If it survives, Eq. (173)–(175) is not the vacuum Coulomb law; the photon acquires a density-dependent mass/plasma-like term. The same `A_ν|ψ|²` term is exactly what produces the London equation in §11.2.2; it cannot be absent in normal metals and present in superconductors merely because phases are random. The paper must define a macroscopic coarse-grained order parameter and show a renormalization/cancellation mechanism; none is given.
2. **Cooper-pair normalization is ambiguous.** If the superconducting carriers are pairs (`q=2e`, `m=2m_e`, `n_s` pair density), then Eq. (188) gives `κ g1²=4e²/m_e` while Eq. (175) still gives `κ g1=eχ/m_e` (since `q/m` is unchanged), yielding `g1=4e/χ`—in conflict with `g1=2e/χ` required by hydrogen/Rydberg (Eq. 189). If instead electron values are used with `n_s` electron density, Eq. (192)'s pair-phase current is off by a factor of 2 in the phase pairing. The paper never states a consistent set of `(q,m,n_s,θ)` for pairs.
3. **The London result is fitted, not predicted.** `λ_L` and `n_s` are measured inputs; Eq. (188) is used to extract `κ g1²`; `g1` is fixed separately by room-temperature Coulomb/hydrogen. The derivation reproduces the London form only after fitting the coefficient to data. Flux quantization—the most distinctive quantum signature—is left as a placeholder.

**What the author must prove:** A proper many-body coarse-graining showing why the diagonal `A_ν|ψ|²` term is absent or renormalized in a normal metal; a consistent Cooper-pair convention with explicit `q=2e`, `m=2m_e`, `n_s`, and phase factor `2`; a parameter-free derivation of `λ_L` or `T_c` (or explicit acknowledgement that the coefficient is fitted); and completion of the flux-quantization section.

**Remediable within stated program?** The algebra/conventions can be fixed, but the normal-metal cancellation claim requires a real macroscopic derivation; flux quantization and `T_c` are absent.

---

### A-07 — [High] Nonrelativistic derivation has a sign/convention error; KG's wrong fine structure and Lamb-shift misattribution

**Headline target:** KG → Schrödinger derivation; hydrogen atom and Lamb-shift analysis.

**Evidence [OBSERVED]:**
- Eq. (147), p. 55: the product-rule result is printed as *"− (ω0 − g1φ/2)² Ψ e^{−iω0t}"*.
- Eq. (148), p. 55: same *"−(ω0 − g1φ/2)²"* sign. (The `1/c²` and `1/(2ω0)` prefactors in Eqs. (148)–(151) are present as brackets in the PDF; the defect is the sign/convention inconsistency, not a dropped `c` factor.)
- p. 54: *"The Klein–Gordon equation predicts the wrong kind of fine structure for hydrogen!"*
- p. 54, n. 38: negative-energy KG solutions *"ignored."*
- p. 10: *"the Lamb shift occurs precisely in such a scenario and the Dirac equation fails to generate the shift in the fine structure."*
- pp. 72–73: *"the soliton is simply stretched out across the distance of 2a0 from end to end and interacts with the proton producing the Lamb shift"*; *"The orbits do not pass through the nucleus so do not experience a Lamb shift."*

**Why damaging [DERIVED/INFERENCE]:** Correct expansion of `(∂t − i g1φ/2)² Ψ e^{−iω0t}` gives `−(ω0 + g1φ/2)²`, not the printed minus sign. Using the printed sign yields `+ω0g1φΨ` in Eq. (150) and ultimately the standard `V=+qφ` sign; using the corrected sign alone gives `−ω0g1φΨ` and `V=−qφ`, opposite to Eq. (155). The printed derivation therefore reaches the standard final equation only through an internal sign/charge-convention inconsistency (audit 02 F-03). The final Eq. (155) is standard, but the claimed derivation is not valid as written.
Separately, the paper admits KG predicts the wrong fine structure—so KG cannot be the exact relativistic electron equation it claims to derive; switching to Schrödinger for hydrogen is a truncation, not a derivation of relativistic QM. The Lamb shift is predominantly a QED radiative effect (electron self-energy and vacuum polarization), not an effect caused by the electron "passing through the nucleus" or by a restorative force; finite nuclear size is a separate, much smaller contribution. Attributing the Lamb shift to the soliton stretching across the nucleus is a substantive physics error. The hydrogen Rydberg algebra (Eq. 198) is correct, but omits the reduced-mass factor (`m_p/(m_e+m_p)`, ~0.05%) and all spin/Dirac fine structure.

**What the author must prove:** Re-derive Eqs. (147)–(155) with consistent units/signs; acknowledge KG's empirical failure for fine structure; either derive Lamb shift quantitatively from the soliton or drop that claim; include reduced mass/precision comparison if hydrogen is used as evidence.

**Remediable within stated program?** Algebra/signs yes; Lamb-shift attribution and exact relativistic electron equation no, unless spin/Dirac and QED radiative effects are addressed.

---

### A-08 — [High] Mass, charge magnitude, spin, quantization, and `g≈2` are assumed; the paper's own §4 criteria are unmet

**Headline target:** Electron as "sole physically and logically permissible ontology"; process of elimination.

**Evidence [OBSERVED]:**
- p. 21: *"The origin of mass is therefore left out of the remit of this paper. The electron rest mass then follows from the relation m0 = E0/c² without further explanation."*
- Eq. (6), p. 20: `q = −|e|` assumed via a surface integral of a postulated Coulomb far field.
- §4, p. 15 lists as required of the electron soliton: *"Spin — the electron must generate the experimentally measured spin dynamics and match the observed gyromagnetic ratio"*; *"Creation-annihilation — a plausible mechanism must exist..."*; *"Gravity..."*.
- p. 4: *"spin lies outside the present scope."*
- p. 88: *"charge is quantized"* assumed as standard; p. 93 Appendix C lists explaining mass, `±` charge, and α as still required.
- p. 95–97: Appendix C's favored candidate is *"a standing wave that self-intersects as a Hopf fibration but here there is no charge and really no physics either."*
- Eq. (9), p. 21: `E = (√(mc))·(√(mc))` is dimensionally momentum (`mc`), not energy (`mc²`).

**Why damaging [INFERENCE]:** The electron's defining properties—mass, charge magnitude/sign, spin/statistics, magnetic moment `g≈2`—are inputs or left unresolved. The paper's §4 explicitly says a viable soliton electron *must* match spin and creation/annihilation and generate the Coulomb field; it then proves none of them. A "process of elimination" that eliminates other ontologies using criteria the winning candidate also fails is not a deduction. No topological winding number is mapped to electric charge `e`; no derivation of charge quantization; no mechanism for identical electrons; no `g≈2`. The dimensional slip in Eq. (9) is a symptom of the mass discussion being a placeholder.

**What the author must prove:** Derive `e`, `m_e`, spin 1/2, `g≈2`, and charge quantization from the soliton topology/energy functional, or explicitly list them as independent empirical inputs and drop the claim that the ontology explains the electron. Fix or remove Eq. (9).

**Remediable within stated program?** Not for spin/mass/charge quantization in the current paper; these are major unsolved parts of the stated program.

---

### A-09 — [High] Energetics and stability: no allowed pure-EM soliton window; "near Schwinger limit" is quantitatively unsupported

**Headline target:** Stable EM soliton near the Schwinger limit; electron mass/energy from the field.

**Evidence [OBSERVED]:**
- Abstract p. 1: *"near the theoretically suggested Schwinger limit."*
- §5.3 p. 18: Euler–Heisenberg Eq. (4) and `e·E_c·λ̄_c = m_e c²` Eq. (5); p. 16: *"convergent nonlinear description... unavailable."*
- p. 21: finite field energy; *"The magnetic field at rest of an electron is zero"* (see A-11).
- p. 9: dismisses the `10⁻²⁰ m` radius bound as *"the wrong question—it bounds rigid-body structure..."*
- Appendix C p. 94: `r_e = α λ̄_c` and classical self-energy doubling Eq. (242).

**Local quantitative check [DERIVED]:** Using the paper's own Eq. (5) and standard Coulomb field outside a core of radius `R`:
- At `r = λ̄_c = 386.2 fm`, `E_Coulomb = e/(4πε0 r²) = α E_c ≈ 9.66×10¹⁵ V/m`, only 0.73% of `E_c`. The field energy outside `λ̄_c` is `U_em = e²/(8πε0 λ̄_c) = ½ α m_e c² ≈ 1.86 keV` (0.365% of `m_e c²`). The weak-field Euler–Heisenberg expansion is valid here but cannot supply the rest energy.
- To reach `E = E_c` requires `r ≈ √α λ̄_c ≈ 33 fm`. The external field energy there is only `≈21.8 keV` (4.3% of `m_e c²`), and inside this radius the field exceeds `E_c`; a static classical soliton would sit in the pair-production/vacuum-breakdown regime, outside the validity of Eq. (4).
- At `r_e = α λ̄_c = 2.82 fm`, `E = E_c/α ≈ 1.81×10²⁰ V/m ≈ 137 E_c`; the Euler–Heisenberg expansion parameter `(E/E_c)²` is `~10⁴`, so Eq. (4) is invalid. The external field energy is `½ m_e c²`; with Poincaré-stress doubling one gets `m_e c²`, but the core is fm-scale.
- If the charge is confined to the paper's dismissed `10⁻²⁰ m` bound, the external Coulomb energy is `e²/(8πε0 R) ≈ 72 GeV ≈ 1.4×10⁵ m_e c²`—five orders of magnitude too large. Confining charge more tightly makes the classical EM self-energy worse; expanding the core to fm scale would produce a measurable form factor at `q ~ ħc/r_e ≈ 70 MeV`, far below the paper's own cited `10⁻²⁰ m` structure limit.

**Why damaging [INFERENCE]:** A pure electromagnetic soliton with rest energy 511 keV and charge `e` has no obvious allowed core size: too small and the EM self-energy vastly exceeds `m_e c²`; at the required `r_e` the field is 137× the Schwinger limit (invalid weak-field QED, pair production), and the structure is fm-scale, in tension with pointlike scattering bounds; at `λ̄_c` the EM field energy is negligible and the field is weak. The paper supplies neither a negative-stress/renormalization mechanism nor a nonlinear solution that resolves this. The assertion that nonlocality "bypasses" Derrick's theorem is unproven; positive-energy Euler–Heisenberg nonlinearity is not shown to bind. This is the most concrete quantitative obstacle to the soliton ontology.

**What the author must prove:** Solve the coupled nonlinear energy functional for a stable finite-energy configuration; show where the 511 keV comes from and how the core avoids both the self-energy and pair-production problems; verify compatibility with electron form-factor/scattering bounds. Alternatively, state explicitly that a Poincaré-like stress or non-EM negative energy is required and quantify it.

**Remediable within stated program?** Only by constructing the actual nonlinear model; the paper's own excluded stress/nonlocality means this is a core unresolved problem.

---

### A-10 — [High] Experimental sections are qualitative/kinematic; Compton `ω0` extraction is standard Compton frequency; Table 1 uncertainties understated

**Headline target:** Foundational experiments analyzed in the soliton framework; fresh treatment of Compton scattering; `ω0` measurable independently of `ℏ`.

**Evidence [OBSERVED]:**
- §11.1 pp. 58–60: history of Planck; *"Measuring the blackbody radiation yields the constant"*; no derivation of the spectrum from solitons.
- §11.5 pp. 76–77: photoelectric effect called *"a trivial extension"*; no rate or threshold calculation.
- §11.7 p. 78–85: Compton derivation uses only frequency/wavenumber matching and dispersion relations; *"In the derivation, only frequency and wavenumber were utilized"* (p. 84).
- p. 76: *"this is the only known formal derivation of Compton scattering from purely classical field-soliton interaction."*
- p. 85: *"Compton's experiment can determine ω0, which is independent of other measured constants as equation (232) deals purely with functions and overall phase differences."*
- Table 1 p. 85: `Cs-137 f=160.07 EHz, f'=69.28±0.5 EHz, θ=90±5°`; `f'=55.73±0.4, θ=120±5°`; `Tl-208 f=632.06, f'=55.13, θ=180°`; footnote 63: *"another choice of selections would be off by 5–10 EHz."*
- Table 2 p. 85: uses `ℏ` and `m_e` to compute `f0=123.559 EHz`.

**Local checks [DERIVED]:**
- The Table 1 arithmetic is correct: `f0 = (1−cosθ)/(1/f′−1/f)` gives `122.15`, `128.24`, `120.80 EHz`; mean `123.73`, sample SD `3.97 EHz` (reported `123.7±3.9`).
- But the angle errors dominate: propagating `θ=90±5°` gives `±10.7 EHz` for row 1; `θ=120±5°` gives `±6.5 EHz` (local derivative; ≈+6.6/−6.3 at endpoints) for row 2 (Table 1 lists only `f′` errors and no angle error on Tl-208 at 180°). The reported `±3.9` is the scatter of three selections, not a full uncertainty budget; the individual points are much less precise.
- The extracted `f0` is numerically the standard Compton frequency `m_e c²/h`; Table 2 computes that value using `ℏ` and `m_e`. The claim of "independence" is operational only: it measures the Compton frequency from a frequency shift, but it is not a parameter-free soliton prediction and does not test the soliton ontology. The cited source [71] is a student lab report; [72] is a textbook example; the "only known formal derivation" claim has no prior-art survey and is [UNVERIFIED].

**Why damaging [INFERENCE]:** The experimental sections are historical/qualitative narratives, not quantitative derivations of Planck's law, photoelectric rates, or Compton cross-sections. The Compton derivation assumes a mixing wavefunction `ψ = a1ψi + a2ψf`, sets `|a1|²=|a2|²=1/2` and `ρi≈ρf` at mid-scatter without dynamics, and derives only the frequency-shift algebra (equivalent to energy-momentum conservation in wave language); it explicitly omits the Klein–Nishina cross-section. Calling it a "fresh treatment" or "only known formal derivation" is unsupported. The `ω0` measurement is a standard Compton-frequency measurement with an overstated independence claim and underpropagated uncertainty; public "0.03%" claims are far outside the data precision.

**What the author must prove:** Derive at least one rate/cross-section/spectrum quantitatively from the soliton model and compare with data; provide an independent, parameter-free soliton prediction of `ω0`; propagate all angle/frequency uncertainties; complete a prior-art comparison supporting the novelty claim.

**Remediable within stated program?** The measurement presentation can be corrected; actual derivations of spectra/rates/cross-sections require the missing nonlinear dynamics.

---

### A-11 — [Medium–High] Hidden assumptions and internal contradictions: `B=0` at rest, acausality vs Lorentz invariance, AB/gauge, worldtube

**Headline target:** Lorentz invariance, ontic ontology, worldtube/nonlocality.

**Evidence [OBSERVED]:**
- p. 21: *"The magnetic field at rest of an electron is zero, hence the energy flow S should also go asymptotically to zero..."* Yet the electron has a measured magnetic moment (`g≈2`), and spin is acknowledged as essential (p. 4, §4).
- p. 29, n. 17: *"causality goes unpostulated"*; *"Lorentz invariance possesses zero temporal directional preference either."*
- pp. 28–29: the worldtube picture relies on *"the same nonlinear forces"* and *"a nonlocal nonlinear restoring force"*; no equation is given.
- §10.3.1 p. 45: *"One may cite the Aharonov–Bohm effect as a reason to depend on A, but that interpretation is mistaken—either the assumption is made that an arbitrary choice physicists make about the redundant term of A can affect a measurement, or ontological nonlocality is embraced."*
- p. 73: electron in hydrogen is *"stretched out across the distance of 2a0 from end to end"*; no electromagnetic/atomic calculation.

**Why damaging [INFERENCE]:** The spinless rest frame assumed `B=0` is not the physical electron's rest frame; an electron at rest has a magnetic dipole moment. One cannot dismiss spin as "out of scope" while using the spinless `B=0` field configuration to argue for stability and non-radiation. "Causality goes unpostulated" and "Lorentz invariance has zero temporal directional preference" effectively abandon the no-signaling/dynamical content of relativity; a Lorentz-invariant nonlocal force acting across a soliton's extended body in one frame is frame-dependent unless a preferred foliation or a specific Lorentz-invariant nonlocal kernel is supplied. The Aharonov–Bohm effect is a gauge-invariant holonomy (`∮A·dl`), not dependence on an arbitrary gauge choice; dismissing it is a mischaracterization. The stretched-electron picture is qualitative and would need to reproduce atomic charge distributions, self-energy, and Lamb shift quantitatively.

**What the author must prove:** Include spin/magnetic moment consistently (or explicitly restrict to a fictional spinless electron); specify a Lorentz-invariant nonlocal law and show no-signaling; treat AB correctly; quantify the stretched-soliton hydrogen picture.

**Remediable within stated program?** Spin/Dirac and nonlocal relativistic dynamics are major open problems; not within the current paper.

---

### A-12 — [Medium] "Process of elimination" is philosophical and incomplete; QFT/renormalization and competing ontologies dismissed

**Headline target:** "Sole physically and logically permissible ontology of particles."

**Evidence [OBSERVED]:**
- pp. 9–14: alternatives limited to point, rigid body, soliton; *"one hopes reality is real"* (p. 14); criteria include *"interpretation-free status"* (p. 13); string theory/LQG dismissed as under-specified; QED renormalization called *"illegitimate"* (p. 10).
- p. 9: `10⁻²⁰ m` bound dismissed as *"the wrong question."*
- p. 7: *"The derivation presented here is the first to avoid this circularity."*
- p. 76: *"the only known formal derivation of Compton scattering from purely classical field-soliton interaction."*

**Why damaging [INFERENCE]:** The "process of elimination" is not an empirical deduction: it assumes realism and interpretation-free criteria, considers only a small set of classical ontologies, and dismisses QFT/renormalization/effective field theory despite their quantitative success. A soliton is a *class* of models; showing point/rigid fail does not establish that "the" soliton is the unique ontology, especially when the soliton's own defining properties are unconstructed. The priority/novelty claims ("first," "only known") are not supported by a literature review in the paper and are [UNVERIFIED]. The paper's own later admissions (spin/gravity omitted; no subatomic predictions) further undercut "sole."

**What the author must prove:** Narrow the claim to "a motivated class of field ontologies"; compare with QFT/EFT and other candidate ontologies on empirical grounds; establish priority with a literature review or remove "first/only known."

**Remediable within stated program?** By reframing, yes; as a deduction of unique ontology, no.

---

### A-13 — [High] Public claim record contradicts the artifact; the live root rests on the branch Appendix C rejects

**Headline target:** Public announcement of solved fine-structure constant; "proven" derivation; paper launch.

**Evidence [OBSERVED]:**
- X root `2001336739877830780` (17 Dec 2025), still live with `UPDATE:` prefix, not a retraction: *"History is made: Fine structure mystery solved?"*; *"my model may have solved an outstanding question in physics: the origin of the fine structure constant"*; *"works even with some tuning within -3% to 7% over a massive range of non-linear fields"*; displays `1 = 8 * pi * alpha (Log_e(8/alpha) - alpha_core)` with `alpha_core = 1.615`; claims *"within 1.2% of the fine structure constant"*; *"This will be in chapter 11 of my paper. I've already sketched out the full derivation."* Also public C-04: LLM agreement treated as validation; C-06 later admits *"a free variable"* and *"a 2pi factor that is odd"*; C-07: *"two really stupid errors in this equation"*; C-08: *"I've introduced zero new physics"*; C-09: *"Accurate to 0.03%... I can't explain it... admit defeat"*; C-10: *"The 7? I have no idea. Maybe it's just a coincidence."*; C-19: *"deriving the Klein-Gordon/Dirac equation from an aether-like mesh model."*
- Paper Eq. (254), p. 96: `m_pred/m = 2π α γ²/β [ln(8/(κα)) − δ]`. With the paper's stated `β=1`, `κ=1`, `γ=2`, `δ=1.615`, this is exactly the public root's `1 = 8π α [ln(8/α) − 1.615]` at `m_pred/m=1`.
- Paper p. 97: *"A value of 2 would only make sense if the charge were half the radius of the Compton wavelength which cannot fit a toroidal geometry"*; *"The toy ring electron theory must be rejected as physically impossible on geometric grounds."*
- Paper p. 4 and p. 89 explicitly put spin/Dirac out of scope; no chapter 11 fine-structure derivation appears.
- [DERIVED] Solving the public root equation with `alpha_core=1.615` gives `α ≈ 0.0074104` (`1/134.95`), about `1.55%` above CODATA `α`; the paper instead reports `m_pred/m = 98.75%` for `γ=2` and then rejects that branch. `8/e^7 = 0.00729506`, the public "0.03%" item, is about `0.0315%` below `α` but appears nowhere in the paper; the integer 7 is admitted to be unconstrained.

**Why damaging [INFERENCE]:** The live public headline is based on precisely the `γ=2` choice the paper calls "physically impossible"; the public "chapter 11" and "Dirac derived" claims are absent or contradicted by the artifact; "zero new physics" contradicts the new nonlocal force/`χ`; LLM agreement is not independent validation. This is not a personal matter; it is a claim-integrity failure that changes how the artifact's headline should be weighted. No retraction/correction to the root was observed in the capture (access limited; [UNVERIFIED] whether a later X correction exists).

**What the author must correct:** Retract or supersede the root/post claims; publish an erratum mapping each public claim to the paper (or stating it is withdrawn); clearly separate the rejected ring toy from the paper's conclusions; stop presenting LLM agreement as validation.

**Remediable?** Yes by public correction/erratum; the scientific content remains subject to A-01–A-10.

---

### A-14 — [Medium] Appendix C ring "rejection" is parameter-dependent, not a theorem; `α` remains unexplained

**Headline target:** Appendix C's ring-vortex toy and "restriction" on models; public fine-structure claims.

**Evidence [OBSERVED]:**
- Eq. (254), p. 96: `m_pred/m = (2π α γ²/β)[ln(8/(κα)) − δ]` with free `β, γ, κ, δ`.
- p. 96: *"A popular choice is β = 1, κ = 1... An almost perfect fit is simply 2... 98.75%... until realizing that the γ factor is impossible—a ring electron should have a γ equal to 1/(2π)..."*
- p. 97: *"The restriction has killed off most naive toroidal 'charge lines moving at speed of light c' geometries..."*; *"The toy ring electron theory must be rejected as physically impossible on geometric grounds."*
- Public C-03: robustness *"only changed between -3% to +7%"* when `alpha_core` varied `1.5–2`.

**Why damaging [DERIVED/INFERENCE]:** The fit sets `γ=2` post hoc to reach 98.75%, then rejects the model because an asserted geometric argument says `γ=1/(2π)` (which would give `~0.625%` instead of 98.75% in Eq. 254). But `γ` is defined by how charge is distributed/smeared; the paper does not derive `γ=1/(2π)` from a specified current distribution or prove no physical toroidal distribution can yield a different effective `γ`. With four free parameters (`β,γ,κ,δ`), Eq. (254)/(256) can accommodate many values; solving for `α` is an inverse fit, not a prediction. The "restriction" is therefore a parameter-choice observation, not a no-go theorem. Conversely, the public "robust `-3% to +7%`" claim is a sensitivity statement over an assumed core range, not a derivation; the root equation's actual root is `~1.55%` above `α`, and the paper's only reported figure is a rejected `γ=2` mass ratio. The origin of `α` remains unresolved by the paper's own conclusion.

**What the author must prove:** Derive the effective `γ` from a concrete charge/current distribution and topological model; map the full allowed parameter space and show no physically consistent combination fits both `m_e` and `α`; or present the ring exercise as a toy exploration, not a rejection theorem. Remove public claims of robustness/solution.

**Remediable within stated program?** By a full parameter-space/topological analysis, possibly; not done in this paper.

---

## 3. Strongest coherent adversary narrative (≈690 words)

The paper claims to derive the Schrödinger equation, the Planck and de Broglie relations, the Klein–Gordon equation, and the London equation from classical nonlinear electromagnetism under Lorentz invariance, without quantum postulates, and to establish the electron as a stable electromagnetic soliton. The first load-bearing object—the soliton—is never constructed. No nonlinear Lagrangian for the unified field is specified, no static finite-energy solution is exhibited, and the equations actually derived are free linear wave equations that admit no stable localized soliton. The "process of elimination" assumes its conclusion by selecting solitons through philosophical criteria, then assumes a fundamental single-frequency soliton with rest energy `mc²` and charge `e`. Mass is explicitly left out of the remit; charge is inserted by hand; spin, statistics, and `g≈2` are excluded yet listed as requirements in the paper's own §4; the nonlocal nonlinear restoring force that is supposed to stabilize everything never appears in any equation. The comparison to Newton's `F=ma` is inapt: Newton supplied a closed law with predictions, whereas here the dynamical law is the missing piece.

Second, the derivation of the Planck and de Broglie relations is a kinematic tautology. `χ` is defined as `E0/ω0`; a Lorentz boost gives `E=γE0` and, for an assumed scalar rest-frame phase, `ω=γω0`; dividing yields `E=χω` for one object. No quantization is derived. `χ` is then fitted to `ℏ` from Compton data, and the paper explicitly limits the result to one soliton species, even speculating that `ℏ` might vary for other species. The "unique Lagrangian" proof is admitted to be heuristic: the dimensional cutoff is arbitrary, the true ontic Lagrangian is said to be nonlocal and nonlinear (outside the proof), and dimension-six terms with three new parameters are dropped by assertion. The nonrelativistic algebra contains a sign error in Eq. (147) and inconsistent factors of `c` in Eqs. (148)–(151); the final standard equation is reached with a compensating error.

Third, "quantum mechanics emerges" is not supported by the paper's own scope. There is no Born-rule derivation for measurement outcomes, no measurement dynamics, no spin/Dirac/statistics, no multiparticle entanglement, and no quantization of the electromagnetic field. The derived Lagrangian is local; Bell's theorem is dismissed by declaring the theory nonlocal, yet no nonlocal dynamics is supplied. The experimental sections are historical narratives, not derivations: the blackbody and photoelectric sections do not calculate spectra or rates; the Compton section derives only the kinematic frequency shift—standard energy-momentum conservation in wave language—and explicitly omits the cross-section. The claimed "independent" `ω0` is the ordinary Compton frequency, and Table 2 computes it using `ℏ` and `m_e`. The room-temperature derivation drops the positive `A_ν|ψ|²` density term with a phase-randomness argument that cannot cancel diagonal `|ψ|²`; the same term is then used to obtain the London equation in a superconductor. The Cooper-pair normalization is ambiguous, the London coefficient is fitted to measured `λ_L` and `n_s`, flux quantization is left blank, and the Lamb shift is misattributed to the electron passing through the nucleus rather than to QED radiative corrections.

Quantitatively, a pure electromagnetic soliton of rest energy 511 keV has no allowed core size. At the Compton radius the Coulomb field is only `αE_c` and the external field energy is about 1.9 keV; at the classical radius `r_e=2.82 fm` the field is `137 E_c`—far outside the Euler–Heisenberg weak-field regime—and the core is fm-scale, in tension with pointlike scattering bounds. If charge is confined to the paper's own cited `10⁻²⁰ m` limit, the Coulomb self-energy is about 72 GeV, roughly `10⁵` times the electron rest energy. The paper supplies neither a nonlinear solution nor a stress/renormalization mechanism to resolve this.

Finally, the paper concedes that it derives no new result and rejects its only novel fine-structure toy. Meanwhile the live X root claims "Fine structure mystery solved?" using `1=8πα[ln(8/α)−1.615]`, which is exactly the `γ=2` branch Appendix C calls physically impossible; public posts also claim a chapter-11 derivation absent from the paper and a Dirac derivation explicitly out of scope. A hostile referee would conclude that this is an interpretive reparameterization of standard relativistic wave mechanics, not a derivation of quantum mechanics from classical nonlinear electromagnetism; its central object is unconstructed and unfalsifiable, and its public headline is contradicted by its own appendix.

---

## 4. Author's best possible rebuttal — and whether it survives

**Steelman [INFERENCE]:**

> "The paper is not claiming a UV-complete model or a new prediction; it is a foundational reconstruction. The process of elimination is a philosophical argument for realism and against point/rigid ontologies, not a substitute for model-building. Given the empirically established electron mass, charge, and the existence of a localized field excitation, the low-energy dynamics of a coarse-grained single-frequency soliton are Lorentz-covariant and reduce to the standard KG/Schrödinger equations; `χ` is an operational constant measured from Compton scattering, not a smuggled quantum postulate. Uniqueness is claimed only within a low-energy EFT up to dimension four; higher-dimension terms are suppressed by the electron scale, and the true nonlocal UV completion is a separate research program. Spin and gravity are explicitly out of scope to keep the paper tractable; Bell nonlocality is necessary and is acknowledged. The toy ring appendix is explicitly exploratory and rejected; the social posts were preliminary updates, and the root already carries an `UPDATE:` label. The work's value is pedagogical/interpretive: it shows how much of 1927 quantum mechanics can be reorganized without Hilbert-space postulates."

**Why it does not survive the headline [INFERENCE]:**
- Even a conditional reconstruction requires its premise to be consistent. The soliton's existence/stability is not merely unproven; A-09 shows a quantitative tension with the electron's pointlike/energetics constraints, and the unknown nonlocal/Poincaré stress that could resolve it is precisely the "ad hoc" mechanism the paper rejects. A conditional derivation from an inconsistent premise proves little.
- "Low-energy EFT" cannot justify the abstract's "most general/unique" claim: the paper itself says the true Lagrangian is nonlocal/nonlinear and that uniqueness would require continuing to dimension ∞; three new dimension-six parameters are dropped by assertion.
- Measurement probabilities, spin/statistics, and multiparticle entanglement are not optional for "quantum mechanics"; the paper explicitly leaves them out and its derived local Lagrangian cannot reproduce Bell correlations. "Spin outside scope" is acceptable only if the title/abstract claims are narrowed to a spinless nonrelativistic wave equation.
- "Operational `χ` measured from Compton scattering" is true but empty: it measures the ordinary Compton frequency; Table 2 uses `ℏ`; it provides no test of the soliton and no universal `χ`.
- The public record is not merely preliminary: the root remains live, repeats "fine structure mystery solved," and uses the exact rejected `γ=2` branch; the claims about chapter 11/Dirac are not corrected. An `UPDATE:` prefix is not a retraction.

**What survives the rebuttal:** The paper can be salvaged as a conditional/pedagogical reconstruction of standard spinless relativistic wave mechanics with a soliton-inspired interpretation, provided the overclaims are removed, the algebra and pair conventions are fixed, and the public claims are corrected. The core headline claims—derivation of QM without postulates, unique Lagrangian, sole electron ontology, solved fine structure—do not survive.

---

## 5. Sound-claim guardrails: claims that appear sound or standard and should NOT be attacked

These are points where a hostile critic should avoid weak or wrong objections; attack the load-bearing assumptions instead.

1. **Relativistic stress-tensor kinematics (Eqs. 15–22) is standard.** Given a localized conserved stress-energy tensor and a coherent rest frame, `P^μ` boosts as `(γE0/c, γE0v/c²)`; `E=γE0`, `p=γE0v/c²` are correct. The problem begins with identifying a scalar phase frequency `ω0` and defining `χ=E0/ω0`.
2. **`χ ≡ E0/ω0` is a legitimate definition for one species; the kinematic identity `E=χω`, `p=χk` is algebraically correct** under the assumed phase transformation and zero average spatial gradient. Do not call it mathematically wrong; call it definitional/non-predictive and non-universal.
3. **The free Klein–Gordon equation and its Fourier derivation (Eqs. 51–67) are standard.** The KG Lagrangian Eq. (88) and the scalar-QED minimal-coupling algebra through Eq. (134) are essentially correct given the sign/charge conventions. Do not attack the entire KG derivation as algebraically wrong; the specific error is in the nonrelativistic expansion (Eqs. 147–151).
4. **The compatibility result `g2 = g1²/4` (Eqs. 115–121) is standard scalar-QED structure.** The algebra is internally consistent; it is not a new derivation. Attack the claimed uniqueness/symmetry assumptions, not the coefficient.
5. **The London screening algebra (Eqs. 183–184) and `λ_L²=m/(μ0 n_s q²)` are standard.** The problem is the room-temperature cancellation argument, the pair normalization, and fitting `λ_L`; not the differential equation for `B`.
6. **The Rydberg formula algebra Eq. (198) reproduces `R∞` correctly** when `g1=2e/χ` and `χ=ℏ` (ignoring reduced mass/spin). Do not allege a factor-of-2/π error there.
7. **Table 1 arithmetic and the 98.75% ring ratio are numerically correct** for the stated inputs (`β=κ=1`, `γ=2`, `δ=1.615`); `f0` values 122.1, 128.2, 120.8 EHz and sample SD ~3.97 are right. Attack the uncertainty propagation and interpretation, not the arithmetic.
8. **Standard constants are correct:** `f0=m_e c²/h≈123.559 EHz`, CODATA `α=0.0072973525643`, `r_e=αλ̄_c≈2.818 fm`, `λ̄_c≈386.2 fm`, `E_c≈1.323×10¹⁸ V/m`, and `eE_cλ̄_c=m_e c²`. Do not dispute these.
9. **The Compton frequency-shift algebra in Eqs. (230)–(233) and (235)–(238) is correct given its assumptions; Eq. (234) drops a factor of 2π.** It should read `λ′γ − λγ = 2πχ/(mc)(1−cosθ) = h/(mc)(1−cosθ)`. Attack the assumption that this constitutes a derivation of Compton scattering, the missing cross-section/dynamics, and the claim of independence/novelty—not the rest of the algebra.
10. **Semiclassical/anti-photon positions (Lamb–Scully, Jaynes, PCSFT) are legitimate research topics.** Do not say "photons obviously exist so the paper is wrong by definition"; the problem is that Appendix A does not engage quantitatively with the full quantum-optics/Bell evidence and offers no derivation of the phenomena it claims to explain.
11. **Soliton models (Skyrme, Hopfions, vortices, Q-balls) are legitimate.** Do not attack the general possibility of soliton matter; attack the absence of a specified model/solution, the Derrick/nonlocality handwave, and the energetics.
12. **The statement that KG predicts the wrong fine structure relative to Dirac is correct.** Do not call that statement an error; the error is claiming KG as the exact relativistic electron equation while admitting it fails fine structure.
13. **The paper explicitly excludes spin, gravity, and post-1928 particle physics.** Do not fault it merely for not deriving those; fault the inconsistency between that scope and the abstract/public claims of "quantum mechanics," "sole ontology," and "proven."
14. **Historical claims about Poincaré, Kelvin, Compton, Schrödinger, and the 1927 Solvay context are broadly standard.** Do not nitpick historical color; focus on load-bearing physics and claim integrity.

---

## 6. Single most discriminating calculation/experiment

**Most discriminating calculation [DERIVED / recommendation]:** Specify a concrete Lorentz-invariant nonlinear field action (including whatever nonlocal term is claimed to evade Derrick) and solve for a static finite-energy charged soliton with the electron's quantum numbers—charge `e`, spin 1/2, magnetic moment `g≈2`, and rest energy `m_e c²`—**without** introducing a free Poincaré stress or free core radius. Compute its energy functional and its first parameter-free observable (e.g., the leading non-QED correction to `g-2` or to electron-electron scattering). The decisive check is whether a stable solution exists at a core radius compatible with both `m_e c²` and the electron's pointlike form-factor/contact bounds. The paper's own numbers already show the trap: at `λ̄_c` the external Coulomb energy is only `~1.9 keV`; at `r_e=2.82 fm` the field is `~137 E_c` and the core is fm-scale; at `10⁻²⁰ m` the Coulomb energy is `~72 GeV`. Only a genuine nonlinear solution resolving this window (or an explicit stress/negative-energy mechanism) can settle the core claim.

**Experimental counterpart:** A precision measurement of the electron electromagnetic form factor/contact interactions at `q ~ ħc/r_e ≈ 70 MeV` (and higher) would directly test a fm-scale soliton core; existing QED/scattering consistency at far higher `q` already constrains such structure. A species-universality test of `χ` (e.g., muonic vs electronic atomic frequencies, or direct muon Compton/frequency measurements) would test the paper's electron-specific `ℏ` speculation. But the calculation above is the gating one: without a specified nonlinear solution, there is no model to test.

---

## 7. Coverage gaps and confidence

**Coverage:**
- Read all 104 pages via the layout extraction and checked key PDF pages (pp. 20–25, 33–35, 53–56, 64–66, 84–85, 94–97) directly for exact equations/quotes.
- Read `cirnosad-claims.md` and the full X root `x-2001336739877830780-fxtwitter.json`; used the mirror claim register rather than reading all 4,199 Bluesky posts.
- Did not read other audit outputs; did not run any repo checks/tests/git commands.
- Did not independently web-verify CODATA/PDG bounds, current electron-radius/contact limits, prior-art claims, or the full X timeline (login-walled; capture limits stated in the register). Marked external/priority items [INFERENCE]/[UNVERIFIED] where appropriate.
- Numerical checks performed locally: Compton frequency, `r_e`, `λ̄_c`, `E_c`, Coulomb field energies, Table 1 values/uncertainties, public root check, `8/e^7`, 98.75% ring ratio.

**Confidence:**
- **High** on the internal textual contradictions, equation sign/convention errors, missing soliton construction, definitional nature of `χ`, incomplete uniqueness proof, and public/artifact mismatch—these are directly evidenced in the supplied artifact/captures and local arithmetic.
- **Medium–High** on the energetics objection (A-09) and the Lamb-shift/Cooper-pair/London critiques: they depend on standard physics facts and geometric assumptions (spherical Coulomb outside the core, pair conventions) not independently re-derived from a specified soliton model. The order-of-magnitude conclusion (no comfortable pure-EM window; `r_e` field ≫ `E_c`; `10⁻²⁰ m` self-energy enormous) is robust, but the exact geometry-dependent factors could be debated.
- **Medium** on the "only known derivation"/priority claims and any claim about the author's unpublished work: [UNVERIFIED] due to absence of full literature search and access to unpublished notes.
- **Low** for any intent/identity judgment; none is made. The report is artifact- and claim-level.

**What would change the assessment:**
- If the author supplies a concrete nonlinear/nonlocal Lagrangian and a stable numerical/analytic soliton with mass, spin, charge, `g≈2`, and compatibility with scattering bounds, A-01/A-09/A-03 would substantially soften.
- If the public root is properly retracted/corrected and the "solved fine structure"/"Dirac"/"chapter 11" claims are withdrawn, A-13 reduces to a historical note.
- If Eq. (147)–(151) and the Cooper-pair convention are corrected, A-06/A-07 reduce from mathematical errors to scope limitations.
- Without these, the headline verdict remains **NO-GO**; the paper is best treated as an interpretive/pedagogical essay with an unconstructed ontology, not a derivation of quantum mechanics from classical nonlinear electromagnetism.
