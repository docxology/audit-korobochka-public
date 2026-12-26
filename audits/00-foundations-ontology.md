# 00 — Foundations and Ontology Audit

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo record 18109461; DOI `10.5281/zenodo.18109461`; 104 pp.)
**Scope:** Sections 1–5, 12, and Appendices A–C, with cross-checks into §§7–11 where the conclusion depends on them.
**Assigned output:** this file only.
**Evidence labels used:** `[OBSERVED]` direct quote/result seen in the paper, supplied claim register, or verified external record; `[DERIVED]` calculation/logical consequence; `[INFERENCE]` analytical or historical judgment; `[UNVERIFIED]` could not verify.
**Companion claim register:** `sources/cirnosad-claims.md`, IDs C-01–C-22. The Bluesky feed is a third-party mirror; X coverage is partial, as recorded there.

**Third-wave validation note (`audits/26-redteam-foundations-validation.md`):** all required-tier findings were rechecked; no central Critical finding collapsed. Corrections: **F-06**’s `g=1` criticism is partly a false positive because the paper qualifies “assuming identical charge and mass distributions” (p. 10); the rest of B-05 stands. **F-07**’s “no more matter” sentence is from Poincaré’s 1908 *Science and Method* chapter (ref. [10]), not the 1906 *La fin de la matière* essay; both are tentative. **F-19**: “circular geometry” overstates—`a=καR` is a self-consistent/tuned ansatz that imports `r_e`; the numerical/“minute” sensitivity and overbroad model rejection stand. **F-03**: not every assumption is “hidden”; the count is illustrative. **F-20**: the proton-radius puzzle is largely resolved; muonic hydrogen tests universal constants. The central verdict stands. Audit 26 adds `W3-FND-01`–`05` (1 Major, 4 Medium).

---

## 1. Bottom-line verdict

**Verdict: the paper does not establish its central claim — neither that the electron is the "sole physically and logically permissible ontology" nor that quantum mechanics follows "without the introduction of quantum postulates."** The artifact is a speculative classical-soliton programme with an interesting conditional kinematic identity, but its foundational argument is not a valid proof. The main failures are independent of one another and each is sufficient to block the advertised conclusion:

1. **The process of elimination is not exhaustive and is contradicted by the paper itself.** It depends on an unargued "interpretation-free" criterion, on treating QFT/LQG/string theory as eliminated when they are ignored or dismissed by definition, and on a false dichotomy between classical point/rigid bodies and solitons. The paper elsewhere admits that "elimination of all candidates with certainty proves impossible" (§5, p. 16) and that "other suitable topologies may exist yet remain unidentified" (§5.1, p. 17).
2. **The model is required to reproduce spin, gravity and pair creation, but spin and gravity are explicitly abandoned.** Spin is used in §§3.1–3.3 to eliminate point and rigid alternatives, then §12 states "Spin has not been accounted for at all" (p. 89). The winning ontology therefore fails the paper's own §4 necessary condition.
3. **"No postulates / no new physics" is false as stated.** At least fifteen assumptions or fitted parameters are introduced or used, including an unspecified nonlocal nonlinear restoring force, a soliton solution that is never constructed, a single-phase-frequency premise, a complex wavefunction built by representation choice, a dimension-4 Lagrangian cutoff admitted to be "mainly heuristic," and `χ = ℏ` / `g₁ = 2q/χ` calibrated "experimentally." The "single postulate" claim (p. 87) is a re-description, not a reduction.
4. **Appendix B does not answer Bell's theorem; it evades it.** A continuous classical field is itself a hidden-variable/beable ontology, so Bell's theorem is relevant unless explicit nonlocal dynamics are supplied. The paper asserts nonlocality at several points but elsewhere says it "do[es] not participate directly in the calculations" and leaves "causality unpostulated"; no nonlocal kernel, Lorentz-invariant/no-signaling dynamics, or entangled multi-particle state is constructed.
5. **Appendix A contains a mathematical error and a strawman.** For a classical stationary nonnegative intensity `I(t)`, `g⁽²⁾(0) = ⟨I²⟩/⟨I⟩² = 1 + Var(I)/⟨I⟩² ≥ 1`; wave interference cannot by itself produce `g⁽²⁾(0) < 1`. The claim that classical amplitude/intensity superposition violates the Cauchy–Schwarz bound is wrong. The "photon postulate" attacked in the appendix is not the QFT photon concept, and the appendix's own citation (PCSFT) is admitted to be an incomplete framework, not evidence for sufficiency.
6. **Appendix C's ring-model rejection is circular and overgeneralized, and its sensitivity statement is numerically false.** Eq. (253) with `β = κ = 1` sets the core size to `a = αλ̄_C = r_e`, i.e. it inserts the fine-structure constant into the geometry before solving for `α`. With `γ = 2`, the implicit equation gives `1/α ≈ 134.95`, not 137.036; varying `δ` from 1.5 to 2.0 moves the root from `1/α ≈ 138.49` to `122.92`, so sensitivity is not "minute." With the physical ring value `γ = 1/(2π)`, the Lambert-W argument is about `−3.95`, outside the stated domain `[−1/e, 0)`, so there is no real solution in that model family at all.

**Rankable summary:** 4 Critical, 17 High, 1 Medium, 1 Low findings (`F-01`–`F-23`). The critical findings are `F-01` (invalid elimination), `F-02` (fails its own spin/gravity/pair-creation conditions), `F-03` (hidden premises / "no postulates" false), and `F-04` (Bell/nonlocality evasion).

### 1.1 Central claims, verdict, and principal findings

| Advertised claim (page) | Verdict | Principal findings |
|---|---|---|
| "sole physically and logically permissible ontology" (p. 1) | Not established; contradicted by the paper's own admissions | F-01, F-02, F-11 |
| electron = stable localized electromagnetic soliton near the Schwinger limit (pp. 1, 15–19) | No solution constructed; no Lagrangian/kernel specified; stability asserted through an unknown nonlocal force | F-03, F-13, F-17, F-19 |
| QM follows "without the introduction of quantum postulates" (pp. 1, 4, 88–90) | False as stated: many premises and calibrated parameters; Born rule and measurement not derived | F-03, F-16 |
| spin/gravity/pair-creation requirements (p. 15) | Model fails its own list; spin and gravity explicitly scoped out | F-02 |
| electrons are not ontic photons; antibunching is classical (App. A, p. 91) | Not established; mathematical error; misidentifies the QFT photon; evidence record ignored | F-18 |
| Bell's theorem is "not relevant" (App. B, p. 92) | Wrong/unsupported: classical field is a beable; nonlocality unformalized | F-04 |
| origin of χ/α investigated; ring model rejected (App. C, pp. 93–98) | α origin not solved; rejection is circular and overgeneralized; sensitivity claim wrong | F-19, F-20, F-21 |
| ω₀ measured independently of ℏ (pp. 19, 84–87, 89) | Operational consistency check with ~3.2% scatter, not a soliton-specific test or "definitive" measurement | F-15 |

**What survives the audit (conditional, not a proof):** if one *assumes* a single-frequency localized field with a conserved rest-frame frequency, and *defines* `χ ≡ E₀/ω₀`, then the boost of a coherent phase yields the kinematic identity `E = χω`; this is a wave-kinematics consistency statement, not a derivation of Planck's constant or of quantum postulates. The self-energy algebra of Appendix C Eqs. (239)–(245) and the numerical values in Tables 1–2 are mostly reproducible; the defects are the inferential leaps built on them. A viable nonlocal soliton model has not been shown to be impossible; it has not been constructed or proved stable either.

---

## 2. Method, scope, and evidentiary limits

- Read the full text of §§1–5 (pp. 4–19), §12 (pp. 88–90), and Appendices A–C (pp. 91–99); read the relevant cross-check sections: §7 (pp. 23–26), §8 (pp. 27–32), §9 (pp. 33–36), §10 (pp. 37–57), selected §§11.1, 11.4, 11.7 (pp. 58–87), and reference list (pp. 100–104).
- Used the supplied claim register C-01–C-22 as the public-claim record; did not treat the mirror as independent.
- Ran small standalone numerical checks (no repository files changed): Eq. (241), Eq. (245), Eq. (254)–(256), Table 1 mean/scatter, Table 2 `f₀`, and the public `8/e⁷` coincidence. Results are in §5.
- External spot-checks: Poincaré's *The End of Matter* translation (Wikisource); Schrödinger, "Über den Comptoneffekt," *Ann. Phys.* 387(2):257–264 (1927), DOI `10.1002/andp.19273870210` (bibliographic record); Borexino arXiv:1509.01223 and Huntemann et al. arXiv:1407.4408 abstracts; reviewed literature on gauged Q-balls, Hopfion/Skyrme stability, and electromagnetic knots.
- **Coverage gaps:** no full independent re-derivation of every equation in §§10–11 was attempted; some cited references were not obtained in full (e.g., [16] Skyrme, [17] Ranada–Trueba review, [28, 29] Consa, [76]–[78] stochastic-optics/PCSFT works, [82] Roberts–Grant); the full X timeline is login-walled and only the supplied partial capture/mirror was available; no peer review, replication, or independent expert evaluation was found; claims about experimentally untested Schwinger-scale dynamics cannot be resolved empirically. Some historical judgments are marked `[INFERENCE]` because primary sources were not all inspected.

---

## 3. Itemized findings (ranked)

### 3.1 Critical findings

#### F-01 [Critical] The "process of elimination" is non-exhaustive, question-begging, and contradicts the paper's own admissions

**Location:** Abstract p. 1; §1 p. 4; §3.6 pp. 13–14; §5 p. 16; §5.1 p. 17; §12 p. 88.

**Evidence (minimum quotes):**
- `[OBSERVED]` Abstract p. 1: "Through a process of elimination, the sole physically and logically permissible ontology of particles emerges: vortex-type solitons..."
- `[OBSERVED]` §3.6 p. 13: "Any ontological theory of physics passes three necessary conditions: 1. logical and thus mathematical consistency; 2. correspondence between predicted observations and experimental outcomes; 3. interpretation-free status."
- `[OBSERVED]` §3.6 p. 13: "Consider a theory with two equally valid interpretations. Only one reality can exist, indicating the theory to be incomplete since the theory fails to distinguish between the possibilities it admits."
- `[OBSERVED]` §3.6 p. 14: strings have "an overabundance (10⁵⁰⁰ in string theory) of possible theories... Such under-specification fails to be ontic by definition"; "Loop quantum gravity... also gets ignored"; "Approaches where spacetime itself proves emergent are likewise set aside, as these demand resolving earlier questions about the substrate."
- `[OBSERVED]` §3.6 p. 14: "What remains: two categories—stable field disturbances (solitons) or higher dimensional disturbances yet to be discovered. Any other option inevitably collapses into a theory disembodied from reality and a point-like form, or a theory requiring interpretation (quantum mechanics)." "Other viable candidates have been eliminated through deduction and imposition of ontological understanding."
- `[OBSERVED]` §5 p. 16: "Since a convergent nonlinear description of electrodynamics remains unavailable, elimination of all candidates with certainty proves impossible."
- `[OBSERVED]` §5.1 p. 17: "Other suitable topologies may exist yet remain unidentified—the Hopfion class remains the sole realistic choice..."
- `[OBSERVED]` §12 p. 88: "the core assumption of the paper is that reality is real and so requires an ontological picture—the so-called realist position. This is not taken as a postulate, though understandably some may do so."

**Analysis:**
1. **The third "necessary condition" is not a necessary condition of a physical theory.** "Interpretation-free status" is undefined and impossible to verify. Multiple interpretations of one formalism do not show the formalism is incomplete; they may be empirically equivalent descriptions (Schrödinger/Heisenberg pictures, coordinate choices, real density-phase vs complex representations). The paper itself says "Other representations may be chosen and the resultant relations remain identical" (§8.2, p. 30 n. 20) and "Any other representation still generates equivalent results" (§12, p. 89). By its own criterion, its representation would be "incomplete." The "two interpretations -> one reality -> incomplete" inference is a non sequitur.
2. **False dichotomy.** The classical alternatives considered are "point-like particle" and "rigid extended body"; QFT's electron is neither—it is a pointlike coupling of a quantum field, an excitation of an operator-valued field. That ontology is dismissed by association ("field quantization") rather than tested against the three criteria. QED/Standard Model predictions pass the empirical criterion to extraordinary precision; the "infinite self-energy" is a classical/renormalization artifact, not an observed prediction. Treating it as an empirical failure is a category error.
3. **Excluded alternatives are ignored, not eliminated.** LQG's discrete spin-network ontology, string/brane ontologies, causal sets, emergent-spacetime programmes, and nonlocal realistic theories (Bohmian mechanics is explicitly acknowledged in §1 and §2) are not shown to fail the criteria; they are "ignored," "set aside," or declared "not ontic by definition." "10⁵⁰⁰ vacua" is a statement about a landscape, not a proof that the theory lacks an ontology; the phrase "fails to be ontic by definition" is circular. "Emergent spacetime demands a substrate" applies equally to the paper's own medium/field substrate, so it is special pleading.
4. **"Higher-dimensional disturbances yet to be discovered" are left in the "what remains" set and then never considered.** This directly contradicts "sole" and "two categories"; the paper does not eliminate them.
5. **The paper's own admissions are dispositive.** §5 p. 16 says elimination "with certainty proves impossible"; §5.1 p. 17 says other topologies "remain unidentified." A conclusion of "sole physically and logically permissible ontology" cannot coexist with these statements.
6. **"Imposition of ontological understanding" is not deduction.** Realism ("reality is real") is a philosophical premise; it does not entail a unique ontology, nor does it entail that infinite self-fields/rigid bodies are impossible in reality (they may be impossible as classical models while reality is described by a quantum field). Calling the premise "not a postulate" is semantic; it functions as an axiom throughout.

**Correction / next check:** Reframe the claim conditionally: "within the class of classical, localized, single-frequency, non-dissipative field configurations satisfying X, Y, Z..." State realism and the interpretation criterion as explicit assumptions. Compare QFT fields/quanta, LQG, string/brane and nonlocal hidden-variable ontologies on the same defined criteria. Remove the "10⁵⁰⁰ -> not ontic" inference and the "ignored"/"set aside" eliminations. If uniqueness is retained, supply a classification theorem for the allowed nonlinear field configurations—none is given. Delete "sole" from the abstract until then.

---

#### F-02 [Critical] The spinless soliton fails the paper's own §4 conditions; spin is used to eliminate rivals and then abandoned

**Location:** §3.1–3.3 pp. 9–11; §4 p. 15; §5 pp. 15–16; §10.5 p. 57 n. 40; §11.7.8 p. 86; §12 p. 89.

**Evidence:**
- `[OBSERVED]` §4 p. 15: "Spin: The electron must generate the experimentally measured spin dynamics and match the observed gyromagnetic ratio of the electron." "Creation-annihilation: A plausible mechanism must exist for pair-production and annihilation..." "Gravity: A model of solitons must eventually tackle gravity..."
- `[OBSERVED]` §5 pp. 15–16: "The list specifies the program, though treatment of all such problems falls outside the paper's remit—certainly gravity and spin..." "Enough dynamics exist to cover the last two conditions."
- `[OBSERVED]` §12 p. 89: "Spin has not been accounted for at all, as a way to control scope."
- `[OBSERVED]` §10.5 p. 57 n. 40: "The Pauli equation would of course cover spin." §11.7.8 p. 86: "electrons have not received a proper spin treatment and so the Dirac equation could not have been derived."
- `[OBSERVED]` §3.1 p. 9: spin's anomalous moment is said to indicate "a spatially distributed charge structure incompatible with any rigid mass structure"; §3.2 p. 10: "Within the framework of point particles, absolutely zero physical mechanism for spin exists"; §3.3 p. 10: rigid bodies "fail to exhibit the SU(2) spin group action."
- `[OBSERVED]` §1 p. 5: "Finkelstein–Rubinstein derived spin statistics for soliton-like solutions... the essential ingredient already exist. Solitons pass through each other unchanged, gaining only a phase shift; from this property, an open path toward Fermi–Dirac statistics..."

**Analysis:**
The paper uses spin (Stern–Gerlach, `gₑ − 2`, SU(2)) as a primary reason to eliminate both point and rigid-body ontologies, then builds a spinless Klein–Gordon/Schrödinger model and says spin is outside scope. That is not a minor scope choice: spin-1/2, the gyromagnetic ratio and Fermi–Dirac statistics are defining properties of the electron. If §4's spin condition is necessary, the soliton has not met it; if it is not necessary, the elimination of point/rigid bodies on spin grounds collapses. The water-wave/hurricane analogy does not supply a pair-creation cross-section, threshold, or `γγ → e⁺e⁻` mechanism; the "enough dynamics" sentence is not a mechanism. Gravity is not treated at all. "Solitons pass through each other unchanged" is not a derivation of exchange statistics; Finkelstein–Rubinstein (not cited in the reference list) applies to particular topological soliton sectors, and the paper never constructs the relevant topology or exchange phase. The later claim of a path to Fermi–Dirac statistics is therefore unsupported, and the "sole permissible ontology of the electron" is contradicted by its own omission of spin.

**Correction / next check:** Demote the abstract/conclusion to a **spinless relativistic sector** and state that explicitly. Do not use spin arguments to eliminate competitors while omitting spin from the winner. Either derive `g ≈ 2`, spin-1/2, Fermi–Dirac exchange and pair production quantitatively, or list them as open and remove "sole." Add citations for Finkelstein–Rubinstein and show how their theorem applies to the proposed configuration; stop claiming gravity is "covered" by vortex analogies.

---

#### F-03 [Critical] "No postulates / no new physics" is false as stated; at least fifteen premises or calibrated parameters are hidden

**Location:** Abstract p. 1; §1 p. 4; §§5, 7, 8, 9, 10, 11, 12 (with cross-refs); p. 87; p. 89.

**Evidence — the paper's claim:**
- `[OBSERVED]` Abstract p. 1: "without the introduction of quantum postulates"; "χ ... becomes a constant ratio via Lorentz invariance alone."
- `[OBSERVED]` §12 p. 88: "Nowhere had any quantum assumption or quantization been imported—except in one obvious sense: charge is quantized..."
- `[OBSERVED]` §12 p. 90: "The necessity to postulate many relations, equations and other formulations has been completely removed, including the Planck energy-frequency relation, the Schrödinger equation, the Born rule, and so on."
- `[OBSERVED]` p. 87: "For a single postulate—'particles possess a rest frame frequency'—collapses the entire edifice of quantum mechanical postulates into corollaries... Seven postulates reduced to one is not interpretation. It is mathematics."
- `[OBSERVED]` §1 p. 4: "Assuming only Lorentz-covariant classical fields, local conservation laws, and nonlinear field dynamics..."
- `[OBSERVED]` public claim C-08: "I've introduced zero new physics in it."

**Evidence — premises actually used (each with location):**

| # | Premise / parameter | Where used / admitted |
|---|---|---|
| 1 | Ontic realism + "interpretation-free" criterion | §1 p. 4; §3.6 p. 13; §12 p. 88 ("core assumption... not taken as a postulate") |
| 2 | Lorentz invariance of all dynamics | §1 p. 4; §8.1 p. 27; §12 p. 88 |
| 3 | Relativistic energy–momentum relation `E² = p²c² + m²c⁴` and `E = mc²` | §9.1 p. 33 Eq. (50), n. 22 ("obtained by examining the relativistic action and matching... Landau and Lifshitz"); §10.5 p. 54 |
| 4 | `χ ≡ E₀/ω₀` by definition; no derivation of its value | §7 p. 23 Eq. (14), pp. 24–25 Eqs. (29)–(31) |
| 5 | `χ = ℏ`, `g₁ = 2q/ℏ`, and `κ` fixed from experiment | §10.4 p. 53 ("χ = ℏ and g₁ = 2q/ℏ are determined experimentally"); §10.5 p. 56; §11 p. 58 ("Each was selected to recover one of the χ, g₁, or κ terms"); §11.2 p. 61 |
| 6 | A single phase frequency / rest-frame clock; breathers excluded | §5.2 pp. 17–18; §5.4 pp. 18–19; §7 p. 23 |
| 7 | Charge and energy conservation | §4 p. 15; §12 p. 88 ("necessarily assumed") |
| 8 | `ψ = √ρ e^{iθ}` as complex order parameter; phase coherence; S¹/S²/S³ construction | §8.2 pp. 29–31 Eq. (37); §12 p. 89 ("normed division algebra") |
| 9 | U(1) phase symmetry (`θ₀` gauge) and gauge invariance of `A_μ` | §1 p. 4 ("effective U(1) symmetry (for simplicity)"); §10.3.1 p. 46; §10.3.3 p. 49 |
| 10 | Most general **local, second-order, Hermitian, dimension ≤ 4** Lagrangian, no higher derivatives | §10.1 p. 37; §10.3.2 pp. 42–44; p. 44 ("Is this a unique choice? No upper limit exists... the approach remains mainly heuristic") |
| 11 | Dimension-6 terms: 7 monomials, 4 terms, 3 new independent parameters "determined experimentally"; set to vanish if match | §10.3.4 p. 52 |
| 12 | "True ontic Lagrangian must be nonlocal" / nonlocal nonlinear restoring force | §5.4 p. 19; §8.1 p. 29; §10.2 p. 40; §10.3.2 p. 43; §11.7.8 p. 86 and n. 64 ("possibly non-causal") |
| 13 | Existence of a stable soliton solution; never constructed | §12 p. 89 ("Fair, but unreasonable... deduced to exist given... realism") |
| 14 | Born rule, via Bohmian mechanics; measurement/probability not derived | §1 p. 4; §8.3 p. 31 (`ρ_q = q\|ψ\|²` "by definition"); §12 p. 90 |
| 15 | Charge quantization; positive-frequency branch; linearity/superposition/eigenstates; transition probabilities deferred | §12 pp. 88–89; §10.5 p. 54 n. 38; §10.6 p. 57; §11.4.8 p. 75 ("beyond the present scope") |
| 16 | Causality "goes unpostulated"; nonlocal/hidden dynamics allowed | §8.1 p. 29 n. 17 |

**Analysis:**
- Some of these are normal physical assumptions, not vices. The vice is the assertion that there are **no postulates** or **no new physics**. The model adds a medium/soliton ontology, an unknown nonlocal nonlinear stabilizing force, a single-frequency clock, a complex phase-density representation, and free effective parameters. "No new physics" is contradicted by the paper's own statement that "the true ontic Lagrangian must be nonlocal" (p. 43), that the nonlocal cohesive interaction is necessary (p. 86), and that the form of the "nonlinear nonlocal Lorentz-invariant restorative force" is an open question (p. 89). Public claim C-08 ("zero new physics") repeats the contradiction.
- **`χ` is not derived.** Defining `χ ≡ E₀/ω₀` and dividing `E = γE₀` by `ω = γω₀` yields `E/ω = E₀/ω₀` identically; that is a restatement of wave kinematics, not a derivation of the numerical Planck constant or of quantum discretization. The paper itself says "the experimental determination of the value χ = ℏ nor the detailed origin of its particular value" remains (p. 25, n. 15 area) and that `χ = ℏ` is "determined experimentally" (p. 53). A fitted constant is legitimate in an effective model; it is not a derivation from Lorentz invariance alone.
- **The dimension-4 cutoff is admitted arbitrary/heuristic.** p. 44: "Is this a unique choice? No upper limit exists... As the dimension of charge has no concrete definition, the approach remains mainly heuristic." p. 52: dimension-6 survivors have "3 new independent parameters whose values must be determined experimentally... may safely be taken to vanish if a strong experimental match... can be demonstrated." This directly contradicts "no new physics" and "unique lowest-order."
- **The "single postulate" claim is a re-description.** If one allows "particles possess a rest-frame frequency" as a postulate, one still needs `E = mc²`, `χ = ℏ`, `g₁`, U(1)/gauge, complex ψ, Born rule, charged quantization, nonlocal force, etc. "Seven postulates reduced to one" is not a parameter count; it is a relabeling of assumptions as "deductions." `E = χω` with `χ` fitted to `ℏ` does not explain why `E` is quantized or why the relation is universal.

**Correction / next check:** Publish an explicit axiom/parameter list and separate (a) definitions, (b) mathematical identities, (c) empirical inputs, (d) fitted parameters, (e) conjectures. Replace "no postulates/no new physics" with a precise statement of the model class and parameter count. Prove or withdraw the "single postulate" parsimony claim; report AIC/BIC-style parameter comparison only if meaningful. Treat the nonlocal force and soliton existence as new/model assumptions until derived. Align public C-08 with the paper.

---

#### F-04 [Critical] Appendix B evades Bell's theorem; the "continuous field" is itself a hidden-variable ontology, and nonlocality is asserted but never formalized

**Location:** Appendix B p. 92; cross-refs §8.1 p. 29 n. 17; §10.3.2 p. 43; §11.7.8 p. 86; §12 p. 89; footnote 68 p. 92.

**Evidence:**
- `[OBSERVED]` App. B p. 92: "Bell's theorem proves that there can be no local 'hidden variable' theories that reproduce measurable correlations and entanglements produced by the Hilbert space formalism. The framework discussed is explicitly nonlocal, the matter here is the wave, and the wavefunction is the distributed representation of the wave. There are no hidden variables beneath the field ontology for Bell's theorem to constrain."
- `[OBSERVED]` App. B p. 92: "Bell's theorem does not refute nonlocal realistic theories but demands them instead." "Bell chose to abandon locality, and so does this framework."
- `[OBSERVED]` App. B p. 92: "For explicitness: Bell's theorem is not relevant here; the framework does not deal with local 'hidden variables' but a continuous spacetime-filling ontic field. Similar to QED, but without the quantization."
- `[OBSERVED]` footnote 68 p. 92: "Though do recall how the theory presented here needs no interpretation at all."
- `[OBSERVED]` §8.1 p. 29 n. 17: "One might assume causality comes as part and parcel with Lorentz invariance, although it does not." §8.1 p. 29: "the entangled state of the field and a nonlocal nonlinear restoring force may ensure the event happens as observed... causality goes unpostulated."
- `[OBSERVED]` §11.7.8 p. 86: "bilinearity alone is not sufficient to keep the soliton together... what was necessary was a nonlocal cohesive interaction." §10.3.2 p. 43: "the true ontic Lagrangian must be nonlocal."
- `[OBSERVED]` §12 p. 89: "described but not prescribed nonlocality... The analysis does not depend on either; they are deduced to exist as a necessity but do not participate directly in the calculations."

**Analysis:**
1. **A continuous classical field is an ontic beable/hidden-variable space.** Bell's assumptions (realism, locality, measurement independence) apply to any local realistic model, including a classical field with local dynamics. Saying "there are no hidden variables beneath the field ontology" is a definitional dodge: the field configuration is the hidden variable. If the field is local, Bell's theorem constrains it; if it is nonlocal, that must be shown in equations. The theorem is therefore relevant, not "not relevant."
2. **"Explicitly nonlocal" is merely asserted.** The paper says nonlocality "may ensure" events (§8.1), "must be nonlocal" for the Lagrangian (§10.3.2), is "necessary" for the soliton (§11.7.8), yet "do[es] not participate directly in the calculations" (§12). No nonlocal kernel/equation is given; no proof of Lorentz invariance/no-signaling; no preferred-frame analysis; no construction of an entangled two-particle state or Tsirelson bound. A nonlocal instantaneous restoring force with "causality unpostulated" is exactly where relativistic no-signaling constraints must be checked, not assumed.
3. **Bell's theorem does not "demand" nonlocal realistic theories.** Bell inequality violations rule out local realism under the standard assumptions; they leave nonlocal realism, non-realist interpretations, or measurement-dependence/superdeterminism etc. The paper's "demands them" overstates; it does not derive a nonlocal realism.
4. **"Similar to QED, but without the quantization" is not a solution.** QED is local Lorentz-invariant QFT with entanglement and Bell violations; a classical continuous field without quantization is a different model and cannot reproduce Bell/antibunching correlations unless given nonlocal dynamics, which the paper does not supply. App. A's claim that classical fields explain antibunching (F-18) compounds this.
5. **Footnote 68 contradicts the entire exercise.** The paper is an ontic interpretation (soliton as the reality behind ψ); claiming it "needs no interpretation at all" is self-refuting and shows the interpretation-free criterion (F-01) is not consistently applied.
6. **Criticism of Bohmian mechanics is inaccurate.** "The only criticism of Bohmian mechanics is the idea of a pilot wave as a separate entity... which must ultimately violate Lorentz invariance" is not the only criticism (there are also preferred-frame/nonlocality issues, empirical equivalence, tails, measurement/contextuality); and the paper's own nonlocal field has the same Lorentz/no-signaling problem. Bell's personal advocacy of Bohmian mechanics does not validate this paper's nonlocal field ontology.
7. **Multi-particle gap:** §§9–10 derive a single-particle linear wave equation; no tensor-product structure, entanglement, or measurement correlations are derived. App. B asserts the correlations are covered by "the wave" without any multi-soliton construction. The Born rule is also not derived (F-16).

**Correction / next check:** Either (a) formulate the nonlocal field dynamics (kernel, preferred frame or Lorentz-invariant nonlocal operator), prove no-signaling and Lorentz consistency, and reproduce Bell/Tsirelson correlations from an explicit multi-soliton state; or (b) state that Bell correlations are an open problem and remove "not relevant"/"demands nonlocal realism." Treat field configurations as beables; cite Bell's theorem accurately; remove the "no interpretation" footnote; engage with actual criticisms of Bohmian mechanics and with relativity/no-signaling bounds.

---

### 3.2 High findings

#### F-05 [High] Point-particle elimination relies on classical pathologies, contested renormalization claims, and category errors about spin and the Lamb shift

**Location:** §3.1 p. 9; §3.2 pp. 9–10.

**Evidence:**
- `[OBSERVED]` §3.1 p. 9: "The electron's spin exhibits an anomalous magnetic moment gₑ − 2 and indicates a spatially distributed charge structure incompatible with any rigid mass structure."
- `[OBSERVED]` §3.1 p. 9: "Some physicists believe the radius has been constrained to 10⁻²⁰ m, although the constraint answers the wrong question—it bounds rigid-body structure while the interaction field of the electron already has spatial extent at the Compton wavelength and classical electron radius."
- `[OBSERVED]` §3.2 p. 9: point charge field energy infinite; "Were that true, a single electron could solve all of humanity's energy problems!"
- `[OBSERVED]` §3.2 p. 10: "Renormalization becomes necessary, absorbing infinities with arbitrary cutoffs. Such a divergence management procedure has neither explanatory power nor mathematical legitimacy."
- `[OBSERVED]` §3.2 p. 10: "Within the framework of point particles, absolutely zero physical mechanism for spin exists. The problem proves serious: spin encodes an S³ structure impossible to embed within 3-dimensional space without Hopf fibrations, Skyrmions, or other extended topological structures."
- `[OBSERVED]` §3.2 p. 10: "the Lamb shift occurs precisely in such a scenario and the Dirac equation fails to generate the shift in the fine structure."

**Analysis:**
- **QFT vs classical point charge.** The empirically successful electron is a pointlike coupling in a quantum field theory, not a classical point charge with infinite electrostatic self-energy. QED's anomalous magnetic moment is a radiative prediction, not evidence of a spatial charge distribution; `g − 2` is one of the most precise tests of a pointlike QFT interaction. Electron form-factor constraints bound compositeness/charge radius; a Coulomb field extending to infinity is not a "charge radius." The argument conflates classical electrostatics, effective field theory and quantum form factors.
- **Renormalization.** Divergent integrals are regularized in a scheme-independent way; bare parameters are unobservable; renormalized QED makes finite predictions. "Arbitrary cutoffs" and "neither explanatory power nor mathematical legitimacy" are contested and outdated; modern EFT/renormalization group gives explanatory structure. The classical infinite self-energy is real for a classical point charge but is not an empirical failure of the quantum pointlike electron. The "single electron could solve energy problems" line is rhetoric, not a physical argument.
- **Spin.** Spin-1/2 is an internal representation of the universal cover of the Lorentz/Poincaré group; it does not require an `S³` spatial embedding, a Hopf fibration, or a Skyrmion. Stern–Gerlach and `g − 2` are predicted by quantum mechanics/QED. "Zero physical mechanism" is a category error: a point particle in QFT carries spin as a field representation, not as a literal rotating extended body. The paper later omits spin entirely (F-02), so this elimination criterion is not carried through.
- **Lamb shift / l = 0.** The Dirac equation with a Coulomb potential gives the fine structure but not the QED Lamb shift; the Lamb shift arises from radiative corrections (and finite nuclear size). A nonzero `l = 0` probability density near the nucleus is not a classical trajectory "passing through" the nucleus; probability density is not a material point occupying a configuration-space point. The Dirac equation's failure to produce the Lamb shift is expected/known, not evidence that a pointlike electron cannot exist.
- **Selective use of QED.** The paper rejects QED ontology but uses QED's `g − 2`, Lamb shift, and screening as facts and requirements (§4). One cannot invoke QED precision to reject QED's ontology without engaging QED's actual structure.

**Correction / next check:** Separate classical point-charge pathologies from QFT pointlike interactions; cite renormalization/EFT and precision tests. Remove the claim that `g − 2` implies spatial charge structure. Treat spin as a representation/quantum number, or explicitly state a classical mechanism requirement. Correct the Lamb-shift and `l = 0` discussion. Restrict the elimination to classical point-charge models if that is the intended target.

---

#### F-06 [High] Rigid-body elimination is overgeneralized, and the critique of Poincaré stress applies equally to the paper's unexplained restoring force

**Location:** §3.3 pp. 10–11.

**Evidence:**
- `[OBSERVED]` §3.3 p. 10: "Rigid bodies also fail to exhibit the SU(2) spin group action; assuming identical charge and mass distributions, the gyromagnetic ratio equals 1, contradicting the observed value of gₑ ≈ 2. Further, straightforward calculation of necessary spin speed gives a value beyond the speed of light c."
- `[OBSERVED]` §3.3 p. 10: "Born demonstrated the incompatibility of rigid bodies with the principle of relativity."
- `[OBSERVED]` §3.3 p. 11: "Poincaré added an ad hoc 'Poincaré stress' without physical origin, obtaining the correct equation in the 1905 paper... Poincaré offered zero answer. Without acceptance of such a mysterious mechanism, the 4/3 problem remains unresolved."
- `[OBSERVED]` §3.3 p. 11: "The same holds for any plane drawn in the interior of the electron. A stable rigid body electron with any finite uniform 'charge' proves impossible and remains destined to explode."

**Analysis:**
- **Born rigidity** forbids a rigid body from being accelerated or set into rotation in relativity; it does not forbid a rigid body moving uniformly. The electron in an atom accelerates, so rigid models fail, but the statement needs that qualification.
- **`g = 1` assumes identical charge and mass distributions.** A rigid (or rigid-like) extended body with different charge/mass distributions can have `g` different from 1; a thin ring at the equator can give `g ≈ 2`. The claim only rules out a uniform identical-distribution model, not all rigid bodies.
- **Spin speed beyond `c` depends on radius.** For a uniform ring, `v = ℏ/(2mR)`; `v < c` whenever `R > λ̄_C/2 ≈ 1.93×10⁻¹³ m` (the reduced Compton scale), while the classical radius `2.82×10⁻¹⁵ m` gives `v ≈ 68.5c`. The paper does not state which radius is assumed; a rigid body of Compton size can spin subluminally. The claim "straightforward calculation" hides a radius assumption.
- **`SU(2)` group action** is not a property a classical rigid body is required to "exhibit" spatially; spin-1/2 is an internal representation. A classical rigid body has SO(3) rotational configuration space; the failure to realize SU(2) as a literal spatial rotation is not a disproof of pointlike/quantum spin.
- **Poincaré stress.** Poincaré introduced cohesive stresses to balance electrostatic repulsion and make the stress-energy tensor consistent; they are a standard bookkeeping necessity of classical extended electron models. Whether they are "ad hoc" is a reasonable criticism, but the paper replaces them with a **nonlocal nonlinear restoring force** whose form is unknown (§5.4 p. 19; §12 p. 89) and whose Lagrangian is not specified. That is at least equally "mysterious"; Poincaré at least wrote a stress tensor. "Poincaré offered zero answer" is also historically too strong: Poincaré located the stress in the aether/electron framework and did not pretend to derive a dynamical mechanism, but he did not leave it literally unspecified.
- **"Any finite uniform charge rigid body explodes"** assumes no non-electromagnetic binding. A rigid body with additional cohesive stresses (precisely Poincaré's proposal) can be in equilibrium; the statement is a tautology given the assumptions.

**Correction / next check:** Qualify rigid-body claims to specific uniform models; state the radius assumption in any spin-speed calculation; distinguish classical rigid rotation from spin representation; acknowledge Poincaré stress as a standard stress-energy requirement and explain why the proposed soliton force is more explanatory (it is not yet specified). Do not claim universal impossibility from a uniform toy model.

---

#### F-07 [High] Poincaré's "La fin de la matière" is presented as an absolute conclusion; the actual essay is explicitly tentative and records a serious experimental challenge

**Location:** §3.4 p. 11; §12 p. 88 (Poincaré as authority); App. C p. 93.

**Evidence:**
- `[OBSERVED]` §3.4 p. 11: "In his 1906 essay 'La fin de la matière,' he followed the logic to its surprising conclusion... He claimed the 'real' mechanical mass... amounts to zero. If mass is entirely the product of the electromagnetic field, and matter is inseparably connected with mass, then matter itself could not exist."
- `[OBSERVED]` §3.4 p. 11: "'In this system there is no actual matter,' he wrote, 'there are only holes in the aether.'" "His conclusion proved absolute: 'There is no more matter, since the positive electrons no longer have real mass...'"
- `[OBSERVED]` External check: the Wikisource translation of *The End of Matter* (1906) opens: "This discovery is not definitely established"; after deriving the zero real mass result: "This conclusion is based, however, on the hypothesis mentioned before"; near the end: "Kaufmann arrives with new experiments... thus the whole building seems to break down, and matter seems to keep its justification to exist." It also says "we still can decide ourselves for the first hypothesis."
- `[OBSERVED]` §3.4 p. 11 uses "positive electrons" without noting that in 1906 this meant positive charge carriers, not positrons (discovered 1932).

**Analysis:**
The quoted phrases do appear in the essay, but the paper strips their hypothetical and provisional context. Poincaré presents the "holes in the aether" conclusion as one branch of a hypothesis ("I intentionally say 'much smaller'... by this assumption..."), immediately notes that the real-mass-zero result rests on hypotheses, and closes by describing Kaufmann's experiments as making "the whole building seem to break down." The paper's "followed the logic to its surprising conclusion" and "His conclusion proved absolute" reverse the epistemic status. This is load-bearing: §3.4 uses Poincaré as an authority anticipatory of the paper's "end of matter"/field ontology, and §12 invokes Poincaré as having "proven" Maxwell from conservation and Lorentz invariance (F-08/F-16). A historian reading the essay would not grant the claim "matter itself could not exist" as Poincaré's settled conclusion; it is a conditional exploration. The "positive electrons" terminology also invites anachronistic confusion with antimatter.

**Correction / next check:** Quote the essay with its disclaimers; state that Poincaré explored a conditional hypothesis and regarded it as unsettled/contradicted by Kaufmann's data; distinguish "positive electrons" from positrons. Reduce the argument's reliance on Poincaré's authority and present the field ontology as a modern hypothesis, not a Poincaré theorem. Cite the French original and pages; include the 1908 *Science and Method* context separately.

---

#### F-08 [High] QFT, Lamb, Casimir, Kelvin/Maxwell and Skyrme/QCD are misrepresented in ways that carry the historical argument

**Location:** §3.4 pp. 11–12; §3.5 p. 13; §5.1 p. 16 n. 9; §12 p. 88.

**Evidence:**
- `[OBSERVED]` §3.4 p. 12: "QFT lacks an ontological framework because of field quantization, as explained by Willis Lamb in [15]—though Lamb may have intended something different."
- `[OBSERVED]` §3.4 p. 12: "Interactions in QFT represent nonlinear effects; the most basic calculations like the Casimir effect result in infinite divergences, much like the Rayleigh model of blackbody radiation." Footnote 8: "Which admits explanation through van der Waals forces without summing 1 + 2 + 3 + 4 + ... and declaring it −1/12."
- `[OBSERVED]` §3.4 p. 11: "The theory lost traction when Maxwell's equations were found incapable of supporting stable vortices. Furthermore, Maxwell's naively mechanical aether was eventually eliminated by the Michelson-Morley experiment."
- `[OBSERVED]` §3.5 p. 13: "The Skyrme model remains the main competitor to the enormous framework of Quantum Chromodynamics (QCD)."
- `[OBSERVED]` §5.1 p. 16 n. 9: "Interestingly, Skyrmions emerge from large-N QCD as effective descriptions of hadrons [30]." (Direct contradiction of "competitor to QCD.")
- `[OBSERVED]` §3.4 p. 12: "At such a field strength, the work done over the reduced Compton wavelength of the electron equals the electron's rest energy, enabling spontaneous pair production. Near the limit, nonlinear electromagnetic forces become comparable to linear forces. Ideal conditions for formation of vortices. Surprisingly, nobody at the time thought to revisit the old assumptions..."

**Analysis:**
- **Lamb & Scully [15].** Their 1969 paper argues that the photoelectric effect admits a semiclassical explanation (classical field + quantized atom); it does not prove QFT lacks an ontology, nor is it a general critique of field quantization. The parenthetical "though Lamb may have intended something different" is an admission that the citation does not establish the claim. (External check: NASA NTRS 19690054849 describes "classical field falling on quantized atomic electron.") There is also a related Lamb & Scully "anti-photon" argument; either way, it is not an ontological proof against QFT.
- **Casimir effect.** The Casimir force/energy between plates is finite after regularization, `E/A = −π²ℏc/(720d³)`; the divergent zero-point sum is a UV artifact removed by renormalization. Footnote 8 conflates zeta-regularization of `1+2+3+...` with a Casimir derivation; the Casimir effect is not an example of an unresolved infinite physical divergence. This is a substantive physics misrepresentation, not a rhetorical quibble.
- **Kelvin/Maxwell/Michelson–Morley.** Kelvin's vortex atoms lived in an ideal (inviscid) fluid and declined for multiple reasons (lack of quantitative predictions, failure to explain spectra/periodic table, rise of quantum/atomic physics); "Maxwell's equations were found incapable of supporting stable vortices" is not the historical cause, and linear Maxwell vacuum has no stable particle-like solitons (it does have diffractive knots, which the paper itself acknowledges in §5.3). Michelson–Morley constrained aether drag but did not "eliminate" the aether; Lorentz's ether and Lorentz invariance remained, and special relativity reinterpreted kinematics. The paper's causal narrative is oversimplified and anachronistic.
- **Skyrme vs QCD.** The Skyrme model is a low-energy effective description of QCD (baryons as topological solitons of the chiral field), not a competitor to QCD; the paper's own footnote 9 says it emerges from large-N QCD. The "main competitor" sentence is internally contradictory and misleads the reader about the status of Skyrmions.
- **Schwinger-field vortices.** The identity `eE_cλ̄_c = m_ec²` is correct (Eq. 5; see §5.2). But "ideal conditions for formation of vortices" is an unsupported inference: strong-field QED predicts vacuum instability/pair production and nonlinear polarization, not a stable classical electromagnetic vortex soliton. "Nobody at the time thought..." is speculative history; "surprisingly" is rhetoric.

**Correction / next check:** Correct the Lamb/Scully citation and its scope; remove/replace the Casimir-divergence claim; distinguish renormalized QFT from classical divergences; qualify Kelvin/Maxwell/Michelson–Morley history and cite primary history; state Skyrme as an effective QCD model (and reconcile with footnote 9); label Schwinger-scale vortex formation as an open hypothesis, not a consequence of QED. Cite strong-field QED reviews for the pair-production regime.

---

#### F-09 [High] Soliton analogies and the generic "pass-through" claim do not support a 3+1D electromagnetic soliton

**Location:** §3.5 pp. 12–13; §1 p. 5; §4 p. 15.

**Evidence:**
- `[OBSERVED]` §3.5 p. 13: "A sharp example: a hurricane, which constitutes a vortex soliton... A nuclear mushroom cloud constitutes a toroidal vortex, a type of soliton... Caught in a traffic jam... A soliton within a human medium. Macroscopic solitons are pervasive."
- `[OBSERVED]` §3.5 p. 13: "Upon aggregation of their field structure, solitons reproduce all trajectories and properties of a rigid body or point-like particle. A fascinating property of solitons: they pass through each other while retaining their shapes, with the side effect of a phase shift."
- `[OBSERVED]` §1 p. 5: "Solitons pass through each other unchanged, gaining only a phase shift; from this property, an open path toward Fermi–Dirac statistics on ontological grounds is available."
- `[OBSERVED]` §3.5 p. 13: "The Skyrme model remains the main competitor to... QCD."

**Analysis:**
- Hurricanes, mushroom clouds and traffic jams are **driven/dissipative** structures or kinematic shock jams, not Hamiltonian solitons: they require continuous energy input/gradients and dissipate; they are not localized non-dispersive solutions of a closed Lorentz-invariant field equation. Optical-fiber solitons are 1+1D temporal solitons balancing dispersion and nonlinearity, not evidence for a stable 3+1D electromagnetic particle.
- **Shape-preserving pass-through is special to integrable 1+1D systems** (e.g., KdV, sine-Gordon). In 3+1D, generic solitons scatter, radiate, deform or annihilate; there is no theorem that all 3D solitons pass through unchanged. The paper uses this claimed property to explain the electron passing through a nucleus and to hint at Fermi–Dirac statistics, but no 3+1D integrable model or topological scattering calculation is provided. The Finkelstein–Rubinstein theorem (cited by name only; absent from the reference list) applies to particular topological soliton sectors and does not follow from "pass through with a phase shift."
- **"Aggregation reproduces all trajectories and properties"** is an assertion; no coarse-graining, effective mass, momentum, or scattering derivation is given. The water/air analogies do not fix the nonlinear field Lagrangian or the stability conditions.
- **"Skyrme model main competitor"** is wrong (F-08); the footnote 9 contradiction undermines the historical narrative.

**Correction / next check:** Replace dissipative analogies with explicit 3+1D Hamiltonian soliton models and show which have stable localized solutions (e.g., with a Skyrme term or gauge/topological protection). Restrict pass-through to integrable 1+1D or demonstrate it for the proposed 3D configuration. Derive exchange statistics from a specified topology; cite and apply Finkelstein–Rubinstein properly. Remove the "all trajectories/properties" assertion unless derived.

---

#### F-10 [High] Priority/novelty claims are unsubstantiated, and "Poincaré proved Maxwell from conservation + Lorentz invariance" is false/overstated

**Location:** §2 p. 7; §3.4 p. 11; §8.3 p. 31; §11.4.3 p. 71 n. 54; §12 pp. 88–89; public C-16, C-17, C-19.

**Evidence:**
- `[OBSERVED]` §2 p. 7: "every claimed derivation of the Schrödinger equation has failed upon examination: each assumes what it purports to derive. The derivation presented here is the first to avoid this circularity."
- `[OBSERVED]` §12 p. 88: "The combination of Lorentz invariance, charge and energy conservation produces Maxwell's equations directly as Poincaré had proven long ago."
- `[OBSERVED]` §12 p. 89: "No other derivation in the literature has been found that derives these equations from essentially first principles."
- `[OBSERVED]` §11.4.3 p. 71 n. 54: "soliton mechanics is almost identical in spirit to de Broglie's double solution attempt, yet manages to complete it."
- `[OBSERVED]` §3.4 p. 11: "Poincaré did not stop at diagnosing the failures... In his 1906 essay... followed the logic to its surprising conclusion" (see F-07).
- `[OBSERVED]` public C-16: "Poincaré derived electromagnetism from conservation laws and Lorentz invariance"; C-17 claims independent Hestenes/Consa lineage; C-19 claims a Dirac equation derivation from an "aether-like mesh model."
- `[OBSERVED]` §1 p. 5 and §12 p. 89: spin/Dirac explicitly outside scope; no Dirac/aether-mesh derivation appears.

**Analysis:**
- **Maxwell from Poincaré.** Poincaré's 1905 memoir *Sur la dynamique de l'électron* examines Lorentz covariance of Maxwell's equations and the dynamics of the electron; it does not derive Maxwell's equations from charge/energy conservation plus Lorentz invariance. Lorentz invariance plus conservation laws underdetermines the field equations (many Lorentz-invariant field theories exist); one needs an electromagnetic action/gauge field/field-content assumption (the paper in fact starts from the Maxwell Lagrangian in §10.1–10.2, Eq. (79)/(82)). The claim is at minimum unsupported and historically inaccurate as a derivation claim. `[INFERENCE]` (based on the structure of the paper and standard history; no primary-text proof quoted here).
- **"First to avoid circularity."** No literature survey is provided; prior classical/semiclassical approaches (de Broglie's double solution, Bohmian mechanics, Madelung, stochastic mechanics, Hestenes's zitterbewegung models, etc.) are not compared. The claim "every claimed derivation has failed" is an unverified universal negative. Their own footnote 54 admits closeness to de Broglie's double solution; that is prior art requiring explicit comparison. `[UNVERIFIED]` for the universal claim; `[OBSERVED]` that no survey is supplied.
- **"No other derivation in the literature."** This is not a verifiable priority claim and ignores standard microscopic derivations (e.g., the London equation from BCS/Ginzburg–Landau; Klein–Gordon/Schrödinger from relativistic wave mechanics). What may be new is the particular Lagrangian-elimination path; the paper should claim only that, not "first" or "no other."
- **Public C-16/C-17/C-19.** C-16 repeats the false Poincaré-Maxwell priority. C-17 invokes Hestenes/Consa; the paper cites Consa [28,29] but not Hestenes, and the "completion" claim is not established. C-19 claims a Dirac equation derivation from an aether-like mesh model; the paper explicitly says spin and Dirac are outside scope (pp. 5, 89) and contains no such derivation. These are public-evidence mismatches (F-21).

**Correction / next check:** Conduct and cite a prior-art review; compare the proposed path with de Broglie double solution, Bohm/Madelung, Hestenes, Consa, and classical nonlinear models; state precisely what is new (e.g., the dimension-4 compatibility elimination) and what is not. Remove "first"/"no other derivation." Correct the Poincaré-Maxwell sentence: say Poincaré studied Lorentz covariance of Maxwell's equations, not that he derived Maxwell from conservation laws. Align public claims with the paper's scoped results.

---

#### F-11 [High] §5.1's exclusion of Q-balls, Skyrmions, dark solitons, compactons and Hopfions is incomplete, inconsistent, and relies on an unproved nonlocality loophole

**Location:** §5 p. 16; §5.1 pp. 16–17; §5.3 p. 18.

**Evidence:**
- `[OBSERVED]` §5 p. 16: "Since a convergent nonlinear description of electrodynamics remains unavailable, elimination of all candidates with certainty proves impossible."
- `[OBSERVED]` §5.1 p. 16: "Skyrmions are sidestepped for convenience because they need a scalar (or group-valued) field, whereas electromagnetism remains fundamentally a vector field."
- `[OBSERVED]` §5.1 p. 16: "Q-balls. Ignored because their stability relies on a Noether charge, and they constitute solitons of scalar fields."
- `[OBSERVED]` §5.1 p. 16: "Compactons. These have a strict zero boundary unobserved in a Coulomb field." "Peakons... need discontinuous derivatives in the field (unobserved, the field remains smooth), are also eliminated."
- `[OBSERVED]` §5.1 p. 17: "Although the dark soliton may be eliminated (justified by the absence of an observed continuous field), in the inverted perspective of the medium itself everything described remains attributable to dark solitons... Commitment to bright or dark solitons hence proves unnecessary..."
- `[OBSERVED]` §5.1 p. 17: "Hopfions prove unstable when governed by simple Lagrangians (see Derrick's theorem) though nonlocality in the field dynamics bypasses the restriction."
- `[OBSERVED]` §5.1 p. 17: "Other suitable topologies may exist yet remain unidentified—the Hopfion class remains the sole realistic choice that may be embedded within three dimensions."
- `[OBSERVED]` §5.3 p. 18: "Solutions to Maxwell's equations forming standing waves exist (Rañada Hopfions, solutions of Arrayás-Trueba etc.) although they disperse instantaneously."

**Analysis:**
- **Q-balls.** Their stability relies on a conserved Noether charge; the paper's electron is also charged under a conserved U(1) current (`j_N^μ`, §10.3.3 p. 49, Eq. (111)–(114)) and has a conserved charge. Gauged Q-balls exist and can be stable in 3+1D (e.g., Phys. Rev. D 39, 1665; arXiv:1311.0325); Q-balls are scalar-field solitons, but the paper's own ψ is a complex scalar order parameter. Dismissing them for using a scalar/Noether charge is internally inconsistent and not a proof they cannot model an electron. At minimum they are a serious competitor in the same model-building space.
- **Skyrmions.** They are group-valued chiral fields (SU(2)×SU(2)/SU(2)), not merely "scalar"; but the paper later uses a complex scalar ψ and U(1). The reason for skipping ("EM is vector") is a convenience choice, not an elimination; the paper's own footnote 9 says Skyrmions emerge from large-N QCD, and Skyrmions can realize the SU(2) structure the paper wants. This contradicts "sole."
- **Dark solitons.** The paper posits a continuous medium/field (indeed "the medium itself" is everywhere). Eliminating dark solitons because of "absence of an observed continuous field" contradicts its own ontology; the "inverted perspective" sentence then says everything is attributable to dark solitons and that commitment to bright/dark is unnecessary. That destroys the basis for later claiming a bright fundamental soliton.
- **Compactons.** A compacton's scalar field may vanish outside compact support, but its gauge/Coulomb field can extend to infinity; the "strict zero boundary unobserved in a Coulomb field" conflates scalar support with electromagnetic far field. This is not a decisive exclusion. Peakons are 1D; lower-dimensional defects are already inapplicable, but their existence doesn't rule out 3D embeddings/cores.
- **Hopfions and Derrick.** Derrick's theorem applies to static localized scalar fields with standard kinetic and nonnegative potential in `d ≥ 3`; it does not by itself rule out gauge fields, time-dependent rotating solutions, higher-derivative (Skyrme) terms, or nonlocal theories. For Hopfions, a Skyrme term is required to avoid the Derrick collapse (e.g., arXiv:0911.3673); "nonlocality bypasses the restriction" is an assertion, not a stability theorem. A nonlocal theory can evade Derrick's scaling assumptions but may still be unstable; no proof or explicit kernel is given. The paper itself admits vacuum Hopfions "disperse instantaneously" (§5.3), so they are not static finite-energy solitons; "recent non-null solutions" (p. 17) are exact Maxwell configurations at an instant, not stable localized particles.
- **"Other suitable topologies may exist":** direct admission that the elimination is not exhaustive; "Hopfion class remains the sole realistic choice" is contradicted by the same sentence's first clause and by Q-balls/Skyrmions/dark solitons.

**Correction / next check:** Define the allowed field content and topology precisely; keep Q-balls (including gauged Q-balls), Skyrmions, compactons and dark solitons in the comparison unless a theorem excludes them. Prove stability for the specific nonlocal theory; state the nonlocal kernel/Lagrangian and demonstrate that it evades Derrick without instabilities. Distinguish Maxwell null/knotted solutions (which diffract) from static solitons. Remove "sole realistic choice" until the classification is exhaustive.

---

#### F-12 [High] §5.2's breather exclusion is not a deduction; it relies on an overbroad radiation claim, misuses lifetime bounds, and contradicts the paper's own treatment of Zitterbewegung

**Location:** §5.2 pp. 17–18; §10.5 p. 54 n. 38.

**Evidence:**
- `[OBSERVED]` §5.2 p. 17: "If an electron were a breather soliton, the electron would possess multiple or at least two phase frequencies... such coupling presents a radiative path for the electron at rest... Such decay goes unobserved. That electrons constitute breather solitons proves inconceivable. Electrons are therefore fundamental."
- `[OBSERVED]` §5.2 p. 17: "A fundamental solitons can be modeled with a rest frame phase frequency of ω₀. Harmonics... strictly as a polarization rather than a internal flow of energy... Zitterbewegung, running at twice the phase frequency, remains permitted so long as the Zitterbewegung is restricted to non-energy flow."
- `[OBSERVED]` §5.2 pp. 17–18: "Any nonzero radiative coupling, however feeble, implies continuous loss of energy and thus finite lifetime. Yet the experimental lower bound on electron stability exceeds 10²⁸ years, with zero observed change in mass at the level of one part in 10¹⁸ [32, 33]. Stability is absolute."
- `[OBSERVED]` §5.2 p. 18: "The secondary mode of a hypothetical breather electron demands exact non-radiative character: perfectly decoupled from the electromagnetic far-field despite constituting a configuration of an electromagnetic field. In linear electromagnetism, any time-varying multipole moment radiates, prohibiting a secondary mode. One may speculate strong nonlinearities near the Schwinger limit permit 'dark' internal modes... Since zero such framework exists, a single phase frequency of energy constitutes the prudent deduction."
- `[OBSERVED]` §5.2 p. 18: "Since breather solutions naturally decay, they constitute suitable candidates for unstable particles."
- `[OBSERVED]` §10.5 p. 54 n. 38: "The spurious negative 'energy' solutions of the Klein–Gordon equation are ignored."

**Analysis:**
- **Breathers are not universally decaying.** In integrable 1+1D systems (sine-Gordon, nonlinear Schrödinger), breathers are exact non-radiating periodic solutions; in 3+1D their stability/radiation is model-dependent. "Breathers naturally decay" is not a theorem. The paper's own unknown nonlinear/nonlocal dynamics could support a long-lived or exactly periodic mode; no analysis is given.
- **Dark modes are not ruled out by "any time-varying multipole moment radiates."** A spherically symmetric radial breathing mode of a charged soliton has no time-varying radiative multipole beyond the conserved monopole; electromagnetic monopole radiation is forbidden by charge conservation. Thus a symmetric breather can be radiatively dark in linear EM (outside field may remain static Coulomb; internal fields oscillate). A non-spherical soliton may have quadrupole etc., but the paper has not derived its symmetry or proved that every internal mode couples to a radiating multipole. "Zero such framework exists" is an argument from ignorance; and the paper itself posits a framework (nonlocal nonlinear force) whose properties are unknown—exactly where dark modes could live.
- **The "beat frequency never measured" argument** is an absence-of-evidence argument; no dedicated search, sensitivity, or decoupling analysis is provided. A second frequency could be degenerate/close or couple only to forbidden multipoles.
- **Lifetime/mass bounds.** The 10²⁸ yr claim is supported by Borexino's limit `τ > 6.6×10²⁸ yr` for `e → ν + γ` (arXiv:1509.01223 abstract), but that is a bound on one decay channel, not "stability is absolute." Huntemann et al. (arXiv:1407.4408) constrain `(1/μ)dμ/dt = −0.5(1.6)×10⁻¹⁶/yr` for `μ = m_p/m_e`; they do not establish "zero observed change in mass at the level of one part in 10¹⁸" for the electron. The bound is a fractional drift per year, not an absolute electron-mass constancy at `10⁻¹⁸`; the citation is misstated. Experimental bounds are finite; "stability is absolute" is rhetoric.
- **Zitterbewegung contradiction.** In §10.5 n. 38 the paper discards negative-energy KG solutions as "spurious"; Zitterbewegung in the Dirac equation arises from interference between positive- and negative-energy components. The paper cannot invoke a Dirac Zitterbewegung at `2ω₀` as a permitted harmonic while excluding the negative-energy sector that generates it. The distinction between "polarization" and "internal energy flow" is undefined and ad hoc; no dynamical selection rule is given.
- **"Fundamental" conclusion.** Even if a single-frequency solution is assumed, the existence of a breather alternative and the exclusion are not established; "prudent deduction" is a judgment, not a deduction.

**Correction / next check:** Analyze the spectrum of internal modes for a specified nonlinear equation. Prove that all non-fundamental modes have nonzero radiative multipoles or are otherwise excluded; explicitly discuss spherically symmetric/dark modes. Correct the lifetime/mass bounds and their sources. Remove the Zitterbewegung claim or include the negative-energy sector consistently. State the single-frequency assumption as a postulate/open restriction rather than a deduction.

---

#### F-13 [High] §5.3's Euler–Heisenberg discussion is speculative and cannot support stability near the Schwinger limit

**Location:** §5.3 p. 18, Eqs. (4)–(5); cross-ref §3.4 p. 12.

**Evidence:**
- `[OBSERVED]` §5.3 p. 18: `L = ε₀F + (αε₀ / 90πE_c²)(4F² + 7G²) + ...` with `F = ½(E² − c²B²)`, `G = cE·B`; "The Euler-Heisenberg Lagrangian represents the lowest-order QED perturbation to Maxwell's equations, and the critical Schwinger field has an interesting relation to the electron specifically: `e · E_c · λ̄_c = m_e c²`." (Eq. 5)
- `[OBSERVED]` §5.3 p. 18: "Stability remains viable in the realm of known physics insomuch as it is not eliminated from the realm of possibility."
- `[OBSERVED]` §5.3 p. 18: "Ironically, were the technology necessary for testing fields of such intensity ever built, the critical field of pair creation gets entered, interfering with or destroying the electron being measured!"
- `[OBSERVED]` §5.3 p. 18: "Putting experimentally derived limits on these vague notions would require testing modified Maxwell equations such as the Euler-Heisenberg equation at energy scales currently unavailable (approaching the Schwinger limit)—and likely to remain so for a very long time."

**Analysis:**
- Eq. (4) is dimensionally consistent with the standard one-loop Euler–Heisenberg form in the stated invariants (`4F² + 7G²` structure); Eq. (5) is the standard critical-field identity and is numerically correct. The problem is not the coefficient but the domain and inference.
- **Domain of validity:** Euler–Heisenberg is a low-energy derivative expansion valid for fields well below `E_c` (`E,B ≪ E_c`). At `E ~ E_c`, higher-order terms become important and nonperturbative pair production/vacuum instability dominates; it is not a controlled classical nonlinear field theory for a stable localized soliton. Using it as evidence that "stability remains viable" at the Schwinger scale is invalid.
- **"Not eliminated from possibility" is not evidential support.** The argument from ignorance ("we have not proved it impossible") cannot underwrite "must persist indefinitely" or "sole viable ontology." No Lagrangian beyond Maxwell/EH is specified for the soliton; no static solution or stability analysis is presented; "ideal conditions for formation of vortices" is an unsupported jump from vacuum nonlinearity to a localized non-dissipative vortex.
- **Strong-field QED expectation:** Near `E_c`, the vacuum decays via Schwinger pair production into charged pairs/plasma; a test electron would be destroyed/interfered with, as the paper itself notes. This makes the claimed environment hostile to a stable electron soliton, not "ideal"; the paper offers no mechanism for how a soliton survives pair production or distinguishes itself from the pair plasma.
- **"Theory-laden tests"** is vague; the precision tests of QED and strong-field experiments are not dismissed by assertion.

**Correction / next check:** Present Euler–Heisenberg as a low-energy effective expansion, cite its validity domain, and state clearly that near `E_c` the calculation is nonperturbative/unknown. Do not infer stability from "not eliminated." Specify an effective nonlinear Lagrangian and solve for a static localized solution; analyze pair-production/decay channels and stability. If the proposal is that QED vacuum polarization itself creates the soliton, show how the known pair-production instability is avoided or reframes the model. Remove the "ideal conditions" claim unless derived.

---

#### F-14 [High] §5.4 infers fixed frequency from vorticity conservation; the superfluid "Lorentz invariance" analogy is incorrect

**Location:** §5.4 pp. 18–19; footnote 11 p. 19.

**Evidence:**
- `[OBSERVED]` §5.4 p. 18: "Were the electron to shift the overall frequency in the rest frame of the electron, the topological charge shifts as well, and the shift results in decay because the process can be repeated continuously until the charge vanishes."
- `[OBSERVED]` §5.4 p. 19: "the same unknown nonlinear and nonlocal restorative force from which the soliton emerges must also conserve its vorticity, and hence its frequency."
- `[OBSERVED]` §5.4 p. 19: "macroscopic solitons exist in superfluids called 'quantum vortices'... These solitons exhibit pair-antipair creation, charge quantization, attractive and repulsive forces, and can normally be annihilated solely by an anticharge, rendering them robust topological defects."
- `[OBSERVED]` footnote 11 p. 19: "They also exhibit Lorentz invariance, which rendered the analogy so vivid it inspired Russian theoretical physicist Grigory E. Volovik to write... 'The Universe in a Helium Droplet' [34]."

**Analysis:**
- **Topological charge is not frequency.** A conserved integer circulation/winding number does not determine a continuous rest frequency. Vortex rings in superfluids can change radius, speed and energy while conserving circulation; they can emit phonons/radiate energy while preserving topological charge. A soliton can have internal modes and change energy without changing topological charge. The statement "topological charge shifts as well" under a continuous frequency shift is mathematically incoherent: a topological invariant cannot vary continuously unless the configuration ceases to be defined (e.g., through a zero/defect); that is a topological transition, not a smooth frequency change.
- **"Hence its frequency" is an added conservation law.** The paper explicitly invokes "the same unknown nonlinear and nonlocal restorative force" to enforce both vorticity and frequency conservation. That is a postulate of a new conservation law, not a derivation from Lorentz invariance/energy conservation. Energy conservation alone allows the rest energy/frequency to be redistributed (with other particles/radiation) unless an additional stability/topological argument forbids it; the observed electron mass stability is empirical input.
- **"Repeating until charge vanishes"** assumes a continuous path through topological sectors; that is impossible without a singularity/defect, and the paper gives no such dynamics.
- **Superfluid Lorentz invariance.** Nonrelativistic superfluids/BECs obey Galilean invariance; Volovik's point is emergent Lorentz invariance for low-energy quasiparticles/phonons in specific media, not exact Lorentz invariance of the vortices or the full superfluid. "They also exhibit Lorentz invariance" is false as stated and misuses Volovik's analogy. Quantum vortices are line defects, not 3+1D localized particles; their "charge quantization" is circulation quantization (`h/m`), not electric charge; pair creation/annihilation analogies are limited. The analogy cannot establish the electron's rest frequency conservation.

**Correction / next check:** Separate topological charge from energy/frequency explicitly; derive any frequency quantization from a specified Hamiltonian and boundary conditions, or state it as an assumption. Do not claim "topological charge shifts" under a continuous frequency change. Correct the superfluid invariance statement (Galilean; emergent Lorentz for quasiparticles only) and cite Volovik accurately. Explain why a 3D electron soliton is analogous to a line vortex at all.

---

#### F-15 [High] §5.5/§11.7.7's "independent" ω₀ measurement is a low-precision consistency check, not a definitive test of the soliton model

**Location:** §5.5 p. 19; §11.7.7 pp. 84–85, Tables 1–2, Eqs. (232)–(238); §12 p. 89.

**Evidence:**
- `[OBSERVED]` §5.5 p. 19: "can ω₀ be measured independently instead of being inferred indirectly? ... Remarkably, the frequency has already been measured, though without wide recognition. A historical analysis... appears later... complete justification for the directness and independence... That very same experiment demonstrates the robustness even with energy impacts exceeding the equivalent mass-energy of the electron."
- `[OBSERVED]` §11.7.7 p. 85: "The dataset was larger but some representative data that were not subject to systematic errors (through angle calibration) were picked for purely demonstrative purposes." Table 1 rows: Cs-137 160.07 → 69.28 ± 0.5 (90° ± 5°); Cs-137 → 55.73 ± 0.4 (120° ± 5°); Tl-208 632.06 → 55.13 (180° no stated error). "`f̄₀ = (122.1 + 128.2 + 120.8)/3 = 123.7 ± 3.9 EHz`."
- `[OBSERVED]` §11.7.7 p. 85 n. 63: "another choice of selections would be off by 5–10 EHz which still is acceptable taking the variances and systematic errors into account."
- `[OBSERVED]` §11.7.7 p. 84: "In the derivation, only frequency and wavenumber were utilized... the experiment's frequency is experimentally observable... This completes the derivation."
- `[OBSERVED]` §12 p. 89: "Compton's scattering experiment provided the definitive test, yielding a rest-frame electron frequency alongside the anticipated incident-scattered relationship. This was derived without ever even mentioning the word 'photon' or utilizing kinematic arguments, based on an idea Schrödinger proposed in 1927."
- `[OBSERVED]` §11.7.7 p. 84 Eq. (232): `1/ω'_γ − 1/ω_γ = (1/ω₀)(1 − cos θ)`; Eq. (236): `ω₀ = (1 − cos θ)/(1/ω'_γ − 1/ω_γ)`.
- `[OBSERVED]` §11.7.4 p. 83: `ω_γ − ω'_γ = Ω ≡ ω − ω₀` (Eq. 222), followed by "without invoking kinematics, only Lorentz invariance and the soliton's conservation condition..." `[OBSERVED]` p. 85: `f₀ = c/λ_C` convention; Table 2 `f₀ = 123.559 EHz`.

**Analysis:**
- **The arithmetic checks.** Using the three rows, my calculation reproduces approximately 122.15, 128.24, 120.79 EHz; mean 123.73; sample standard deviation 3.97. Table 2 `f₀ = m_ec²/h = 123.559 EHz` is correct. So the reported mean/scatter are internally consistent. But:
  - `±3.9 EHz` is the **scatter of three deliberately selected rows**, not a propagated measurement uncertainty. The input uncertainties (±0.5, ±0.4 EHz; angle ±5°) are not propagated; the Tl-208 row has no quoted uncertainty. The paper itself says other selections are off by 5–10 EHz (~4–8%), so the result is not a precision determination. It is a demonstration/consistency check, not "the definitive test" (§12 p. 89).
  - The data include a student lab report [71] and a textbook example [72] (the paper describes the latter as a “professional nuclear engineer” measurement, but ref. [72] is Knoll’s textbook); the selection of "representative" rows is stated, but with a 3-point sample and large scatter, the agreement with 123.559 EHz is not strong evidence.
- **The formula is generic Compton kinematics.** Eq. (232) is algebraically the standard Compton shift formula (for frequency) and follows from any relativistic energy–momentum conservation plus a photon-like dispersion `ω = c|k|`; it is not unique to the soliton model. Indeed, standard QED/QM predict the same relation. Agreement of an extracted `ω₀` with `m_ec²/ℏ` is a consistency check of generic relativistic kinematics, not a discrimination of the soliton ontology.
- **"Without kinematic arguments."** The derivation uses frequency/wavenumber conservation (`k'_γ = k_γ − k`, Eq. 224; `ω = ω₀ + ω_γ − ω'_γ`, Eq. 229/222) and a branch selection based on energy flow; this is kinematics in frequency/wavenumber language. Calling it "not kinematics" is semantic.
- **"Independent of ℏ."** Operationally, if one measures wavelengths/angles and fits the Compton coefficient, one obtains a wavelength/frequency without using ℏ; that much is true. But the identification of this number as the electron's rest frequency and the comparison `m_ec²/ℏ` use the very `χ = ℏ` relation under investigation; the extraction does not test the soliton's dynamics or the value of `χ`. The abstract's "measurable independently of ℏ" is therefore a statement about an operational definition of the Compton scale, not an independent measurement of the quantum/rest-frequency relation. Also the paper uses `f` (Hz) and `ω` (rad/s) interchangeably in places (Table 2 `f₀` vs Eq. (238) `ω₀`; see F-23).
- **"Robustness with energy impacts exceeding mass-energy."** The photon energies (662 keV, 2614 keV) exceed `m_ec² = 511 keV`; the electron survives Compton scattering, as expected in all standard models. This does not probe the proposed internal soliton at the Schwinger scale or a "non-topological defect" interaction; it is not a test of the model. It does show the electron is not annihilated by these photons, which any correct electron model must accommodate.
- **Schrödinger 1927.** A paper "Über den Comptoneffekt," *Ann. Phys.* 387(2):257–264 (1927), exists (DOI 10.1002/andp.19273870210); the paper's historical attribution is bibliographically plausible, but no citation to it appears in the reference list, and calling it "solved the puzzle" is strong for a semiclassical treatment that was not accepted as a replacement for the photon/QED account. The 1986 *Eur. J. Phys.* review describes Schrödinger's treatment as a semiclassical derivation of the Compton formula, not a settled solution. `[OBSERVED]` bibliographic; `[INFERENCE]` for "solved."

**Correction / next check:** Report the extraction as a low-precision consistency check; propagate errors; show the full dataset and selection criteria; do not call it "definitive." Acknowledge that Eq. (232) is generic Compton kinematics and therefore cannot discriminate ontologies. Distinguish operational `λ_C`/frequency extraction from the theoretical identification `ω₀ = E₀/χ`; do not claim independence from ℏ for the latter. Remove or severely qualify "robustness at energy impacts"; no soliton-specific test is performed. Cite Schrödinger (1927) in the bibliography and describe its scope accurately.

---

#### F-16 [High] §12's "derivations" of E = χω, Planck/de Broglie, Born rule, ψ, and Maxwell are circular, definitional, or unsupported

**Location:** §1 p. 4; §7 pp. 23–25; §8.2–8.3 pp. 29–32; §9.1 pp. 33–34; §10.5 pp. 54–56; §11.4.8 p. 75; §12 pp. 88–90.

**Evidence:**
- `[OBSERVED]` §7 p. 23 Eq. (14): `χ ≡ E₀/ω₀`.
- `[OBSERVED]` §7 p. 24 Eqs. (21)–(31): `E = γE₀`, `ω = γω₀`; "Division of equation (21) by (27) yields... E/ω = χ"; "Planck and de Broglie relations have been obtained without postulation."
- `[OBSERVED]` §9.1 p. 33 Eqs. (50)–(54): uses `E² = p²c² + m²c⁴` and `E₀ = mc²`; expands `ω ≈ ω₀ + (χ/2m)k²`; "Factoring the term out produces what is called the Schrödinger dispersion relation `ω = (χ/2m)k²`." Eq. (53)–(54).
- `[OBSERVED]` §10.5 p. 54 Eqs. (136)–(138): `E = χω = γχω₀ ≈ χω₀ + ½mv²`; "This was not even assumed or postulated here but deduced"; factors `ψ = Ψ e^{−iω₀t}`.
- `[OBSERVED]` §1 p. 4: "the Born rule follows as a corollary via the ontic charge density—not via postulate. The latter assertion follows the path of Bohmian mechanics—repeating the derivation here would be redundant, so any standard reference suffices."
- `[OBSERVED]` §8.3 p. 31: "The quantity `ρ_q = q|ψ|²` represents a source term in Maxwell's equations, constituting the charge-weighted presence by definition."
- `[OBSERVED]` §11.4.8 p. 75: "An analysis of transition probabilities lies beyond the present scope, as the topic deserves treatment of its own."
- `[OBSERVED]` §12 p. 88: "The combination of Lorentz invariance, charge and energy conservation produces Maxwell's equations directly as Poincaré had proven long ago. The rest frame frequency and energy conservation produced Planck and de Broglie's relations... The extended nature of the soliton required representation as a charge density and phase; combining both manifolds produced a wavefunction ψ."
- `[OBSERVED]` §12 p. 89: "most natural possible mapping onto a fundamental normed division algebra (complex numbers)... Any other representation still generates equivalent results."
- `[OBSERVED]` §12 p. 90: "including the Planck energy-frequency relation, the Schrödinger equation, the Born rule, and so on. These are all now derived through construction or lowest order derivation."

**Analysis:**
- **E = χω is a definitional/kinematic identity, not a derivation of Planck's postulate or quantum mechanics.** The paper defines `χ` as the ratio `E₀/ω₀`, assumes the soliton's phase is a Lorentz scalar with boost `ω = γω₀`, and divides by the energy boost `E = γE₀`. The result `E/ω = E₀/ω₀ = χ` is guaranteed by the definitions and the assumption that the same phase frequency transforms as the fourth component of a wave covector. It contains no quantization and no prediction of `χ = ℏ`; that value is fitted (§10.4 p. 53; F-03). The "Planck relation" is not derived in the sense of showing energy quantization; it is a classical wave relation with a fitted conversion constant.
- **Dropping the rest frequency is a choice, not a derivation.** To get the Schrödinger dispersion `ω = (χ/2m)k²`, the paper drops the constant `ω₀` from Eq. (53) and later factors `e^{−iω₀t}` out of ψ (Eq. 138). This is the standard nonrelativistic rest-energy phase convention; it amounts to redefining the zero of energy/phase. The total energy–frequency relation `E = χω` includes `mc²`; the Schrödinger equation uses `E_kin = E − mc²`. The paper does not show how the phase choice follows from ontology; it assumes it. This is a hidden step in "deriving" Schrödinger without postulates.
- **Born rule.** `ρ_q = q|ψ|²` is defined as a classical charge density normalized to the electron charge; it is deterministic, not a probability density for measurement outcomes. Deriving Born probabilities requires a stochastic/measurement argument (e.g., Bohmian equilibrium/typicality) and a Hilbert-space/measurement structure; saying "repeating the derivation would be redundant" is not a derivation. The paper also says transition probabilities are "beyond the present scope" (§11.4.8 p. 75), directly contradicting the claim that the Born rule is derived. `|ψ|²` as charge density does not by itself reproduce Born frequencies for arbitrary superpositions or measurement contexts.
- **ψ's complex structure is a representation choice.** p. 30 n. 20: "Other representations may be chosen and the resultant relations remain identical"; p. 89: "Any other representation still generates equivalent results." Calling complex numbers "most natural" is a convenience (Madelung/real-density-phase formulations exist); it does not derive the complex Hilbert-space structure or linearity/superposition. The paper's own equivalence admission undermines its "interpretation-free"/unique claim (F-01). The `S¹`/`S²`/`S³` construction is asserted from phase/polarization, not derived from a specific soliton solution.
- **Maxwell from Lorentz invariance + conservation.** As in F-10, Lorentz invariance plus charge/energy conservation does not uniquely produce Maxwell's equations; one needs an electromagnetic action and gauge field. The paper itself starts from the Maxwell Lagrangian in §10.2 (Eq. 79/82), not from the claimed Poincaré proof. The sentence is historically and logically unsupported.
- **"Without postulation"** is thus achieved by relabeling: definitions (`χ`, `ρ_q`, `ψ`), representation choices, fitted parameters (`χ=ℏ`, `g₁`), and standard physical inputs (`E=mc²`, dispersion) are presented as deductions. The conclusion's "all now derived" is not supported.

**Correction / next check:** Distinguish definitions/kinematic identities from physical derivations. State explicitly that `χ` is a free conversion parameter fitted to `ℏ`, that the rest-frequency phase is removed by convention, and that the complex representation is chosen for convenience. Derive the Born rule with an explicit measurement/typicality argument or drop the claim; reconcile with §11.4.8. Derive Maxwell's equations from stated assumptions or cite Poincaré only for Lorentz covariance. Count and label all inputs in a table; compare with the claimed "single postulate."

---

#### F-17 [High] §12's soliton-existence argument is a non sequitur; the Newton analogy fails; nonlocality is simultaneously necessary and declared non-participating

**Location:** §12 p. 89; §12 p. 90; cross-refs §10.3.2 p. 43; §11.7.8 p. 86; §5.1 p. 17; §8.1 p. 29.

**Evidence:**
- `[OBSERVED]` §12 p. 89: "Now one objection might be that a soliton solution was never actually produced. Fair, but unreasonable. It has been deduced that the solution must exist given the core assumption of realism; all that has been derived came from that existence deduction alone. When Newton deduced F = ma based on Hooke's law, no one demanded he immediately explain the origin of mass. Has anyone produced the 'particle-wave'? No."
- `[OBSERVED]` §12 p. 89: "the question that should be haunting the mind of the reader is what form the nonlinear nonlocal Lorentz-invariant restorative force takes... These are not new questions, but hopefully this paper has made them accessible..."
- `[OBSERVED]` §12 p. 89: "Another possible objection could be halting at dimension 4 for the Lagrangian, but this was justified by analyzing higher dimensionality terms, with dimension 6 being the minimum next order, which gives terms suppressed by powers of energy/mass relative to the leading order Maxwellian term."
- `[OBSERVED]` §12 p. 89: "Yet another objection could be towards the described but not prescribed nonlocality, but that is equivalent to demanding a soliton solution. The analysis does not depend on either; they are deduced to exist as a necessity but do not participate directly in the calculations."
- `[OBSERVED]` §12 p. 89: "The favoured candidate is a standing wave that self-intersects as a Hopf fibration but here there is no charge and really no physics either. At minimum the candidate must exist, unlike a rigid body or a point particle." (App. C p. 97)
- `[OBSERVED]` §10.3.2 p. 43: "a crucial point: as will eventually become clear, the true ontic Lagrangian must be nonlocal." §11.7.8 p. 86: "bilinearity alone is not sufficient to keep the soliton together... what was necessary was a nonlocal cohesive interaction." §5.1 p.17: "nonlocality in the field dynamics bypasses the restriction [Derrick]."

**Analysis:**
- **Realism does not entail a stable localized soliton.** "Reality is real" (mind-independent reality) is compatible with QFT field quanta, strings, discrete spacetime, etc.; it does not entail that a classical nonlinear field has a stable localized solution. Existence of a solution to an unspecified nonlinear/nonlocal PDE is a mathematical conjecture, not a consequence of realism. The paper itself admits no convergent nonlinear electrodynamics (§5 p. 16), no solution (§12 p. 89), and no specified nonlocal force (p. 89). Asserting "must exist" is a premise, not a deduction. Derrick's theorem and the failure of local Maxwell solitons make existence nontrivial; the "nonlocality bypasses" claim is unproved (F-11).
- **Newton analogy is false.** `F = ma` is an empirical law/postulate, not deduced from Hooke's law; Hooke's law is a separate empirical relation. Newton did not deduce the existence of a specific mass distribution from `F = ma`; the analogy would justify positing a law, not claiming a stable soliton solution exists. "Has anyone produced the particle-wave?" is irrelevant; a theoretical model must still demonstrate consistency/existence.
- **Dimension-6 dismissal is unsupported.** p. 52 itself says the dimension-6 survivors contain "3 new independent parameters whose values must be determined experimentally" and may be set to vanish "if a strong experimental match... can be demonstrated." They are not guaranteed to be suppressed by powers of energy/mass relative to Maxwell without a cutoff/scale argument; p. 44 admits the dimensional assignment is "mainly heuristic" and "no upper limit exists." The conclusion's claim that dimension-6 terms are suppressed is inconsistent with the paper's own parameter count and power-counting caveat.
- **Nonlocality contradiction.** §12 says the analysis "does not depend on" nonlocality and it "do[es] not participate directly in the calculations," but §10.3.2 says the true ontic Lagrangian "must be nonlocal," §11.7.8 says a nonlocal cohesive interaction is "necessary" to keep the soliton together and to explain Compton scattering, §5.1 says nonlocality bypasses Derrick, and §8.1 says causality goes unpostulated. Nonlocality is doing essential conceptual work (stability, existence, scattering) even if absent from the local equations; claiming otherwise is inconsistent. The paper has no equation for it.
- **"There is no charge and really no physics either"** (App. C p. 97) directly concedes the favored candidate is not constructed; "at minimum the candidate must exist" restates the assumption.

**Correction / next check:** Present soliton existence/stability as an open conjecture; remove "must exist" and the Newton analogy. Specify the nonlinear nonlocal operator/Lagrangian; prove or numerically demonstrate a stable localized solution; analyze whether nonlocality is Lorentz-invariant/no-signaling. Reconcile §12's "does not participate" with §§5.1, 10.3.2, 11.7.8; if nonlocality is a postulate, say so. Count dimension-6 parameters and justify their suppression rather than asserting it.

---

#### F-18 [High] Appendix A's antibunching argument contains a mathematical error; the "photon postulate" is a strawman; the empirical record is not engaged

**Location:** Appendix A p. 91; cross-refs §11.1 p. 60; §11.7 pp. 78–87; §12 pp. 88–90.

**Evidence:**
- `[OBSERVED]` App. A p. 91: "No experiment has demonstrated the existence of photons as ontic entities propagating through space. What experiments show is that matter absorbs and emits electromagnetic energy in discrete packets from nonlinearity."
- `[OBSERVED]` App. A p. 91: "The 'anti-photon' Lamb's paper and Scully [15] showed that the photoelectric effect admits a semiclassical explanation... The same reasoning covers the Compton effect, stimulated emission, and laser physics [74]."
- `[OBSERVED]` App. A p. 91: "Antibunching of photons [75] is often cited as evidence that semiclassical theory cannot accommodate it. Classical stochastic fields satisfy g⁽²⁾(0) ≥ 1 by the Cauchy-Schwarz inequality: antibunched light violates this bound. Yet, such derivation assumes detectors passively measure time-averaged intensity. Physical detectors remain themselves systems with discrete stable modes. Accounting for this, antibunching emerges from the source dynamics: a single atom cannot emit two excitations simultaneously because the atom must be re-excited after emitting one. The temporal gap reflects relaxation of the source, not granularity of the field [76]."
- `[OBSERVED]` App. A p. 91: "Khrennikov and colleagues formalized that in prequantum classical statistical field theory (PCSFT) [77, 78], where quantum systems represent classical random fields and all quantum correlations—including entanglement—reduce to classical field correlations. PCSFT reproduces both bunching and antibunching within classical signal theory. No claim is made that PCSFT is a valid framework, but the framework indicates the field-quantizing assertion is sufficient but unnecessary..."
- `[OBSERVED]` App. A p. 91: "Classical waves interfere, and interference can produce correlation functions violating these bounds—not from quantization of fields, but because superposition of amplitude differs from superposition of intensity."
- `[OBSERVED]` App. A p. 91: "The 'photon' postulate struggles to explain diffraction and interference. Enter 'wave-particle duality'... The field ontology is interpretation-free: what exists is the field: what is observed are the effects of the field on excitations of the field."
- `[OBSERVED]` §12 p. 90: "The necessity to postulate many relations... completely removed, including... the Born rule..." §11.4.8 p. 75: transition probabilities "beyond the present scope"; §11.1 p. 60: "quantization was simply the discrete nature of the electrons participating in the field resonance condition..."

**Analysis:**
- **Cauchy–Schwarz error.** For a classical stationary stochastic field with nonnegative intensity `I(t)`, `g⁽²⁾(0) = ⟨I(t)I(t)⟩/⟨I(t)⟩² = 1 + Var(I)/⟨I⟩² ≥ 1`. Wave interference changes `I(t)` but preserves nonnegativity; it cannot make the normalized second moment less than 1. For a single long realization, the same inequality holds for time averages. A measured `g⁽²⁾(0) < 1` requires nonclassical field statistics, or conditional postselection/detector dead time/gating that changes the denominator; those detector effects do not establish that a classical continuous field suffices for the underlying state. The appendix's claim that "classical waves interfere, and interference can produce correlation functions violating these bounds" is mathematically false for the standard intensity correlation. This is the central technical defect of App. A.
- **Source-relaxation explanation is insufficient.** In resonance fluorescence, a two-level atom cannot emit two photons simultaneously because it must be re-excited; that explains the source's antibunching in a quantum model, but the paper extrapolates to all antibunching and to classical fields. It does not explain Hanbury Brown–Twiss photon bunching, single-photon interference, Hong–Ou–Mandel effects, Bell correlations with photons, or sub-Poissonian light from sources not modeled as a single relaxing atom. Marshall–Santos stochastic optics [76] is a nonlocal/zero-point-field alternative with known limitations; PCSFT [77,78] is an incomplete research programme (the paper admits "No claim is made that PCSFT is a valid framework"). An incomplete framework's possibility cannot prove classical sufficiency. PCSFT's claim to reproduce "all quantum correlations—including entanglement" is either nonlocal (and needs explicit Bell/no-signaling analysis) or in tension with Bell's theorem; it is not demonstrated here.
- **The "photon postulate" is a strawman.** QFT's photon is a normal-mode excitation of the quantized electromagnetic field, not a classical billiard-ball "ontic entity propagating through space"; QED explains diffraction, interference, photodetection, and Bell correlations. "Wave-particle duality" is a pedagogical slogan, not a postulate of QED; rejecting the slogan does not refute the quantized field. The appendix's own final sentence ("what is observed are the effects of the field on excitations of the field") tacitly uses field quanta while denying photons.
- **Empirical record.** Single-photon sources, photon antibunching (Kimble et al. 1977, cited [75], is dismissed on detector/source grounds), Bell tests, cavity QED, photoelectric threshold, and Compton scattering collectively constrain local classical field models. While "ontic photon" is a philosophical label and one may interpret the quantized field differently, "No experiment has demonstrated..." is misleading: experiments demonstrate nonclassical electromagnetic field statistics and entanglement that local continuous Maxwell fields do not reproduce. The appendix does not cite or analyze the Bell tests it must confront (App. B).
- **Internal inconsistency.** App. A says discrete absorption/emission arise from material nonlinearity; §12 says no quantization except charge was imported; §11.4.8 says transition probabilities are beyond scope; §11.1 reinterprets Planck quantization as electron resonance. The paper never derives discrete energy levels/selection rules from a specified nonlinear field; asserting them as "material nonlinearity" is another unmodeled mechanism.
- **Lamb & Scully scope.** Their semiclassical photoelectric effect calculation (classical field + quantized atom) does not generalize to all quantum optics; the appendix's "same reasoning covers Compton, stimulated emission, laser physics" is an unsupported extrapolation. `[OBSERVED]` external: NASA NTRS 19690054849 describes "classical field falling on quantized atomic electron"; it is not a no-photon proof for all phenomena.

**Correction / next check:** Correct the Cauchy–Schwarz statement and distinguish field statistics from detector conditioning. Cite and analyze single-photon/Bell/HBT experiments; if invoking PCSFT/stochastic optics, provide a concrete model and show it reproduces the relevant correlations and passes Bell/no-signaling constraints—acknowledging it is incomplete is not evidence. Remove the "photon postulate" strawman; distinguish QFT field quanta from a classical particle-photon. Connect the claim of discrete material levels to an explicit quantization mechanism or stop claiming it. Reconcile App. A with §11.4.8 and §12.

---

#### F-19 [High] Appendix C's ring-model rejection is circular/overgeneralized; the sensitivity claim is numerically false, and the conclusion does not prove "physical impossibility"

**Location:** Appendix C pp. 93–97, Eqs. (239)–(256), Tables/argument; public C-01, C-02, C-03, C-05–C-10.

**Evidence:**
- `[OBSERVED]` App. C p. 95: "though ultimately any estimate involves guessing at charge by assuming a geometry, while ignoring generation of the Coulomb field, spin, and so on. A straight line? A ring? A hopfion-style core...? The problem remains under-specified."
- `[OBSERVED]` App. C p. 95 Eq. (246): `E_vortex = ½ρΓ²R[ln(8R/a) − δ]`; "The formula is from Lord Kelvin, derived for a solid core with characteristic δ = 7/4."
- `[OBSERVED]` App. C p. 96: `I = γ e c/R` (Eq. 252); "Here the simplest case of a ring electron with the charge smeared across a circle would be characterized by γ = 1/(2π)." Then Eq. (253): `R = βλ̄_C`, `a = καR`.
- `[OBSERVED]` App. C p. 96 Eq. (254): `m_pred/m = (2πα γ²/β)[ln(8/(κα)) − δ]`.
- `[OBSERVED]` App. C p. 97: "A popular choice is β = 1, κ = 1... The sensitivity of α to δ proves minute but the NLSE δ = 1.615 from Bose-Einstein condensates [82] may be substituted. What should be used for γ? An almost perfect fit is simply 2. Substituting the fine structure constant yields a prediction ratio of: `m_pred/m = 98.75%`."
- `[OBSERVED]` App. C p. 97: "until realizing that the γ factor is impossible—a ring electron should have a γ equal to 1/(2π) as explained before. A value of 2 would only make sense if the charge were half the radius of the Compton wavelength which cannot fit a toroidal geometry."
- `[OBSERVED]` App. C p. 97 Eq. (256): `1/α = −(2πγ²/β) W₋₁(−βκ e^δ/(16πγ²))`, domain `[−1/e, 0)`; "By differentiating this expression the result proves quite insensitive in the typical parameter ranges to changes in δ... The restriction has killed off most naive toroidal 'charge lines moving at speed of light c' geometries... The toy ring electron theory must be rejected as physically impossible on geometric grounds."
- `[OBSERVED]` App. C p. 97: "The favored candidate is a standing wave that self-intersects as a Hopf fibration but here there is no charge and really no physics either. At minimum the candidate must exist..."
- `[OBSERVED]` public C-01: "History is made: Fine structure mystery solved?"; C-02 implicit equation `1 = 8π α(ln(8/α) − 1.615)`; C-03 robustness `-3% to +7%`; C-05 "will be in chapter 11"; C-06 free variable/2π; C-07 "two really stupid errors"; C-09 `8/e^7` 0.03% approximation; C-10 "The 7? I have no idea."

**Analysis:**
- **Circular geometry.** In Eq. (253), with the "popular choice" `β = κ = 1`, the core size is `a = α R = αλ̄_C`. But `αλ̄_C = r_e` (the classical electron radius, since `r_e/λ̄_C = α` by definition, p. 94 Eq. 245). Thus the model sets the core size to the classical electron radius—using `α`—before solving for `α`. The geometric `α` in the log and the prefactor `2πα` are not independent predictions; the calculation is tuned by construction. The paper admits "under-specified" and "guessing at a geometry," which undercuts the later "physically impossible on geometric grounds."
- **Overparameterized fit.** The model has four free parameters `β, γ, κ, δ` (plus `δ` chosen from NLSE), and one mass equation; one can tune `γ` to 2 to get 98.75%. The paper itself picks `γ = 2` because it is "an almost perfect fit," then rejects it as unphysical. This is reverse engineering, not a prediction. The subsequent rejection applies to the chosen one-parameter family (uniform thin ring, charge speed `c`, `a = καR`, β=κ=1, δ=1.615), not to all toroidal/Hopfion/gauged Q-ball models. "No one's model will be singled out" and "most naive geometries" are not proofs.
- **Eq. (256) checks.** We derived/reproduced the algebra:
  - For `γ = 2`, `β = κ = 1`, `δ = 1.615`: argument `−e^δ/(16πγ²) ≈ −0.0250`; root `1/α ≈ 134.95` (vs CODATA 137.036; ~1.5% off), consistent with `m_pred/m = 98.76%` at `α = 1/137.036`. The stated `98.75%` is arithmetically correct, but it is a tuned fit.
  - Sensitivity: `δ = 1.5 → 1/α ≈ 138.49`; `δ = 1.615 → 134.95`; `δ = 2.0 → 122.92`. The root changes by ~11% in `α` over `δ ∈ [1.5, 2]`, not "minute"; the public C-03 claim of `−3%/+7%` is not reproduced by Eq. (256) under the stated assumptions (it is closer to `−1%/+11.5%` relative to `1/137`, depending on baseline). `[DERIVED]`
  - For the physical ring value `γ = 1/(2π)`, `β = κ = 1`, `δ = 1.615`: the argument is `−e^1.615/(16π/(4π²)) ≈ −3.95`, far below `−1/e ≈ −0.3679`, i.e. outside the stated Lambert-W domain; there is **no real solution** in that model family. The paper does not report this; it only says `γ = 1/(2π)` is "impossible" and that "a value of 2..." would be needed. This is a stronger statement than "geometric impossibility" for all ring models: it is a no-solution result for one family with the assumed scaling.
  - "γ = 2 only makes sense if the charge were half the radius of the Compton wavelength..." is not derived; `γ` is a current/geometry factor; `γ = 2` is `4π` times the simple ring current, not obviously a half-radius condition.
- **What the algebra does support.** Eqs. (239)–(245) (self-energy shell/Poincaré stress, `r_e`, `α = r_e/λ̄_C = 0.00729735256...`) reproduce standard classical-electromagnetism and CODATA relations, with the caveat that Eq. (240) assumes a thin shell (field zero inside `a`); a uniform solid sphere would change the numerical factor. Eq. (246)/(250) are standard thin-ring asymptotic forms (up to the `δ` convention: Kelvin's uniform-vorticity solid core uses 7/4; a wire loop often uses 2). These checks do not fix the inferential problems.
- **"α origin" not solved.** The section ends by saying there is "no theory out there that explains the origin of χ" and "at minimum the candidate must exist"; public C-01/C-05/C-08/C-09 (fine structure "solved," chapter 11, zero new physics, 0.03% `8/e^7`) are not supported. `8/e^7 = 0.00729506` vs `α = 0.00729735` is a −0.031% numerical coincidence; no derivation in the paper, and C-10 admits the exponent 7 is unexplained. `[DERIVED]`

**Correction / next check:** Present the ring calculation as a toy-model family with explicit assumptions; remove the circular `a = καR` relation or derive `a/R` independently; scan and report the full parameter space, including where W has no real solution. Do not conclude "physically impossible on geometric grounds" for all toroidal models from one family; state which geometries are excluded. Report the `γ=2` root (`1/α≈134.95`) and the `δ` sensitivity honestly; correct C-03. Separate the `8/e^7` coincidence from the paper and correct public claims. Acknowledge α's origin remains unsolved (as the section's prose partly does).

---

#### F-20 [High] Appendix C's universality/ℏ-variation speculation contradicts §§7 and 12; "all experiments used electrons" and muonic-hydrogen claims are unsupported

**Location:** Appendix C pp. 97–98; §7 p. 25; §12 pp. 88–89; public C-08, C-12, C-18, C-19.

**Evidence:**
- `[OBSERVED]` §7 p. 25: "the derivation applies to only one soliton species; no claims about universality of internal-frequency relations between species have been put forward."
- `[OBSERVED]` §12 p. 88: "Nowhere had any quantum assumption... except... charge is quantized"; p. 90 "Planck energy-frequency relation... now derived"; §10.4 p. 53 "χ = ℏ... determined experimentally."
- `[OBSERVED]` App. C p. 97: "So far, the χ relationship has only been covered for electrons, but the framework and the experimental data to follow will show an exact match with ℏ, which is not exactly surprising since the exact same dynamics used in these experiments were derived."
- `[OBSERVED]` App. C p. 98: "Almost all experiments ever conducted by humans that verified the Planck relation used electrons in the experimental apparatus (for example in Bragg deflectors) or measured wave packets emitted by electrons. The most accurate test uses angular soliton flux to determine ℏ with dramatic precision. There is one exception however: Muonic hydrogen..."
- `[OBSERVED]` App. C p. 98: "It is quite likely that the ratio is almost the same if not identical, given how small these anomalies remain (except for the implied mass of the proton). It would not be surprising if people discover that ℏ is very specific to electrons at some point in the distant future, or at least to leptons, and has to be perturbed for deepening understanding of hadrons and the like."
- `[OBSERVED]` public C-19: "deriving the Klein–Gordon/Dirac equation from an aether-like mesh model"; C-18: "wave medium under constant elasticity and density has one speed, c."

**Analysis:**
- **χ=ℏ is calibration for one species, not universality.** `χ` is defined as `E₀/ω₀` for the electron; matching `ℏ` is fitting a conversion factor. §7 explicitly disclaims universality; §12 and App. C then treat it as universal/exact. The later speculation that `ℏ` may be electron/lepton-specific and "perturbed for hadrons" directly contradicts the claimed derivation of a universal Planck relation and public C-08 ("zero new physics"). It is not supported by any calculation or data; it would require a new species-dependent constant/medium dynamics.
- **"Almost all experiments used electrons" is false/overbroad.** The Planck constant has been determined by blackbody radiation, photoelectric effect, X-ray/crystal-density measurements, atomic recoil (e.g., Rb/Cs), and Kibble-balance/electrical metrology; since the 2019 SI redefinition `h` is fixed by definition and realized through macroscopic/atomic standards. Electron-based spectroscopy is important, but not "almost all." "Angular soliton flux" is undefined, uncited, and not a recognized measurement; "dramatic precision" is unsupported. There is no experimental test of species-dependent `ℏ`.
- **Muonic hydrogen.** Muonic hydrogen replaces the electron by a muon; its spectroscopy is a high-precision test of bound-state QED and lepton universality with the same `α` and `ℏ`. The proton-radius puzzle/anomalies concern proton charge radius and QED/nuclear-size corrections, not evidence for a different `ℏ`; reduced mass differences are standard and taken into account. If `ℏ` were different for muons, muonic-hydrogen Lamb-shift/fine-structure predictions would shift; the agreement with QED using universal constants constrains that. The paper's vague "anomalies remain" is outdated/speculative and does not support the proposal.
- **"Exact match with ℏ"**: no independent derivation of `ℏ` or its numerical value; matching is by construction. App. C's own preceding conclusion says there is no theory explaining χ's origin; "exact match" is a calibration statement, not a prediction.
- **Public C-18/C-19.** The paper proposes an unknown nonlocal medium, not a constant-elasticity/density medium with one speed `c`; it never derives the Dirac equation or aether-like mesh model (spin/Dirac explicitly outside scope, pp. 5, 89). These public claims are not in the artifact.

**Correction / next check:** State clearly that `χ=ℏ` is an empirical calibration for the electron; do not claim universality or species-dependent `ℏ` without derivation. Correct the history of `h` measurements; remove "angular soliton flux" or define/cite it. If muonic hydrogen is discussed, present the actual QED/proton-radius status and the constraints on lepton universality; do not use it to suggest varying `ℏ`. Reconcile §7, §12 and App. C; align C-18/C-19 with the paper's scope.

---

#### F-21 [High] Public claim record overstates/contradicts the artifact and is not consistently corrected

**Location:** `sources/cirnosad-claims.md`, C-01–C-22; paper App. C pp. 93–98; §§1–5, 12; §§10–11.

**Evidence (public claim vs artifact):**
- `[OBSERVED]` C-01 (2025-12-17): "History is made: Fine structure mystery solved?... My model may have solved an outstanding question in physics: the origin of the fine structure constant. I found a robust source and it works even with some tuning within -3% to 7% over a massive range of non-linear fields." vs App. C p. 97: "The toy ring electron theory must be rejected as physically impossible on geometric grounds"; p. 93 "there isn't really any theory out there that explains the origin of χ"; p. 97 "The favored candidate... here there is no charge and really no physics either."
- `[OBSERVED]` C-02 (2025-12-21): `1 = 8π α(ln(8/α) − 1.615)`; this is exactly Eq. (254) with `β = κ = 1`, `γ = 2`, `δ = 1.615` (after setting `m_pred/m=1` and solving; my root `1/α≈134.95`, not 137.036). C-03 claims `α` changes only `−3% to +7%` for `α_core 1.5–2`; my root scan gives `1/α` 138.49→122.92 (`−1%/+11.5%` relative to 1/137, not `−3/+7`; and the paper calls sensitivity "minute"). C-05 "will be in chapter 11" — no such chapter 11 derivation; it became App. C and was rejected. C-06 "free variable... 2pi factor... appendix"; C-07 "two really stupid errors"; C-08 "zero new physics"; C-09 `8/e^7` 0.03% and "can't explain... admit defeat"; C-10 "The 7? I have no idea... maybe coincidence."
- `[OBSERVED]` C-12/C-13/C-14/C-15: public launch "unique low-energy limit"; "I have proven it"; "I disprove this directly in the paper, by deriving it without 'non-classical' postulation"; "I prove that it is a required relation for an electron, without postulation simply a process of elimination." vs §3.6/§5 p. 16 ("elimination... with certainty proves impossible"), App. A (no derivation of all quantum optics; PCSFT not valid), §12 (spin omitted; hidden premises).
- `[OBSERVED]` C-16: "Poincaré derived electromagnetism from conservation laws and Lorentz invariance" vs §12 p. 88 (unsupported; F-10/F-16). C-17: "independently came up with some of the things David Hestenes put together. Him and Oliver Consa..." — Hestenes is not cited in the paper; Consa is cited; prior-art comparison absent. C-18: medium under constant elasticity/density has one speed c — not derived; paper's medium is unknown/nonlocal. C-19: Dirac equation from an aether-like mesh model — not in paper; spin/Dirac explicitly out of scope (pp. 5, 89).
- `[OBSERVED]` C-04: "All LLMs I've ran it through agree with the math..." — not independent validation. C-11/C-20: rhetorical/conspiracy framing; not a technical argument, not evaluated here.

**Analysis:**
The public record contains walk-backs (C-06, C-07, C-09, and App. C's rejection) mixed with unchanged/stronger headlines (C-01 root still live with `UPDATE:` prefix; C-12–C-15 stronger claims in Jan 2026). The artifact does not support "fine structure mystery solved," "zero new physics," "disproved photons" as a derivation, "Poincaré derived electromagnetism," or "Dirac from aether-like mesh." C-02/C-03 reproduce a fitted toy equation; the robustness claim is numerically wrong. This is not a minor communication issue: the evidence register treats public claims as part of the same artifact/claim complex, and the mismatch affects credibility and citation integrity. A reader who encounters C-01/C-12 without App. C or the paper's caveats would receive a materially different conclusion from the artifact.

**Correction / next check:** Issue a clear public correction/erratum: withdraw "fine structure solved" and "zero new physics" headlines, state App. C's rejection and the explicit assumptions; link C-02/C-03 to the toy-model parameters and corrected sensitivity; state that spin/Dirac are not derived; remove "Poincaré derived Maxwell" and "Dirac from aether mesh" claims; cite Hestenes/prior art; treat C-04 (LLM agreement) as anecdote, not validation. Ensure any future public summary matches the paper's scoped results.

---

### 3.3 Medium findings

#### F-22 [Medium] §1–2 background history contains several material errors/internal inconsistencies that affect the novelty narrative

**Location:** §1 p. 5; §2 pp. 5–8; cross-refs §11.4.2–11.4.3 pp. 70–71.

**Evidence:**
- `[OBSERVED]` §2 p. 6: "Bohr's insight was elegant — a standing wave condition requiring single-valued phase around any closed orbit." `[INFERENCE]` Bohr's 1913 model quantized angular momentum via the correspondence principle; de Broglie (1924) introduced matter standing waves; the standing-wave condition is not Bohr's 1913 argument.
- `[OBSERVED]` §2 p. 6: "Working with Born, Heisenberg responded... Born applied the framework, together with the SO(4) symmetry of the hydrogen atom (encoding the conserved Runge–Lenz vector), to derive the full hydrogen spectrum." vs §11.4.2 p. 70: "Wolfgang Pauli successfully analyzed the entire hydrogen atom with matrix mechanics by exploiting its hidden SO(4) symmetry." `[INFERENCE]` Pauli (1926) solved hydrogen; Born/Heisenberg/Jordan developed matrix mechanics; the §2 attribution to Born is wrong and internally inconsistent.
- `[OBSERVED]` §2 p. 6: "The partial differential equation... could not account for spin, discovered by Stern and Gerlach years earlier." `[INFERENCE]` Stern–Gerlach (1922) demonstrated magnetic-moment quantization; electron spin was proposed in 1925 (Uhlenbeck–Goudsmit); SG is not "discovery of spin."
- `[OBSERVED]` §2 p. 6: "One week later, Schrödinger reported exactly such a [wave] equation" vs §11.4.3 p. 70: "Schrödinger went off for just a few weeks, and returned..." (internal timing inconsistency; historical accounts vary).
- `[OBSERVED]` §2 p. 5: "Unknown to most, Voigt had anticipated the null result months earlier, preparing what are now called the Lorentz transformations." `[INFERENCE]` Voigt's 1887 transformation is not the full Lorentz transformation; "anticipated the null result" is loose; no citation.
- `[OBSERVED]` §2 p. 5: "Rutherford subsequently discovered the proton and, in the same year, hypothesized the neutron." `[INFERENCE]` proton discovery 1919 (published), neutron hypothesis 1920; "same year" imprecise.
- `[OBSERVED]` §2 p. 6: "the blackbody radiation puzzle prompted two successful approaches... Both embedded the same core idea: the energy of modes scales linearly with frequency. The ansatz of Planck: E = hf = ℏω" vs §11.1 p. 60: "The 'quanta' idea came later, because of Einstein, who decided to postulate that the quantization was happening to the field itself." Planck's 1900 derivation quantized material resonator energies (`E = n hν`), not field modes; the §2 wording blurs this and the §11.1 rewrite is a historical reinterpretation, not standard history.
- `[OBSERVED]` §2 p. 7: "the 1927 Solvay conference... effectively expelled ontology from physics through the Copenhagen interpretation. This coup caused the present interpretive morass..." — highly polemical; "Copenhagen interpretation" is a later label; "expelled ontology" is a philosophical characterization, not a historical consensus.
- `[OBSERVED]` §1 p. 5: "Solitons pass through each other unchanged..." (also F-09); historical/technical overstatement.

**Analysis:**
Several of these (Bohr's "insight," Born vs Pauli, Stern–Gerlach/spin, Planck's quantization) are load-bearing for the paper's narrative that the "true" wave/ontology story was suppressed and that the author is recovering it. The internal Born/Pauli and "one week/few weeks" inconsistencies show insufficient checking. These do not by themselves refute the mathematical derivation, but they reduce historical reliability and should be corrected before any claim of historical synthesis.

**Correction / next check:** Correct attributions and dates; cite Bohr (1913), de Broglie (1924), Born–Heisenberg–Jordan (1925), Pauli (1926), Stern–Gerlach (1922), Uhlenbeck–Goudsmit (1925), Planck (1900), Einstein (1905/1907), Voigt (1887), Rutherford (1919/1920). Separate historical narrative from technical argument. Tone down "coup"/"expelled ontology" to a defensible claim about the Copenhagen interpretation's dominance. Reconcile the "one week"/"few weeks" timeline.

---

### 3.4 Low findings

#### F-23 [Low] Missing/unclear citations, notation, and minor textual defects

**Location:** §1 p. 5; §2 p. 5; §3.4 p. 11; §5 p. 19; §5.2 p. 17; §11.7.7 p. 85; reference list pp. 100–104.

**Evidence:**
- `[OBSERVED]` Finkelstein–Rubinstein is invoked (§1 p. 5) but absent from the reference list; Schrödinger's 1927 "Über den Comptoneffekt" is invoked (§12 p. 89; §11.7.7 context) but no such reference appears in [55]–[61]; Hestenes is invoked only in public C-17, not the paper; Voigt, Helmholtz's charge-quantization claim, and Parson's magneton are invoked without bibliographic citations (`[OBSERVED]` refs list).
- `[OBSERVED]` §5.2 p. 17: "A fundamental solitons..." grammar; §1 p. 5: "the essential ingredient already exist"; §12 p. 88: "The two are mutually entailing—yet both were impossible in reality" (unclear referent); §3.4 p. 12: "a single electron could solve all of humanity's energy problems!" (rhetorical, not argument).
- `[OBSERVED]` Frequency notation: §11.7.7 p. 85 says "For convenience, Hertz is used rather than radial frequency" and Table 2 lists `f₀ = 123.559 EHz`; §7 defines `ω₀` (rad/s) and Eq. (238) writes `ω₀ = 2πc/λ_C`; the paper often writes `f₀`/`ω₀` interchangeably. This is mostly convention, but it makes "rest frequency" comparisons ambiguous by `2π`.
- `[OBSERVED]` p. 53 writes `g₁ = 2q/ℏ`, p. 56 writes `g₁ = 2q/χ`; consistent only after `χ = ℏ`; the dependence should be stated.
- `[OBSERVED]` App. C p. 94: "This value is considered a constant in most domains, but in high-energy physics, variability is assumed." `[INFERENCE]` This conflates the running coupling in renormalization with an arbitrary modeling choice; at low energy `α` is a measured constant, at high energy it runs by RG. Clarify.
- `[OBSERVED]` App. C p. 95 Eq. (240) assumes a thin shell (field zero inside radius `a`); a uniform solid-sphere self-energy differs by a factor (3/5 vs 1/2-type); the text calls it a "rigid particle model" without stating shell vs solid. The standard classical electron radius convention is shell-based; state it.

**Analysis:** These are fixable presentation/citation defects; they become important only where they obscure the derivation or priority claims (e.g., Finkelstein–Rubinstein, Schrödinger 1927, `f₀/ω₀`, `ℏ/χ`).

**Correction / next check:** Add missing references; define `f` vs `ω` at first use and keep one convention; state `g₁ = 2q/ℏ` only after `χ=ℏ`; state the shell assumption in Eq. (240); correct the RG sentence; copy-edit grammar and clarify "mutually entailing."

---

## 4. Coverage matrix for required subsections

| Required subsection | Finding(s) | Status |
|---|---|---|
| §1 Introduction | F-01, F-03, F-10, F-22 | Covered |
| §2 Background / history | F-04, F-07, F-08, F-22 | Covered |
| §3.1 Electron structure by elimination | F-05 | Covered |
| §3.2 Point-like particle | F-05 | Covered |
| §3.3 Rigid extended body | F-06 | Covered |
| §3.4 The End of Matter | F-07, F-08 | Covered; external Poincaré verification |
| §3.5 Soliton | F-08, F-09 | Covered |
| §3.6 Concluding process of elimination | F-01 | Covered |
| §4 Constraining the soliton solution | F-02, F-09 | Covered |
| §5.1 Categories of solitons | F-11 | Covered |
| §5.2 Fundamental vs breather | F-12 | Covered |
| §5.3 Nonlinear plausibility | F-13 | Covered; Euler–Heisenberg caveat |
| §5.4 Conservation of vorticity | F-14 | Covered |
| §5.5 Experimental verification | F-15 | Covered; Table 1 check |
| §12 Conclusion | F-01, F-02, F-03, F-16, F-17 | Covered |
| Appendix A (photons/antibunching) | F-18 | Covered |
| Appendix B (Bell/nonlocality) | F-04 | Covered |
| Appendix C (χ/α; ring model; universality) | F-19, F-20 | Covered; numerical checks |
| Public claims C-01–C-22 | F-10, F-15, F-19, F-20, F-21 | Covered (C-11/C-20 rhetorical, not technical) |
| Cross-checks §§7–11 | F-03, F-10, F-15, F-16, F-17, F-18 | Covered selectively; not a full re-derivation of §§10–11 |

---

## 5. Numerical and symbolic checks performed

All items below are `[DERIVED]` unless stated; calculations were run in standalone Python against the paper's equations and the supplied numerical values.

| Check | Paper claim | Result |
|---|---|---|
| Appendix C Eq. (240)–(241) | `U_em = e²/(8πε₀a)` from `½ε₀∫E²d³x` | Correct for a thin shell (field zero inside `a`); integration yields `e²/(8πε₀a)`. For a uniform solid sphere the result differs; shell assumption unstated. |
| Appendix C Eq. (242)–(243) | `E=mc²=2U_em`; `r_e = e²/(4πε₀mc²)` | Algebra correct given the factor-2 Poincaré-stress assumption. |
| Appendix C Eq. (245) | `α = r_e/λ̄_C = e²/(4πε₀ℏc) = 0.0072973525643(11)` | Numerically consistent: `r_e/λ̄_C ≈ 0.00729735257`; value matches CODATA-scale α. |
| Appendix C Eq. (254) | `m_pred/m = (2πα γ²/β)[ln(8/(κα)) − δ]` | Algebraically consistent with substitutions `I=γec/R`, `R=βλ̄_C`, `a=καR`. |
| Appendix C Eq. (255) | `m_pred/m = 98.75%` for β=κ=1, γ=2, δ=1.615, α≈1/137.036 | Check: `0.98756` (`98.756%`); arithmetic correct, but parameters are tuned; see F-19. |
| Appendix C Eq. (256) | `1/α = −(2πγ²/β)W₋₁(−βκe^δ/(16πγ²))` | Algebra consistent. For γ=2: argument `≈ −0.0250`; root `1/α ≈ 134.95` vs 137.036 (~1.5% low). δ=1.5→138.49; δ=2.0→122.92; not "minute." For γ=1/(2π): arg ≈ −3.95, outside `[−1/e,0)`; no real root. |
| Table 1 / Eq. (237) | mean `123.7 ± 3.9 EHz` | Row values reproduce: 122.15, 128.24, 120.79; mean 123.73; sample std 3.97. `±3.9` is scatter of three selected rows, not propagated measurement error. |
| Table 2 | `f₀ = 123.559 EHz` | `m_ec²/h = 123.559 EHz`; correct. Note `f₀` vs `ω₀` notation (F-23). |
| Compton Eq. (232) | `1/ω' − 1/ω = (1/ω₀)(1 − cosθ)` | Algebra correct from Eqs. (225)–(231) given `ω = ω₀ + ω_γ − ω'_γ` (which is an energy/frequency conservation assumption). |
| Appendix C Eq. (4) Euler–Heisenberg | `ε₀F + (αε₀/90πE_c²)(4F²+7G²)+...` | Dimensionally consistent with the standard one-loop `4F²+7G²` structure in stated conventions; no coefficient error found. Expansion valid only for `E,B ≪ E_c` (F-13). |
| Appendix C Eq. (5) | `eE_cλ̄_c = m_ec²` | Correct identity/numerically consistent with `E_c = m²c³/(eℏ)`. |
| Public C-09 | `8/e⁷ ≈ α` to 0.03% | `8/e⁷ = 0.00729506`; relative to `α = 0.00729735`: −0.031%. Numerical coincidence; no derivation in paper. |
| Public C-03 | α within `−3%/+7%` for δ 1.5–2 | Root scan gives `1/α` 138.49→122.92; relative to `1/137.036`, α ≈ −1.0%/+11.5%; does not match −3%/+7% under Eq. (256). |
| Electron lifetime / mass drift | ">10²⁸ yr" and "1 part in 10¹⁸" | Borexino arXiv:1509.01223: `τ > 6.6×10²⁸ yr` for `e→ν+γ` (supports >10²⁸); Huntemann arXiv:1407.4408: `(1/μ)dμ/dt = −0.5(1.6)×10⁻¹⁶/yr` for `m_p/m_e`—not "1 part in 10¹⁸" and not an electron-mass-only constraint. |

**External bibliographic checks:**
- Poincaré, *The End of Matter* (1906), English translation, Wikisource (`https://en.wikisource.org/wiki/Translation:The_End_of_Matter`, accessed 2026-12-24): confirms the quotes and the essay's explicit tentative/disclaimer context (F-07).
- Schrödinger, "Über den Comptoneffekt," *Annalen der Physik* 387(2):257–264 (1927), DOI `10.1002/andp.19273870210`: exists; bibliographic record confirms the 1927 Compton paper (F-15).
- Borexino Collaboration, arXiv:1509.01223; Huntemann et al., arXiv:1407.4408: abstracts checked as above.
- Gauged Q-balls: e.g., Phys. Rev. D 39, 1665 (1989); arXiv:1311.0325; Skyrme term obligation for Hopfions: e.g., arXiv:0911.3673. These support F-11's statement that Q-balls/gauged Q-balls and higher-derivative Skyrme stabilization are live alternatives/requirements, not eliminated by the paper's assertions.

---

## 6. Coverage gaps, confidence, and limits

**Confidence:**
- **High** on the central verdict and on the logical/textual findings (F-01–F-04, F-05–F-09, F-11–F-17, F-18–F-21) because they rest on direct quotations, explicit internal contradictions, or reproduced algebra.
- **High** on the numerical checks in §5 (reproduced independently); moderate on historical details not directly verified from primary sources (marked `[INFERENCE]` or `[UNVERIFIED]`).
- **Low** on whether a viable Lorentz-invariant nonlocal soliton model could be constructed in the future; the audit does not show it impossible—it shows it is not constructed, specified, or proven stable in this paper.
- The Euler–Heisenberg coefficient check was a dimensional/structural check against the stated invariants, not a full independent derivation of the one-loop effective action; the paper's own caveat about the untested Schwinger regime is noted (F-13).

**Unverified / gaps:**
- Full X timeline is login-walled; public claim evidence is the supplied partial capture/mirror (C-01–C-22), treated as evidence of what was publicly claimed, not independent truth.
- Several cited works were not read in full (Skyrme [16], Ranada–Trueba [17], Consa [28,29], PCSFT/stochastic optics [76–78], Roberts–Grant [82], and some historical references). Where a finding depends on a cited work's content, it is marked `[INFERENCE]` or limited to what the paper itself says.
- No peer review, replication, or independent expert evaluation of the paper was located in the supplied record; absence of such evidence is not proof of incorrectness, but it bounds external validation.
- No full re-derivation of §§10–11 was performed; only the cross-checked equations and claims bearing on the assigned sections. The paper's own admission that the dimension-4 search is "heuristic" and that the nonlocal force is unknown is sufficient for the conclusions drawn here.
- The historical claim about Poincaré's 1905/1908 texts was spot-checked through the English translation of *The End of Matter*; other Poincaré quotes in §3.4 were not independently paginated.
- The "1 part in 10¹⁸" mass-constancy statement could not be matched to [32] or [33] as stated; [33] constrains `d(m_p/m_e)/dt` at the `10⁻¹⁶/yr` level. `[UNVERIFIED]` for any other source supporting `10⁻¹⁸`.

---

## 7. One-paragraph answer to the assignment question

**Does the process of elimination actually eliminate point/rigid/other options?** No. It eliminates idealized classical point charges and uniform rigid bodies only by relying on contested classical pathologies, a category error about QFT pointlike fields and spin, and an unargued "interpretation-free" criterion; it does not eliminate QFT field quanta, LQG, string/brane ontologies, Q-balls, gauged Q-balls, dark solitons, Skyrmions, or higher-dimensional possibilities, and the paper itself admits that certainty is impossible (§5, p. 16) and that other topologies remain unidentified (§5.1, p. 17). **Does the soliton selection/exclusion hold up?** No: the single-frequency/breather exclusion assumes radiation where symmetric dark modes are possible, misstates experimental bounds, and contradicts its own exclusion of negative-energy/Zitterbewegung states; the vorticity–frequency inference is a non sequitur; the Euler–Heisenberg discussion extrapolates beyond validity; the superfluid/Lorentz analogy is wrong; and the Hopfions invoked are diffractive Maxwell knots or require an unproven nonlocal stabilization. **Is the history reliable?** Substantially not in the load-bearing places: Poincaré's *La fin de la matière* is made to sound far more absolute than it is; the Bohr/standing-wave, Born/Pauli, Stern–Gerlach/spin, Planck, Kelvin/Maxwell and Skyrme/QCD accounts contain errors or internal inconsistencies; and the "Poincaré proved Maxwell from conservation + Lorentz invariance" claim is unsupported. **Do the conclusion and appendices deliver "no postulates/no new physics"?** No: the model adds an unspecified nonlocal nonlinear restoring force, a never-constructed soliton, a single-frequency clock, a complex representation chosen for convenience, a heuristic dimension-4 cutoff with three free dimension-6 parameters, and experimentally fitted `χ=ℏ`, `g₁`, and `κ`; the Born rule and measurement are not derived; Appendix A's antibunching mathematics is wrong; Appendix B's dismissal of Bell's theorem is a category error; and Appendix C's ring-model rejection is circular/overparameterized, with a false sensitivity claim and unresolved α origin. **Bottom line:** a conditional classical-soliton kinematic model is sketched, but the artifact does not establish its central foundational or ontological claims. `[OBSERVED]`/`[DERIVED]`/`[INFERENCE]` as marked throughout.
