# Relativistic Soliton Mechanics + @cirnosad: Itemized Red-Team Audit

**Audit ID:** `audit-korobochka-2026-12-24`  
**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record [`18109461`](https://zenodo.org/records/18109461), DOI [`10.5281/zenodo.18109461`](https://doi.org/10.5281/zenodo.18109461), 104 PDF pages; companion claims by X [`@cirnosad`](https://x.com/cirnosad) and its Bluesky mirror [`@cirnosad.bsky.social`](https://bsky.app/profile/cirnosad.bsky.social).  
**Audit date:** 2026-12-24. **Classification:** defensive audit; artifact-level; no person-level intent or protected-trait inference.  
**Overall verdict:** **NO-GO** on treating the paper as an established derivation of quantum mechanics, the electron soliton, or the fine-structure constant; **NO-GO** on amplifying the public “fine structure mystery solved” or “proven / no postulates” claims. Critical findings are both mathematical and structural, and several are independent of any interpretive disagreement.

**Evidence labels:** `[OBSERVED]` directly seen/quoted in the artifact or a captured source; `[DERIVED]` independent calculation or logic; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` not accessible/confirmed.  
**Companion reports:** [`00-foundations-ontology.md`](audits/00-foundations-ontology.md), [`01-kinematics-wavefunction.md`](audits/01-kinematics-wavefunction.md), [`02-lagrangian-qm.md`](audits/02-lagrangian-qm.md), [`03-experimental-claims.md`](audits/03-experimental-claims.md), [`04-citation-integrity.md`](audits/04-citation-integrity.md), [`05-cirnosad-technical-claims.md`](audits/05-cirnosad-technical-claims.md), [`06-red-team-cogsec.md`](audits/06-red-team-cogsec.md), [`07-literature-replication.md`](audits/07-literature-replication.md), [`08-adversarial-narrative.md`](audits/08-adversarial-narrative.md). Numerical reproduction: [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py).

**Third-wave validation:** audits 25–30 independently revalidated the load-bearing findings and normalized the active register to **Critical / Major / Medium / Minor**; see [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) and [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md). The NO-GO verdict is unchanged.

**Fourth-wave final validation (Wave 4):** audits 31–35 and 37 (no audit 36) independently revalidated all **16 Critical rows (16 Validated)** and all **78 Major rows (70 Validated / 5 Partially validated / 3 Duplicate)**, added **24 new findings (0 Critical, 1 Major, 7 Medium, 16 Minor)**, moved `D-07` to **Medium**, and confirmed the **NO-GO** verdict unchanged. See [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md) and [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) (updated normalized total: **347 active rows — 16 Critical / 78 Major / 134 Medium / 119 Minor**).

**Fifth-wave deep audit (Wave 5):** audits 38–40 archived eight missing X captures, reopened primary documents, added deep equation checks (`checks/verify_wave5_deep.py`), screened 158 residual mirror clusters, and recorded **3 new findings (0 Critical, 0 Major, 1 Medium, 2 Minor)**. No new equation/model defect. See [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md) (updated normalized total: **350 active rows — 16 Critical / 78 Major / 135 Medium / 121 Minor**).

**Sixth-wave exhaustive residual audit (Wave 6):** audits 41–42 screened all 4,199 rows and 242 technical clusters, OCRed 66 paper-adjacent images, resolved `[21]` and `[77]`, and recorded **4 new findings (0 Critical, 0 Major, 3 Medium, 1 Minor)**. No new Critical/Major or equation/model defect. See [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md) (updated normalized total: **354 active rows — 16 Critical / 78 Major / 138 Medium / 122 Minor**).

---

## 0. Bottom line

| Question | Verdict | Basis |
|---|---|---|
| Is the paper an established derivation of QM/Planck/de Broglie/KG from classical nonlinear electromagnetism? | **NO-GO** | No soliton constructed; unspecified nonlocal kernel; `χ` defined then fitted to `ℏ`; Klein–Gordon Lagrangian reverse-engineered; “unique/most general” contradicts the paper’s own dim-6 parameters and heuristic cutoff; exact sign errors in core equations. |
| Does the paper derive the fine-structure constant or show the electron ring model works? | **NO-GO** | Appendix C itself says “The toy ring electron theory must be rejected as physically impossible on geometric grounds” (p. 97). The public formula at `α_core = 1.615` gives `1/α = 134.946` (+1.55% vs CODATA), not 1.2%; the claimed sensitivity range is also wrong. |
| Is the paper a reliable source for its cited literature? | **NO-GO without line-by-line re-verification** | Citation integrity LOW–MODERATE (D): 67 refs bibliographically sound, 11 minor defects (including `[7]` Bohm, real but year corrected 1955→1951), 2 material mismatches, 2 no-matching-record entries; 82/82 claim-level coverage in `audits/15`; several load-bearing sources contradict or materially fail to support the claim (Pippard 1953 directly contradicts the London match; Soffer–Weinstein is about nonlinear KG resonance, not Rabi oscillations; Planck 1901 already contains energy elements and h). |
| Does the paper satisfy its own ontology/experiment program? | **NO** | Spin/gravity used to eliminate rivals but omitted from the model; process of elimination non-exhaustive and contradicted by the paper; Bell/nonlocality asserted not formalized; Appendix A antibunching argument mathematically wrong; electron-soliton bounds and no-go results unaddressed. |
| Is any part usable? | **Conditional** | The spinless dispersion/phase-kinematics discussion is a standard conditional reconstruction; the self-energy algebra and Table 1/2 arithmetic mostly reproduce; Appendix C’s rejection of its own toy model is the correct scope statement. Do not present any of it as a validated derivation or new physics prediction. |
| Share for critical study? | **GO-WITH-CONDITIONS** | Only with pinned caveats: unrefereed preprint, no soliton, χ fitted, spin/gravity/Dirac excluded, Appendix C rejects the ring model, and the public α claim is withdrawn. |
| Confidence | **High** on document/internal contradictions, arithmetic, sign errors, citation contradictions, public-claim mismatches; **Medium** on the viability of a future nonlocal soliton completion (none is specified); **Low** on intent (not assessed). | Analyst judgment; no person-level inference intended. |

---

## 1. Scope, method, and capture limits

### 1.1 What was reviewed

- Full 104-page draft PDF, including §§1–12, Appendices A–C, and all 82 references (pp. 100–104); separate deep audits covered §§1–5/12/appendices, §§6–9, §10/§11.2, §11/appendices, and all 82 citations.
- Public claim record: direct FxTwitter capture of X root status `2001336739877830780` (fine-structure claim, created 17 Dec 2025 17:00:36 UTC); captured profile; 4,199-post Bluesky mirror feed; curated claim register [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md). Mirror profile says it mirrors `cirnosad`'s posts/threads “Reposted with permission”; it is a third-party republication, not independent corroboration.
- Independent literature/replication checks and numerical reproductions.

### 1.2 CogSecSkills methods applied

1. `critical_review.red_team_review` — artifact map, adversary profiles, logical/operational/technical/informational/reputational probes, exploitability×impact vulnerability catalog, compounding chains, adversarial narrative, go/no-go.
2. `critical_review.claim_evidence_audit` — claim-to-evidence bindings, severity-rated overclaims, corrections.
3. `critical_review.citation_integrity_review` — all 82 references and 42 load-bearing claim comparisons.
4. `cognitive_security.source_credibility_evaluation` — separate source-reliability letter (Admiralty) from specific-claim credibility number, with usage bounds.
5. Defensive indicator checks for cognitive-bias/manipulation patterns (LLM-agreement-as-evidence, retraction lag, conspiracy framing, numerology), strictly artifact-level.

### 1.3 Capture and provenance limits

- The Zenodo PDF matches the Zenodo metadata MD5 (`83816c73a6d4a33c58db719926e247f1`; SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`). Metadata license is null.
- Full X timeline is login-walled; X edit history, deleted replies, and the removed equation image are unavailable. The current X root carries an `UPDATE:` prefix; the mirror preserves an earlier root marked `[OUTDATED]` (21 Dec 2025 06:47 UTC) and later walk-backs. Claims below distinguish direct X capture from mirror evidence and do not infer edit times.
- No peer-reviewed publication, independent replication, author code/data, soliton numerical solution, or peer-reviewed citation was located. Zenodo reports **15,091 downloads / 20,545 views** (11,662 unique downloads / 17,790 unique views) as of 2026-12-24; these are reach metrics, not validation. OpenAlex records two citations; the verified one is a non-peer-reviewed Zenodo preprint that misstates the title and result (see §6).
- No inference is made about private identity, protected traits, location, or mental state. “Korobochka” is a pseudonym; the paper’s footnote attributes the work to `@cirnosad`.

---

## 2. Ten decisive findings

### 2.1 No soliton is constructed; the load-bearing nonlocal force is unspecified

**Evidence:** p. 89: “a soliton solution was never actually produced. Fair, but unreasonable.” The “nonlocal nonlinear Lorentz-invariant restorative force” is “described but not prescribed” (p. 89); §10.3.2 p. 43 says “the true ontic Lagrangian must be nonlocal”; §11.7.8 p. 86 n. 64 calls the interaction “Possibly non-causal at least at the length scale of the electron”; §8.1 p. 29 n. 17 says “causality goes unpostulated.”  
**Why fatal:** every derivation depends on the existence, stability, charge, mass, and single-frequency clock of an object never defined by an equation or solution. The result is unfalsifiable as presented: anomalies can be absorbed by the unspecified kernel. Derrick/Hobart/Coleman-type no-go results exclude simple local static solitons; the nonlocal evasion is an open literature question (Buoninfante et al. 2022 explicitly leave it “for a future work”), not an established theorem.  
**Severity:** Critical. **Detailed:** 00 F-01/F-03/F-17, 01 F-02/F-16, 02 F-01, 07 L-02/L-03.

### 2.2 `χ = ℏ` is calibrated, not derived; Planck/de Broglie are a kinematic ratio

**Evidence:** Eq. (14) p. 23 defines `χ ≡ E0/ω0`; Eqs. (21)–(31) pp. 24–25 obtain `E = χω`, `p = χk` by dividing boosted energy/frequency; p. 25 admits the derivation applies to one soliton species and `χ = ℏ` is not derived; p. 26 says “χ matched to ℏ in the final step”; p. 53 says “χ = ℏ and g1 = 2q/ℏ are determined experimentally”; Eq. (167) p. 60 sets `χ = h/2π = ℏ` from blackbody; p. 71 says fixing `χ=ℏ` from experiments determines `g1`.  
**Why fatal:** for any single-frequency relativistic wave, `E/ω = E0/ω0` is an identity. It is a useful classical phase-harmony relation but not a derivation of Planck’s constant, quantization, or universality. The paper itself concedes the single-species limitation (p. 25) while public claims say “all QM falls out.”  
**Severity:** Critical. **Detailed:** 01 F-01/F-20, 04 §6, 05 F1/F6, 07 L-02/L-12.

### 2.3 “Most general/unique Lagrangian” is contradicted by the paper and by exact sign errors

**Evidence:** §10.2 constructs `Le` by reverse-engineering it from an already-written Klein–Gordon equation (p. 41: “what Lagrangian would produce such dynamics?”); nonlinear terms are excluded (pp. 42–43); p. 44 admits the dimension cutoff is “mainly heuristic”; p. 51 says uniqueness “must continue to dimension ∞”; p. 52 admits dimension-6 has **3 new independent parameters**; gauge-invariant dimension-6 bilinear operators such as `F²|ψ|²` are omitted. Exact sign defects: Eq. (147) p. 55 prints `-(ω0 − g1φ/2)²` where expansion gives `-(ω0 + g1φ/2)²`, reversing the potential sign relative to the paper’s own KG/charge convention; Eq. (100)/(168)/(190) have the wrong sign for the covariant `A²` term relative to variation of the stated Lagrangian and the spatial equations (179)/(191); the Noether-current Eq. (112) and compatibility Eq. (114) have compensating sign errors, so the final `g2 = g1²/4` survives only by cancellation.  
**Why fatal:** the claimed uniqueness and “no minimal-coupling ansatz” are not established; KG is an input; London is standard charged-scalar EFT with measured inputs; algebra errors remain in the printed derivation.  
**Severity:** Critical/High. **Detailed:** 02 F-01–F-07/F-10–F-12.

### 2.4 “No postulates / no new physics” is false as stated

**Evidence:** at least 15 assumptions/fitted inputs are used: realism + “interpretation-free” criterion (pp. 13, 88); Lorentz invariance; `E²=p²c²+m²c⁴`; `χ≡E0/ω0`; `χ=ℏ`, `g1=2q/ℏ`, `κ` fitted from experiment (pp. 53, 58, 65, 71); single-frequency clock (pp. 17–19); charge/energy conservation (p. 88); `ψ=√ρe^{iθ}` and phase coherence (pp. 29–31); U(1)/gauge invariance; dimension-4 local bilinear cutoff with 3 dim-6 parameters (pp. 43–52); nonlocal nonlinear force (pp. 43, 86, 89); unconstructed soliton (p. 89); Born rule delegated to Bohmian mechanics (p. 4); charge quantization (p. 88); causality unpostulated (p. 29 n. 17). The conclusion itself says “no new results have been derived, just a restructuring” (pp. 89–90).  
**Why fatal:** “no postulates”/“zero new physics” cannot coexist with these admissions; the paper’s own “single postulate” parsimony claim (p. 87) is a relabeling.  
**Severity:** Critical. **Detailed:** 00 F-03, 01 F-01/F-02, 02 F-08/F-09, 05 F6.

### 2.5 The public fine-structure claim is contradicted by the paper and numerically wrong

**Evidence (public):** X root (17 Dec 2025): “History is made: Fine structure mystery solved? … My model may have solved … the origin of the fine structure constant … robust … −3% to 7%”; mirror C-02: `1 = 8π α (ln(8/α) − 1.615)` “within 1.2%”; C-03: “alpha_core from 1.5–2 … only changed between −3% to +7%”; C-09/C-10: `8/e^7` “accurate to 0.03%”; “The 7? I have no idea. Maybe it's just a coincidence”; later C-06/C-07: “may have to revise,” “two really stupid errors,” “admit defeat.”  
**Evidence (paper/calculation):** Appendix C pp. 96–97 derives Eq. (254) `mpred/m = (2παγ²/β)[ln(8/(κα)) − δ]`; β=κ=1, γ=2, δ=1.615 gives 98.756% (paper 98.75%); paper then calls γ=2 “impossible” because ring geometry requires γ=1/(2π), and states “The toy ring electron theory must be rejected as physically impossible on geometric grounds.” The public implicit equation has α on both sides and the logarithm’s α comes from assuming `a = r_e = αλ̄C` (`R/a = 1/α`). Solving the stated equation at δ=1.615 gives **α = 0.007410396 (1/α = 134.946), +1.549% vs CODATA**, not 1.2%; varying δ 1.5→2 gives **−1.048% to +11.480%**, not −3% to +7%. `8/e^7 = 0.0072950557` is −0.0315% vs CODATA (2.30 ppm absolute), not in the paper, and its integer 7 is unexplained. With physical γ=1/(2π), the Lambert-W argument is ≈ −3.95, outside the domain [−1/e,0), so no real α solution exists in that model family.  
**Severity:** Critical public claim / High numerical. **Detailed:** 05 F1–F3, 06 V-01/V-11/V-13, 03 F-10.

### 2.6 Inputs to the wavefunction and experimental claims are invalid or circular

**Evidence:**
- `ψ=√ρe^{iθ}` with `ρ=T00/∫T00` is a constructed coarse-grained ansatz (p. 29 Eq. 33; p. 30 Eq. 37), not derived from a soliton; no field equation for the interior exists. The claim that `ψ,ψ*`, `ρ`, `θ` are Lorentz-invariants (p. 31) is false: `T00` is a tensor component, not a scalar, and the profile contracts/transforms.
- The charge density `ρq=q T00/∫T00` conflicts with the exact Coulomb-flux condition at `λ̄C` (p. 20 Eq. 6): a Coulomb tail beyond `λ̄C` carries ≈ `e²/(8πε0λ̄C) ≈ 1.864 keV` (0.365% of `m_ec²`), so the normalized density assigns a nonzero charge fraction outside `λ̄C`.
- The stress-energy/Poynting equations (p. 21) use linear Maxwell formulas although the model requires a nonlinear/nonlocal EM theory; the rest-frame transverse wavevector `(ω0/c,0,ky,kz)` (p. 24) is incompatible with the dispersion `ω²=c²k²+ω0²` (p. 33) unless local and aggregate wavevectors are explicitly distinguished; coarse-graining `P=χK` is asserted (p. 25).
- The phase/Fourier convention is inconsistent (`θ=ω0t−k·x`, `ψ=√ρe^{iθ}` vs Fourier `e^{i(kx−ωt)}` used to obtain Eq. 62; §11.7 later uses `e^{-iω0t}`); action sign differs between Eq. (35) and Eq. (70).
- §11.1 restates Planck’s law rather than deriving it and imports `En=nhf0` (p. 60); §11.2.1 drops the positive `A_ν|ψ|²` term from Eq. (173) by invoking “decoherence,” although random phases suppress coherence/interference, not `|ψ|²`; §11.2.2 reverse-fits the London equation using measured `λL` and an imported phase-locked condensate (pp. 63–66); Pippard 1953 (`[52]`), cited as confirming London, explicitly “throws doubt on the phenomenological theory of F. and H. London.”
- §11.3 Flux Closure is a placeholder: “[To be completed in the final revision … will be added next year]” (p. 66). §11.4 is mostly qualitative, calls Eq. (198) `R_H` while computing `R∞` (omitting reduced mass), and Figure 6 labels 428 nm and 557 nm as Balmer lines (557 nm is not one).
- §11.7 derives the standard Compton shift but Eq. (234) drops `2π` (`χ/(mc)` instead of `2πχ/(mc)`); Tables 1–2 use three selected rows (two from one student lab report, one from a textbook) with `±3.9 EHz` scatter, not propagated `±5°` angle error (±10.7/±6.5 EHz), and convert MeV→EHz via `h` while claiming the rest frequency is “independent of ℏ.”

**Severity:** High (multiple). **Detailed:** 01 F-02–F-09/F-13–F-17, 02 F-03/F-04/F-08, 03 F-01–F-08/F-12, 05 F4, 00 F-18.

### 2.7 The foundational/ontological argument does not establish a unique soliton ontology

**Evidence:** §3.6 sets “interpretation-free status” as a necessary condition (p. 13), ignores LQG/strings by declaration, and leaves “higher dimensional disturbances yet to be discovered” in the surviving set (p. 14); §5 admits “elimination of all candidates with certainty proves impossible” (p. 16) and “Other suitable topologies may exist yet remain unidentified” (p. 17). Spin is used to eliminate point/rigid alternatives (pp. 9–11) but §12 says “Spin has not been accounted for at all” (p. 89); the model also omits gravity and pair-creation mechanisms required by §4 (p. 15). Appendix B asserts nonlocality and “Bell’s theorem is not relevant” (p. 92), but a classical field configuration is itself a beable/hidden-variable ontology; local realism is excluded by Bell tests, and the needed nonlocal dynamics/no-signaling proof is never written. Appendix A claims wave interference can violate the classical `g²(0)≥1` Cauchy–Schwarz bound; for a stationary nonnegative classical intensity, `g²(0)=⟨I²⟩/⟨I⟩²=1+Var(I)/⟨I⟩²≥1`, so this is a mathematical error.  
**Severity:** Critical (B-01–B-04), High (others). **Detailed:** 00 F-01–F-08/F-18, 05 F5/F7, 07 L-03/L-07/L-08.

### 2.8 Citation integrity is low–moderate; several load-bearing sources contradict or fail to support the claim

**Evidence (all 82 checked; second-wave gap audit in `audits/15`, rechecked in `audits/27`):** 67 bibliographically sound, 11 minor metadata defects (including `[7]` Bohm: real book, year corrected 1955→1951), 2 material mismatches (`[35]` author list; `[49]` Shoenberg wrong title), 2 no-matching-record entries (`[21]` Wüthrich SEP; `[77]` Khrennikov *Found. Phys.* 40:532–563). Top problems: `[52]` Pippard 1953 says “throws doubt on the phenomenological theory of F. and H. London” while p. 65 cites `[49–52]` as confirming London; `[64]` Soffer–Weinstein is about nonlinear Klein–Gordon resonance/radiation damping, not “indefinite Rabi oscillations”; `[47]` Planck 1901 already contains `Energieelemente` and `h`, so “quanta came later because of Einstein” is distorted (Einstein’s later step is light/field quantization); `[33]` Huntemann reports `~1.6×10⁻¹⁶/yr` on `m_p/m_e`, not `10⁻¹⁸` electron-mass stability; `[43]` Schwinger’s Nobel lecture contains no brute-force uniqueness proof; `[21]`/`[77]` appear confabulated/conflated. Missing primaries include Compton 1923, Derrick 1964, Landau–Peierls 1931, CODATA 2022, Einstein 1905, and Hestenes (claimed in public C-17).  
**Severity:** Critical/High. **Detailed:** 04 F-01–F-12, §3–§9.

### 2.9 Public communication is internally inconsistent and enables amplification/laundering

**Evidence:** The 17 Dec “History is made” root remains live with “UPDATE: My model may have solved …” and the −3%/+7% claim, while later replies admit “free variable … 2π factor,” “two really stupid errors,” and “I have to admit defeat”; the final paper rejects the toy ring model. The 22 Dec posts say “zero new physics … until I found the reason behind the fine structure constant”; the 15 Jan thread says “I have proven it” / “I disprove [photons] directly in the paper”; the 26 Feb posts claim “all of QM falls out” and “deriving the Klein–Gordon/Dirac equation from an aether-like mesh model,” contradicted by the paper’s explicit spin/Dirac/gravity exclusions. LLM agreement (“checked by 10 different instances,” “all LLMs agree”) is used as validation despite no logs and later admitted errors. A downstream Zenodo preprint (Zaiken, Zenodo 18129852, 2 Jan 2026) cites “recent work by Koro” as having “derived an exact analytic expression for the fine structure constant α from first principles,” with a ref titled “Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics” pointing to DOI `10.5281/zenodo.18109461`—a title and result contradicted by the actual paper; verified 2026-12-24 in the publicly downloadable PDF (pp. 2–3, lines 66–67, ref. [6]).  
**Severity:** Critical/High for public-claim integrity. **Detailed:** 05 F1–F9, 06 V-01/V-05/V-08/V-11/V-13/V-14 and CH-01–CH-05.

### 2.10 Literature/novelty/replication status is unsupported

**Evidence:** No peer review, arXiv version, independent replication, code, data, or soliton solution located. Prior art includes Madelung (1927), Bohm (1952), Nelson (1966), Wallstrom (1994), de Broglie’s double solution, Drezet (2022/2023), Gomila (2025), and Khrennikov’s PCSFT. Derrick/Hobart/Coleman no-go results apply to simple local static models; experimental bounds probe far below the Compton wavelength (Dehmelt `R_g<10⁻²² m`; LEP contact interactions `Λ>8.3 TeV`, `≈2.4×10⁻²⁰ m`; `g/2` QED agreement ~`10⁻¹²`; electron EDM bound); QED renormalization is a successful EFT, not an empirical pathology. The paper’s own ref. [37] already derives the de Broglie relation; the “first derivation” claim is not credible.  
**Severity:** Critical/High. **Detailed:** 07 L-01–L-17.

---

## 3. Master finding register

Severity reflects impact on the paper’s truth claims, not editorial polish. “Detailed” points to the full report and finding ID. This register covers the load-bearing and all Critical/High/low-hanging findings; additional minor items are in the companion reports.

### 3.1 Derivations, mathematics, and experiment

| ID | Severity | Finding | Evidence / location | Detailed |
|---|---|---|---|---|
| A-01 | Critical | No soliton solution constructed; nonlocal nonlinear force unspecified; existence asserted from “realism” | p. 89; p. 43; p. 86 n. 64; p. 29 n. 17 | 00 F-03/F-17; 01 F-02/F-16; 02 F-01; 07 L-03 |
| A-02 | Critical | χ is defined, not derived; E=χω/p=χk is kinematic; χ=ℏ fitted; one species only | p. 23 Eq.14; pp. 24–25; p. 26; p. 53; p. 60; p. 71 | 01 F-01/F-20; 04 §6; 07 L-12 |
| A-03 | Critical | “Most general/unique” Lagrangian fails: KG reverse-engineered, heuristic dim-4 cutoff, dim-6 3 params, dim-∞ admitted, omitted F²\|ψ\|² etc. | pp. 41–52; p. 44; p. 51–52 | 02 F-01/F-05/F-11; 07 L-04 |
| A-04 | Critical | “No postulates/no new physics” false; ≥15 assumptions/fitted inputs; p. 89 “just a restructuring” | pp. 13, 23, 52–53, 60, 65, 71, 88–90 | 00 F-03; 05 F6 |
| A-05 | High | ψ=√ρe^{iθ} and ρ=T⁰⁰/∫T⁰⁰ are ansatz, not derived; ψ,ρ,θ not Lorentz-invariant as claimed | pp. 29–31 Eqs. 33–37 | 01 F-02/F-03 |
| A-06 | High | Charge density ∝T⁰⁰ conflicts with exact Coulomb flux at λ̄C; Coulomb-tail energy ≈1.864 keV (~0.365% m_ec²) | p. 20 Eq.6; p. 29 Eq.33 | 01 F-04 |
| A-07 | High | Linear Maxwell stress/Poynting used for a theory that requires nonlinear/nonlocal EM | p. 21 Eqs.10–13 | 01 F-05 |
| A-08 | High | Rest-frame k^μ=(ω0/c,0,ky,kz) contradicts dispersion ω²=c²k²+ω0² unless local/aggregate distinguished | p. 24 Eq.23 vs p. 33 Eq.51 | 01 F-06 |
| A-09 | High | Coarse-graining P^μ=χK^μ asserted, not proved; energy-weighted momentum vs phase-gradient average | p. 25 text after Eq.31 | 01 F-07 |
| A-10 | High | KG/Schrödinger reverse-engineered from assumed dispersion; non-unique; linear KG contains no soliton/confinement | pp. 33–36 Eqs.50–67 | 01 F-09/F-15/F-16 |
| A-11 | Medium | Phase/Fourier/action sign inconsistency: θ=ωt−kx with ψ=√ρe^{iθ} vs standard Fourier used in Eq.62; Eq.35 vs Eq.70 action sign | pp. 30, 34–35, 37 | 01 F-08 |
| A-12 | Medium | Center-of-energy first moment logarithmically divergent for Coulomb tail | p. 23 Eq.15 | 01 F-10 |
| A-13 | Medium | “Frequency speeds up” confuses lab phase frequency with proper clock rate; “no speed limit/postulate superfluous” not shown for nonlinear medium | p. 25; p. 27 | 01 F-11/F-12 |
| A-14 | Medium | Current continuity and Hamilton–Jacobi asserted before field equation; phase multivalued/circulation unresolved | pp. 31–32 Eqs.40–48 | 01 F-13 |
| A-15 | Medium | S³/Hopf/SU(2) “necessity” unsupported; ψ nondifferentiable at ρ=0 | p. 30 | 01 F-14 |
| A-16 | Medium | Eq.65 1D ∂x² promoted to 3+1D □ without justification; Eq.67 notation gap | p. 35 | 01 F-15 |
| A-17 | Low | 4-momentum normalization inconsistency (P=(E/c,p) vs P·P=m²c⁴) | pp. 20–21 vs p. 23 | 01 F-17 |
| A-18 | Low | B=0 at rest conflicts with internal energy circulation/S=E×H; Eq.9, Eq.63 undefined/speculative | pp. 21, 23, 27; p. 35 | 01 F-18/F-19 |
| A-19 | High | Covariant A² term sign wrong in (100)/(168)/(190) vs variation and spatial (179)/(191); Eq.169 inherited | pp. 48, 61, 64–65 | 02 F-02 |
| A-20 | High | Eq.147 exact sign error: −(ω0−g1φ/2)² should be −(ω0+g1φ/2)²; flips V sign vs own KG/charge convention | p. 55 Eq.147; p. 56 Eq.155 | 02 F-03 |
| A-21 | Medium | Noether current Eq.112 and compatibility Eq.114 sign errors; g2 survives only through cancellation with A-19 | pp. 50–51 | 02 F-07 |
| A-22 | High | London equation conditional mean-field consistency check; imports phase rigidity, constant ns, E=0, neutrality, measured λL; Pippard [52] contradicts | pp. 63–66; p. 65 | 02 F-04; 03 F-05; 04 F-01 |
| A-23 | High | “Maximal coupling” basis incomplete; dim-5 parity restriction unsupported; dim-6 enumeration unpublished/unverified | pp. 44–52 | 02 F-05 |
| A-24 | High | Global θ0 phase invariance conflated with local gauge invariance; final L is minimal coupling with compensating phase ≤ never stated | pp. 45–53 | 02 F-06 |
| A-25 | Medium | Schrödinger derivation restricted to static electrostatic, positive-frequency, moderate-potential envelope; drops A² term that is leading for magnetic fields | pp. 54–56 | 02 F-08 |
| A-26 | Medium | “Bilinear property” only for fixed external potential; L_int is cubic/quartic; self-consistent system nonlinear | pp. 47, 56–57 | 02 F-09 |
| A-27 | Medium | Dimensional/power-counting heuristic; [ψ],κ dimensions inconsistent with kinetic normalization | pp. 43–44, 65 | 02 F-10 |
| A-28 | Medium | “Unique non-dissipative second-order PDE” not proved; exclusions physical/phenomenological; dispersion already encodes KG | pp. 42–44 | 02 F-11 |
| A-29 | Low | Transcription/typos: Eq.100 missing factors; Eq.185 z/x; “gauge can remove A²” claim; “no local Lagrangian” claim; “Eq.198 R_H” vs R∞; Fig.6 wrong Balmer labels; Fig.3 axis scale inconsistent | pp. 40, 45, 65, 48; p. 68; p. 71; p. 58 | 02 F-12; 03 F-08/F-12 |
| A-30 | High | Room-temperature step drops positive A_ν\|ψ\|² density using “decoherence”; random phases do not null \|ψ\|² | p. 62 Eq.173 | 08 A-06; 03 F-05 context |
| A-31 | High | Eq.234 Compton formula missing 2π; standard shift is 2πχ/(mc)(1−cosθ)=h/(mc)(1−cosθ) | p. 84 | 03 F-02 |
| A-32 | High | Blackbody section restates Planck law, imports En=nhf0; no derivation of mode density/mean energy | pp. 58–60 | 03 F-01 |
| A-33 | High | “ω0 independent of ℏ” circular in implementation: Table 1 E→f uses h; Table 2 uses me,ℏ; standard Compton frequency c/λC | pp. 84–86 | 03 F-03; 05 F4 |
| A-34 | Medium | Table 1 provenance/uncertainty: two Cs rows same student report, Tl row textbook; ±3.9 scatter not angle error (±10.7/±6.5) | pp. 84–85 | 03 F-04; 05 F4 |
| A-35 | Medium | Hydrogen section qualitative; §11.4.8 says transition probabilities beyond scope; no eigenstate calculation; Eq.198 yields R∞ not RH | pp. 68–75 | 03 F-08/F-09 |
| A-36 | Medium | §11.3 Flux Closure absent (placeholder); heavy reliance on incomplete section for London/flux claims | p. 66 | 03 F-07 |
| A-37 | Low | Thomson cross-section quoted not derived; photoelectric no equation; Pippard citations misrepresented as London confirmation | pp. 76–78; p. 65 | 03 F-13/F-14 |
| A-38 | Low | Appendix C 98.75% is fit using γ=2 then rejected; geometric γ=1/(2π) gives ~0.625%/no real α solution; 8/e^7 and 0.03%/1.2% are X-only | pp. 96–97; 05 | 03 F-10; 05 F1–F3 |
| A-39 | Critical | “QM emerges” not delivered beyond a spinless wave equation: Born rule/measurement, spin/statistics, and multiparticle entanglement not derived; local Lagrangian vs asserted nonlocal Bell correlations | pp. 4, 15, 56–57, 86, 89–90, 92 | 08 A-03; 00 F-16; 07 L-02/L-07 |
| A-40 | High | No allowed pure-EM soliton window: at λ̄c field ≈ αE_c and field energy ≈1.86 keV; at r_e field ≈137E_c; at 10⁻²⁰ m self-energy ≈72 GeV; bounds require shielding/unspecified stress | pp. 18–21, 94–95; 08 A-09 | 08 A-09; 07 L-03/L-05 |

### 3.2 Foundations, ontology, and historical/philosophical claims

| ID | Severity | Finding | Evidence / location | Detailed |
|---|---|---|---|---|
| B-01 | Critical | “Process of elimination” non-exhaustive, question-begging, contradicted by paper’s own admissions | pp. 13–14, 16–17, 88 | 00 F-01 |
| B-02 | Critical | Spin used to eliminate point/rigid rivals, then omitted; model fails own §4 spin/gravity/pair-creation conditions | pp. 9–15, 86, 89 | 00 F-02 |
| B-03 | Critical | Appendix B evades Bell: classical field is beable/hidden-variable space; nonlocality asserted not formalized; causality unpostulated | p. 92; p. 29 n.17; p. 86 n.64; p. 89 | 00 F-04; 07 L-07 |
| B-04 | High | Point-particle elimination relies on classical pathologies/QFT category errors (renormalization, spin, Lamb shift, l=0 density) | pp. 9–10 | 00 F-05 |
| B-05 | High | Rigid-body elimination overgeneralized: g=1 assumes identical distributions; spin speed depends on radius; Poincaré stress replaced by unknown force | pp. 10–11 | 00 F-06 |
| B-06 | High | Poincaré “La fin de la matière” quoted as absolute, while essay is tentative and notes Kaufmann data threaten hypothesis; “positive electrons” anachronism | p. 11 | 00 F-07; 04 L-05 |
| B-07 | High | QFT/Lamb/Casimir/Kelvin/Maxwell/Skyrme misrepresented; Skyrme called QCD competitor while own footnote says effective large-N QCD | pp. 11–13, 16 | 00 F-08 |
| B-08 | High | Soliton analogies (hurricane, traffic, fiber) and generic pass-through claim do not establish a 3+1D EM soliton | pp. 12–13 | 00 F-09 |
| B-09 | High | Priority/novelty claim unsupported; “Poincaré proved Maxwell from conservation+Lorentz” overstated/false | pp. 7, 88 | 00 F-10; 07 L-01 |
| B-10 | High | Exclusion of Q-balls/Skyrmions/dark solitons/compactons/Hopfions incomplete; nonlocality loophole unproved | pp. 16–17 | 00 F-11; 07 L-14 |
| B-11 | High | Breather exclusion relies on overbroad radiation claim and misused lifetime bounds; Zitterbewegung treatment inconsistent | pp. 17–18 | 00 F-12 |
| B-12 | High | Euler–Heisenberg/Schwinger discussion speculative; EH invalid near E_c; stability claimed “not eliminated” without model | p. 18 | 00 F-13; 07 L-16 |
| B-13 | High | Vorticity conservation → fixed frequency not derived; superfluid “Lorentz invariance” analogy flawed | pp. 18–19 | 00 F-14 |
| B-14 | High | “ω0 measured independently” is a low-precision consistency check with selected rows/error bars, not definitive soliton test | pp. 19, 84–87 | 00 F-15; 03 F-03/F-04 |
| B-15 | High | §12 soliton-existence argument is non sequitur; Newton analogy fails; nonlocality both necessary and “does not participate” | pp. 88–90 | 00 F-16/F-17 |
| B-16 | High | Appendix A mathematical error on g²(0) bound; “photon postulate” is a strawman; empirical record (Kimble 1977, Grangier 1986, Thorn 2004) not engaged | pp. 91–92 | 00 F-18; 07 L-08 |
| B-17 | High | Appendix C ring-model rejection circular/overgeneralized; α inserted via a=r_e=αλ̄C; sensitivity claim numerically false; rejects model but not derive α | pp. 93–97 | 00 F-19; 05 F1–F3 |
| B-18 | High | Appendix C universality/ℏ-variation speculation contradicts §§7/12; “all experiments used electrons”/muonic-H claims unsupported | pp. 97–98 | 00 F-20 |
| B-19 | High | Background/history errors and internal inconsistencies (Planck/Einstein, Kelvin/Maxwell/M-M, Compton, Schrödinger priority, Skyrme) | pp. 5–9 | 00 F-22; 04 F-03/F-11 |
| B-20 | Medium/Low | Missing/unclear citations, notation, typos; missing primary sources (see §5) | many | 00 F-23; 04 §6/F-11/F-12 |

### 3.3 Citation integrity

| ID | Severity | Finding | Evidence / location | Detailed |
|---|---|---|---|---|
| C-01 | Critical | Pippard 1953 [52] explicitly “throws doubt on the phenomenological theory of F. and H. London”; p.65 cites [49–52] as confirming London. Pippard 1950 [51] also field-dependent; Shoenberg [49] wrong title | p. 65; DOI 10.1098/rspa.1953.0040, 10.1098/rspa.1950.0135, 10.1098/rspa.1940.0043 | 04 F-01/F-07, L-25 |
| C-02 | High | [64] Soffer & Weinstein cited for “indefinite Rabi oscillations”; actual paper is nonlinear KG resonance/radiation damping/metastability | p. 75; DOI 10.1007/s002220050303 | 04 F-02, L-29 |
| C-03 | High | [77] Khrennikov *Found. Phys.* 40:532–563 (2010) no matching record; conflates 2006 FPL paper and 2010 different article; [21] Wüthrich SEP entry does not exist (actual: Myrvold 2016/2022) | p. 91; p. 13 | 04 F-04/F-05, L-11/L-37 |
| C-04 | Medium–High | [47] Planck 1901 already has Energieelemente and h; “quanta came later because of Einstein” distorted (Einstein = field/light quantization) | p. 60 | 04 F-03, L-23 |
| C-05 | Medium–High | [33] Huntemann limit `~1.6×10⁻¹⁶/yr` on mp/me, not `10⁻¹⁸` electron-mass stability; Borexino [32] is channel-specific lifetime `>6.6×10²⁸ yr` | p. 17 | 04 F-06, L-14; 07 L-13 |
| C-06 | Medium | [43] Schwinger Nobel lecture mis-cited for own brute-force uniqueness proof; [35]/[36] Zitter dispute misread and author list wrong; [49] wrong title; [16]/[17] secondary quote; missing Compton 1923, Derrick 1964, Landau–Peierls 1931, CODATA, Hestenes; [71] student lab report | pp. 13, 23, 44, 60, 65, 85; refs | 04 F-07–F-12 |
| C-07 | Medium | [62]/[63] Aharonov–Bohm 1961 does not establish “natural line broadening” counterexample as stated; [73] Karageorgis–Strauss is narrower than generic soliton instability; [82] δ=1.615 not “NLSE δ” in source | pp. 74, 86, 97 | 04 L-28/L-33/L-39 |
| C-08 | Low | 67 OK, 11 minor bib defects (including `[7]` Bohm year 1955→1951), 2 mismatches, 2 not found; all 82 cited; no wholly unused references | pp. 100–104 | 04 §3/§6/§7; 15 §2/§4; 27 |
| C-09 | Low | Quotations [3]–[6] accurate; [9]/[10] Poincaré omits qualifying clause; [14] contested Hobson without objection; [15] scope hedged; [75] Kimble antibunching accurate; [79]–[81] Bell quote accurate | pp. 7, 11, 12, 91, 92 | 04 L-01–L-06, L-35, L-38 |
| C-10 | Medium | Bibliography/tone relies on fringe/heterodox sources for strong anti-photon/topology claims; dense philosophy block includes confabulated [21]; critical historical/experimental points under-sourced | pp. 13–14, 91 | 04 §6 |

### 3.4 Public @cirnosad claims and cognitive-security posture

| ID | Severity | Finding | Evidence / location | Detailed |
|---|---|---|---|---|
| D-01 | Critical | Public “fine structure mystery solved” contradicted by Appendix C rejection; public formula root +1.549%, not 1.2%; range −3%/+7% false; 8/e^7 coincidence; no derivation of α | X root 2001336739877830780; mirror 3mai4rsdxm22o; p. 97 | 05 F1–F3; 06 V-01/V-13 |
| D-02 | High | Retraction lag/timeline inconsistency: root remains live; walk-backs scattered in replies/mirror; “chapter 11” derivation absent; final Appendix C corrects but not pinned to root | C-01→C-06→C-07→C-09→p. 97 | 05 F8; 06 V-11 |
| D-03 | High | “Dirac/gravity/all QM/aether-like mesh/proven pedagogy” unsupported or contradicted by paper scope (spin, Dirac, gravity, soliton solution omitted) | C-13–C-19 vs pp. 5, 15, 86, 89–90 | 05 F5; 06 V-05 |
| D-04 | High | LLM agreement used as validation (“10 different instances,” “all LLMs agree”); no logs; later “two really stupid errors”; disagreement pre-labelled “QED bias” | X root; C-04; C-07 | 05 F9; 06 V-08 |
| D-05 | High | “Zero new physics”/“process of elimination without postulation” overclaims; hidden assumptions/fitted constants; Appendix C rejects α claim | C-08/C-15 vs pp. 43, 52, 88–89 | 05 F6; 06 V-09 |
| D-06 | High | “Independent of ℏ”/“no ℏ needed”/“definitive test” overstate a three-row kinematic consistency check; ±3.9 is scatter, not angle-propagated error | pp. 84–87; C-02/C-09 | 03 F-03/F-04; 05 F4 |
| D-07 | Medium–High | Epistemic posture: conspiracy framing (“hijacked at Solvay”; “trust me, bet on the latter”), numerology (“The 7? no idea”), self-described “perfect clock/all QM”; lowers credibility and feeds hype/debunker exploitation | C-10, C-11, C-20; 06 AP-1/AP-2 | 05 F3/F8; 06 V-10/V-13/CH-05 |
| D-08 | High | Downstream citation laundering verified: Zaiken, Zenodo 18129852 (2 Jan 2026), calls “Koro” paper an “exact analytic derivation of the fine structure constant from first principles” with false title, pointing to DOI 18109461 | Zaiken PDF lines 66–67; ref [6] | 06 P-I5/V-14; 05; verification note §6 |
| D-09 | Medium | Capture limits: X timeline login-walled; mirror is third-party republication with permission, not independent; edit history and removed equation image unavailable | Capture notes | 06 V-15; 05 §7 |
| D-10 | Low | No evidence found of coordinated inauthentic amplification/bot network, fabricated data, or plagiarism within reviewed scope; bounded no-finding | X capture/mirror | 06 P-I6/P-R3 |

### 3.5 Literature, novelty, and replication

| ID | Severity | Finding | Evidence / location | Detailed |
|---|---|---|---|---|
| E-01 | Critical | “First derivation” contradicted by prior art (Madelung, Bohm, Nelson, Wallstrom, de Broglie double solution, Drezet, Gomila, PCSFT); paper itself says “just a restructuring” | pp. 7, 29, 89; DOI refs in 07 §3 | 07 L-01/L-02 |
| E-02 | Critical | Electron soliton unconstructed; Derrick/Hobart/Coleman not evaded; nonlocal loophole open; electron size/g−2/EDM/pair-instability bounds ignored | pp. 16, 86, 89; bounds in 07 L-03/L-05 | 07 L-03/L-05 |
| E-03 | High | Electron-soliton/Zitter lineage omissions and critiques (Hestenes, Barut, Fleury–Rousselle 2025, dos Santos–Fleury 2025); Hestenes absent despite public credit | p. 15; p. 97; C-17 | 07 L-10 |
| E-04 | High | QED renormalization characterized as pathology/curve-fitting; precision tests (g/2 ~10⁻¹², α running, Lamb shift) not engaged | pp. 9, 93 | 07 L-06 |
| E-05 | High | Bell/photon literature incomplete: loophole-free Bell tests, Kimble/Grangier/Thorn, PCSFT nonobjective/approximate; no multi-particle entanglement derivation | pp. 91–92 | 07 L-07/L-08 |
| E-06 | Medium | Compton “fresh treatment” algebraically standard; ω0 = standard Compton frequency c/λC; data selected/crude | pp. 78–87 | 07 L-11 |
| E-07 | Medium | Stability/citation overstatement; Huntemann factor mismatch; Schwinger field identity definitional; SLAC E-144/LUXE reach context omitted | pp. 17–18 | 07 L-13/L-16 |
| E-08 | Medium | No peer review/arXiv/replication; Zenodo 15,091 downloads/20,545 views (not validation); OpenAlex 2 citations non-peer-reviewed; no code/data/soliton; one verified mis-citation | Zenodo API; OpenAlex W7117878813 | 07 L-15 |
| E-09 | Low | Missing primary references material to novelty/no-go/experiment (Derrick, Hobart, Coleman, Madelung, Nelson, Wallstrom, Hestenes, Bell 1964/CHSH, loophole-free tests, Compton 1923, Dehmelt, Fan, Roussy, PDG) | refs pp. 100–104 | 07 L-17 |
| E-10 | Low | “Sole ontology” and “10^500 string vacua → not ontic” arguments invalid; alternative ontologies ignored not eliminated | pp. 13–14 | 00 F-01; 07 L-01 |

---

## 4. Numerical and algebraic verification

Reproduce with [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py) (`python3 checks/verify_numeric_claims.py`), plus independent calculations in companion audits.

| Check | Paper / public claim | Independent result | Verdict |
|---|---|---|---|
| `1 = 8πα[ln(8/α) − α_core]`, α_core=1.615 | “within 1.2% of the fine structure constant” | α = 0.007410396; 1/α = 134.9456; **+1.549%** vs CODATA α=0.0072973525643 | **FAIL**; 1.2% appears to confuse 1.244% mass-ratio shortfall |
| α_core sensitivity 1.5–2.0 | “only changed between −3% and +7%” | Root errors **−1.048% to +11.480%**; claimed range needs α_core≈1.409–1.836 | **FAIL** |
| Eq. (254) mass ratio β=κ=1, γ=2, δ=1.615 at CODATA α | 98.75% | 98.756% (1.244% low); γ=2 later called impossible by paper | Arithmetic **PASS**; prediction/derivation **FAIL** |
| Physical γ=1/(2π) ring | Paper rejects toy ring | mass ratio 0.00625; Lambert-W argument −3.95 outside [−1/e,0), no real α solution | Consistent with rejection; no derivation |
| `8/e^7` | “accurate to 0.03%”; “7 no idea” | 0.0072950557; **−0.0315%** vs α (2.30 ppm absolute); not in paper | Coincidence; unexplained 7 |
| Eq. (234) Compton shift | `χ/(mc)(1−cosθ)` | Correct is `2πχ/(mc)(1−cosθ)=h/(mc)(1−cosθ)`; Eq.233 correct | **FAIL by 2π** |
| Table 1 rows | 122.1, 128.2, 120.8 EHz; mean 123.7±3.9 | 122.146, 128.245, 120.796; mean 123.729; sample SD 3.969 | Arithmetic **PASS**; error bar/provenance **FAIL** |
| θ uncertainty ±5° propagation | Not propagated | ±10.7 EHz (row 1), ±6.5 EHz (row 2); row 3 no uncertainty | **FAIL**; ±3.9 is scatter only |
| Table 2 f0 | 123.559 EHz from CODATA | 123.5589965 EHz = m_e c²/h; Table 1 MeV→EHz uses h | Arithmetic **PASS**; “independent of ℏ” **overclaim** |
| Eq. (198) Rydberg | labeled `R_H` | 10,973,731.58 m⁻¹ = `R∞`; `R_H` lower by 0.0544% reduced mass | Formula identity **PASS**; label **FAIL** |
| Fig. 6 Balmer labels | 384, 428, 484, 557, 656 nm | 656.3,486.1,434.0,410.2,397.0,388.9,383.5 nm; 428/557 not Balmer lines | **FAIL** |
| Eq. (147) operator | `−(ω0 − g1φ/2)²` | Correct expansion `−(ω0 + g1φ/2)²`; potential sign contradiction with Eq.155 | **FAIL** |
| Eqs. (100)/(168)/(190) A² sign | `+2g2 A^νρ` etc. | Variation of stated L gives minus; consistent with spatial Eqs. (179)/(191) only with minus | **FAIL**; intermediate signs cancel in g2 |
| Fig. 3 vertical scale | ~8×10¹¹ kJ m⁻³ nm⁻¹ at 5500 K | Planck uλ peak ~8.7×10⁻⁷ kJ m⁻³ nm⁻¹ at ~527 nm | Axis/label inconsistent by ~10¹⁸ (verify) |
| Eq. (9)/(247) `E=(√mc)²` | Dimensional | Product is `mc`, not `mc²` unless `(√m c)²`; typesetting/concept | Minor defect |
| Eq. (248)/(250) Kelvin loop | Standard asymptotic | Matches thin-loop/kelvin formula up to δ convention | Arithmetic **PASS** |

**Sign/derivation conclusions:** Eq. (147), Eq. (100)/(168)/(190), Eq. (112)/(114), and Eq. (234) are exact/certain defects. The fact that some errors cancel in the final minimal-coupling relation (`g2=g1²/4`, `g3=0`) does not validate the derivation as printed.

---

## 5. Citation integrity summary

**Overall grade: LOW–MODERATE (D).** All 82 references exist as cited uses; tally: **67 OK, 10 OK\* (minor metadata defect), 2 MISMATCH (`[35]` author list; `[49]` wrong title), 2 NOT FOUND (`[21]`, `[77]`), 1 UNVERIFIED (`[7]`)**. Detailed per-reference table and 42 claim comparisons are in [`audits/04-citation-integrity.md`](audits/04-citation-integrity.md).

Dominant failure mode: **source laundering/context stripping**—real sources are attached to stronger, different, or opposite claims:

- `[52]` Pippard 1953: “throws doubt on the phenomenological theory of F. and H. London” vs paper p. 65 “determined to match the London equations [49–52].” **Critical.**
- `[64]` Soffer–Weinstein: nonlinear KG resonance/radiation damping, not slot for “indefinite Rabi oscillations.” **High.**
- `[47]` Planck 1901: already introduces energy elements and h; “quanta came later because of Einstein” distorts; Einstein’s later step is field/light quantization. **Medium–High.**
- `[33]` Huntemann: `~1.6×10⁻¹⁶/yr` on `m_p/m_e`, not `10⁻¹⁸` electron mass; `[32]` is a specific decay-channel lifetime bound. **Medium–High.**
- `[21]` no such SEP entry (actual entry Myrvold, *Philosophical Issues in Quantum Theory*); `[77]` no matching 2010 article, title/pages conflate Khrennikov 2006 FPL and 2010 Found. Phys. papers. **High bibliographic.**
- `[43]` Schwinger mis-cited for own uniqueness proof; `[49]` wrong title; `[35]/[36]` Zitter dispute misread and author list duplicated/omitted; `[16]/[17]` quote is secondary; `[62]/[63]` line-broadening attribution overstated; `[73]` narrower than generic soliton instability.
- Missing primary sources: Compton 1923 (`10.1103/PhysRev.21.483`), Derrick 1964 (`10.1063/1.1704233`), Landau–Peierls 1931, Einstein 1905, CODATA 2022, Hestenes (public C-17), Madelung/Nelson/Wallstrom/Drezet/Gomila (prior art), loophole-free Bell tests, Kimble/Grangier/Thorn beyond Kimble 1977.
- Accurate citations that survive: Feynman/Chew/Weinberg/Garcia quotations (Feynman, Chew, Weinberg and Garcia verified against source passages; Garcia's quote is selective); Poincaré/Kelvin/Compton historical papers (Poincaré quote omits the qualifying clause “or at least no constant real mass”); Aharonov–Bohm; Bell 1982/1987; Kimble 1977; most Schrödinger/Heisenberg/Dirac papers; Karageorgis–Strauss (qualified).

---

## 6. Source credibility, cognitive-security, and red-team assessment

### 6.1 CogSecSkills Source Credibility Evaluation (Admiralty/NATO)

**Source reliability letter: D (provisional; “not usually reliable”, could be C/E under different weighting).** Proximity: author/originator for the document text; no peer-reviewed physics track record located; self-published Zenodo working paper; public claims contain admitted errors, abandoned α model, conspiracy framing; corrections are partial and scattered; independence absent (Bluesky mirror is third-party republication, not corroboration; downstream cite misdescribes paper). Not E because the paper contains self-rejections/limitations and appears to correct some errors; not C because no independent validation/track record.

**Specific-claim credibility numbers** (separate from source letter; number 1 = confirmed, 6 = cannot be judged):

| Specific claim | Supporting / contradicting evidence | Number | Usage bound |
|---|---|---|---|
| “Fine structure mystery solved” (C-01/C-02) | Contradicted by Appendix C p. 97; stated equation numerically +1.55%, range wrong; later walk-backs/admit defeat | **5** (improbable) | Withhold; cite only as claim under rebuttal |
| Abstract: derives Schrödinger/Planck/de Broglie/KG “without postulates” | Conditional, calibrated; KG reverse-engineered; exact sign errors; no soliton; no peer review | **4** (doubtful) | Cite only as unrefereed conditional reconstruction with explicit caveats |
| “Rest frequency measurable independently of ℏ” | Kinematic inversion valid in narrow ratio sense; Table 1 uses h, Table 2 uses me/ℏ; weak selected data | **3** (possibly true as kinematics, not as validation) | Restrict to standard Compton kinematics |
| “Dirac from aether-like mesh” / “all QM falls out” (C-17/C-19) | Contradicted by paper pp. 5, 86, 89; no such derivation | **5** | Withdraw; do not cite |
| “Toy ring electron theory rejected; spin/gravity out of scope” (paper p. 97, pp. 5, 15, 89) | Directly observed in artifact | **1** (document fact) | Use as scope statement |
| “0.03% via 8/e^7” | Numerically true (−0.0315%) but a coincidence; 7 unexplained; not in paper | **5** as evidence of origin | Label as coincidence only |

Combined grades: fine-structure “solved” **D5**; “no-postulate QM derivation” **D4**; rest-frequency **D3**; Dirac/all-QM **D5**; document-scope fact **D1**. These are calibrated analyst judgments, not objective scores.

### 6.2 Red-team vulnerability catalog (summary; full catalog in audit 06)

**Adversary archetypes:** AP-1 science-adjacent hype/AI-slop amplifier; AP-2 bad-faith debunker/contrarian; AP-3 sincere under-resourced student; AP-4 preprint-mill/novelty citer.

**Top ranked vulnerabilities (exploitability 1–5 × impact 1–5 = priority):**

| ID | Vulnerability | Exp. | Impact | Priority/band | Inherent? |
|---|---|---:|---:|---|---|
| V-01 | Fine-structure headline self-refuted by Appendix C and numerically wrong | 5 | 5 | **25 CRITICAL** | Remediable by retraction; archived copies persist |
| V-02 | “No postulates” while χ fitted to ℏ and g1 fixed experimentally | 4 | 5 | **20 CRITICAL** | Inherent to framing; remediable by re-scoping |
| V-03 | No soliton constructed; nonlocal kernel unspecified | 4 | 5 | **20 CRITICAL** | **Inherent** |
| V-04 | Uniqueness contradicted by dim-6 free parameters/dim-∞ requirement/heuristic cutoff | 3 | 5 | **15 CRITICAL** | **Inherent** to “unique” claim |
| V-05 | Public claims exceed scope (Dirac, “all QM”, perfect clock, “proven”) | 4 | 4 | **16 CRITICAL** | Remediable |
| V-06 | “Independent of ℏ” rest-frequency claim uses h/me in pipeline; weak selected rows | 4 | 4 | **16 CRITICAL** | Remediable by re-hedging |
| V-07 | Unfalsifiable/non-predictive structure; nonlocal kernel absorbs anomalies | 4 | 4 | **16 CRITICAL** | **Inherent** |
| V-08 | LLM agreement used as validation; no logs; later errors | 5 | 4 | **20 CRITICAL** | Remediable; archived posts persist |
| V-09 | “Zero new physics” contradicts introduced χ/nonlocal/wavefunction/assumptions | 4 | 4 | **16 CRITICAL** | Remediable |
| V-10 | Conspiracy/hidden-knowledge framing | 3 | 4 | 12 HIGH | Remediable |
| V-11 | Retraction lag/timeline inconsistency; root live; chapter 11 never appeared | 4 | 4 | **16 CRITICAL** | Remediable only by persistent correction |
| V-12 | Selected 3-row dataset; angle errors omitted; sample SD reported | 4 | 3 | 12 HIGH | Remediable |
| V-13 | `8/e^7` numerology with unexplained 7; author admits coincidence | 4 | 3 | 12 HIGH | Remediable (label coincidence) |
| V-14 | Preprint authority mimicry, unnamed “private peer reviewers”, downstream citation laundering | 4 | 3 | 12 HIGH | Mostly inherent; remediable disclosure/correction |
| V-15 | Mirror/X capture limits; edit history unavailable | 3 | 2 | 6 MEDIUM | Inherent to access; archive |
| V-16 | Algebra of Eq. (29)–(31) is internally consistent conditional on coarse-graining | 1 | 1 | 1 LOW (no finding) | — |

**Compounding chains:**
1. **CH-01 headline collapse (25 CRITICAL):** V-01 solved-α post → V-11 scattered walk-backs → V-13 0.03% numerology → debunker dismisses entire wider program.
2. **CH-02 unfalsifiability loop (20 CRITICAL):** V-02 calibration-as-derivation + V-04 uniqueness contradiction + V-03 no soliton + V-07 no prediction → every objection answered by “demanding a soliton is unfair.”
3. **CH-03 AI-slop/citation laundering (20 CRITICAL):** V-08 LLM validation + V-05 scope creep + V-14 preprint format → downstream papers cite “exact first-principles derivation” (observed, Zaiken 18129852).
4. **CH-04 empirical-anchor overreach (16 HIGH):** V-06 independent-ℏ + V-12 selected rows → one crude consistency check presented as validation of entire edifice.
5. **CH-05 posture contradiction (12 HIGH):** V-09 “zero new physics” + V-10 conspiracy + C-19 Dirac/aether claim → grievance figure framing; good-faith engagement harder.

**Adversarial narrative (condensed from audit 06; strongest coherent case):** The author announces to a large audience “History is made: Fine structure mystery solved?”; the paper’s own Appendix C says the toy ring model must be rejected; the posted equation at the stated constant gives 1/134.95, not 1/137.036; `8/e^7` is a four-digit coincidence whose integer 7 the author says he does not understand. Page 26 says χ is “matched to ℏ in the final step,” page 53 says χ and g1 are “determined experimentally,” page 89 says no soliton was produced, page 51 says uniqueness would need dimension ∞, page 52 says 3 new free parameters. A theory that reproduces known equations, fits constants, and leaves the stabilizing kernel unspecified cannot fail and cannot be replicated.

**Go/no-go:**
- Treat as established physics derivation: **NO-GO** (inherent Critical: V-02/V-03/V-04/V-07).
- Amplify public fine-structure/proven/no-postulates claim: **NO-GO**; critical sharing only **GO-WITH-CONDITIONS** with all caveats and withdrawal of the α claim.
- Residual risk if uncorrected: false public record; downstream citation laundering already observed; erosion of trust in legitimate heterodox work.

### 6.3 Claim–evidence audit summary

- Public fine-structure claim: **overclaim/contradicted**; Appendix C rejects model.
- Public “no postulates”/“unique low-energy limit”: **overclaim**; paper itself admits heuristic cutoff/free parameters/experimental calibration.
- Public “all QM/Dirac/aether”: **contradicted** by paper’s spin/Dirac/gravity exclusions.
- Public “independent of ℏ”: **partial** as algebra; **overclaim** as validation; Table 1/2 and standard Compton frequency.
- Public “photons disproved/Bell irrelevant”: **unsupported** as disproof; interpretive appendices; wrong Cauchy–Schwarz claim; missing quantum-optics/Bell literature.
- Public “0.03%”: numerically true coincidence; not derivation; not in paper.
- Public timeline: partial walk-backs exist; no consolidated correction; root headline live.

### 6.4 Downstream citation laundering (verified)

Independent verification (downloaded 2026-12-24) of Zaiken, *Casimir-Driven Vacuum Energy Resonance in Coiled Fiber Optics…*, Zenodo record **18129852** (DOI 10.5281/zenodo.18129852, 2 Jan 2026), pp. ~2–3 and ref [6]:

> “Independently, recent work by Koro (6) has derived an exact analytic expression for the fine structure constant α from first principles in relativistic soliton mechanics.”
>
> `[6] Koro. Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics. Zenodo, 2025. https://doi.org/10.5281/zenodo.18109461.`

The DOI resolves to the paper under audit, whose actual title is *Relativistic Soliton Mechanics* and whose Appendix C rejects the ring-electron α model. This is a concrete citation-laundering event. (Audit 07 originally cited record 18129851; the verified record is **18129852** and DOI 10.5281/zenodo.18129852; capture in [`sources/zenodo-18129852-citation.md`](sources/zenodo-18129852-citation.md).)

---

## 7. Required corrections and next discriminating checks

### 7.1 If the paper is revised

1. Retitle/reframe as a **conditional reconstruction of spinless wave mechanics under an assumed single-frequency soliton**, not a derivation of QM “without postulates.” Move `χ=ℏ`, `g1`, `κ` into an explicit empirical-input table; drop “unique/most general” or prove the theorem over a complete operator basis.
2. Fix exact errors: Eq. (147) sign; Eq. (100)/(168)/(190) A² sign; Eq. (112)/(114) signs; Eq. (234) missing 2π; phase/Fourier/action conventions; Eq. (198) `R∞` vs `R_H`; Fig. 6 Balmer labels; Fig. 3 scale; Eq. (185) coordinate.
3. Supply an explicit nonlinear/nonlocal Lagrangian, finite-energy soliton solution, stability proof, and numerical parameters; compute charge radius/form factor, `g−2`, EDM, pair-production/vacuum stability; otherwise state existence is conjectural in the abstract.
4. Rewrite §11: remove “derives Planck/blackbody/London/hydrogen” claims or supply actual derivations; correct room-temperature Eq. (173)→(174) dropping of positive density; present London as conditional EFT fitted to λL; complete or remove §11.3; present Compton as standard kinematic re-derivation and propagate angle errors; list one student lab + one textbook as sources.
5. Repair citation apparatus: Pippard `[49–52]` (especially `[52]` contradicts London), Soffer–Weinstein `[64]`, Planck `[47]`, Huntemann `[33]`, Shoenberg `[49]` title, `[35]/[36]`, `[21]/[22]/[26]`, `[43]`, `[77]`, add Compton 1923, Derrick 1964, Einstein 1905, Landau–Peierls, CODATA, Hestenes/Madelung/Nelson/Wallstrom/Drezet/Gomila and Bell/photon literature.
6. Correct foundational claims: remove “sole ontology,” “no postulates/no new physics,” “Bell not relevant,” “photons disproved,” “spin/gravity covered”; distinguish classical point-charge pathologies from QFT; quote Poincaré with context; acknowledge nonlocal realism/Bohmian alternative.
7. Public record: pin a dated correction/retraction to X root 2001336739877830780 and mirror; state Appendix C rejects the toy model, the posted equation gives 1/134.95 at δ=1.615, and 8/e^7 is a coincidence; correct `18129852` mis-citation; remove “chapter 11” and “ten LLMs checked” as validation.

### 7.2 If independently testing the program

- Require an explicit Lorentz-invariant nonlocal action and a finite-energy soliton solution satisfying electron quantum numbers; prove stability or identify stabilizing term.
- Derive `χ`/`ℏ` from field parameters without fitting; predict same value across species; derive circulation quantization and Born rule/measurement dynamics (Wallstrom/Bohm issues).
- Compute `g−2`, charge radius/form factor, EDM, pair production; compare with Dehmelt/LEP/Fan/Roussy and strong-field QED (E-144/LUXE).
- Produce a zero-free-parameter prediction of α (or explicitly report approximation order) and compare to CODATA; no α inserted via `r_e` geometry.
- Derive a prediction that differs from standard Compton/Klein–Nishina or Bell/quantum-optics statistics; otherwise the model is empirically indistinguishable from a reparameterization of known physics.
- Independent expert review / replication; publish code/data.

### 7.3 Next discriminating checks (low-cost)

1. Obtain archived X edit history/replies for root `2001336739877830780` and exact “two really stupid errors” equation image.
2. Retrieve Pippard 1953 full text and verify exact London contradiction (abstract already decisive); retrieve Campion 2020 PDF rows; retrieve Marshall & Santos 1988; retrieve Bohm 1955 relevant chapter.
3. Re-run Eq. (254) and Eq. (147)/(100)/(168)/(190)/(234) checks with a computer algebra system; verify no overlooked sign convention rescues the final potential.
4. Ask for any separate “aether-like mesh” Dirac derivation claimed in C-19; if none, record unsupported.
5. Independent prior-art review of the specific dim-4 bilinear uniqueness proof vs charged-scalar EFT.

---

## 8. Coverage gaps and audit confidence

- **Not audited:** private data/code (none supplied), full X timeline (login-walled), full texts of `[7]` Bohm, `[38]` Peacock thesis body, `[71]` Campion PDF rows, `[76]` Marshall–Santos; some publisher PDFs blocked (abstracts/metadata used). No independent peer review/replication found; no attempt to contact author or third parties (not requested).
- **Confidence:** High for internal contradictions, public-claim mismatches, numerical/arithmetic errors, citation contradictions, and the paper’s own admissions; Medium for conceptual viability of any future nonlocal completion and for broader interpretive judgments (Bell/photon ontology, QED philosophy); Low/unresolved for intent and any unpublished separate work.
- **Alternative most likely to overturn the novelty verdict:** a new theorem in the specific bilinear dimension-4 EFT elimination not present in prior literature; even then it would not supply the missing soliton, Born rule, spin, or empirical validation.
- **Alternative most likely to overturn validity:** an explicit nonlocal Lorentz-invariant soliton solution with electron quantum numbers and QED-compatible observables; none was found or supplied.

---

## 9. Companion audit files and source map

| File | Scope |
|---|---|
| [`audits/00-foundations-ontology.md`](audits/00-foundations-ontology.md) | §§1–5, 12, Appendices A–C; 23 findings (4 Critical, 17 High) |
| [`audits/01-kinematics-wavefunction.md`](audits/01-kinematics-wavefunction.md) | §§6–9; 21 findings; wavefunction/Planck/KG checks |
| [`audits/02-lagrangian-qm.md`](audits/02-lagrangian-qm.md) | §10, §11.2; 12 findings; exact signs, Lagrangian, London |
| [`audits/03-experimental-claims.md`](audits/03-experimental-claims.md) | §11, Appendices A/C; 14 findings; 21 numerical reproductions |
| [`audits/04-citation-integrity.md`](audits/04-citation-integrity.md) | all 82 references; 42 claim-vs-source comparisons |
| [`audits/05-cirnosad-technical-claims.md`](audits/05-cirnosad-technical-claims.md) | @cirnosad claims C-01–C-22; reproduction/timeline |
| [`audits/06-red-team-cogsec.md`](audits/06-red-team-cogsec.md) | CogSecSkills Red-Team, Claim-Evidence, Source Credibility; V-01–V-16 |
| [`audits/07-literature-replication.md`](audits/07-literature-replication.md) | prior art, no-go, experimental bounds, replication status |
| [`audits/08-adversarial-narrative.md`](audits/08-adversarial-narrative.md) | independent ranked objections and steelman/rebuttal |
| [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py) | reproducible numerical checks |
| [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md) | curated public claim register with dates/links/limits |

---

## 10. Fourth-wave final validation summary (Wave 4)

- **Critical validation (audit 31):** all 16 normalized Critical rows revalidated → **16 Validated**, 0 false positives, 0 unverified. Raw rows map to 13 minimal / 11 broad distinct clusters. No new `W4-CRIT` findings. `E-01` is the weakest Critical; `18-ME-10`/`17-MP-02` is a Critical-promotion recommendation (audit 31) that audit 32 does not apply — recorded, count unchanged.
- **Major validation (audit 32):** all 78 normalized Major rows → 70 Validated, 5 Partially validated (`A-29`, `B-05`, `B-17`, `17-MP-03`, `20-INV-05`), 0 false positives, 3 Duplicate (`D-02` newly flagged = `20-INV-02`, `E-05`, `16-GAP-04`), 0 unverified. `D-07` normalized Major→**Medium**; `A-29` is a bundle whose Major component is `13-FT-03`; `W3-FND-05` is a residual synthesis.
- **Paper gap hunt (audit 33):** no new Critical/Major/Medium; 7 new Minor `W4-PAPER-01`–`07` (3 independent, 4 extensions).
- **Mirror gap hunt (audit 34):** 7 new `W4-MIR` (3 Medium, 4 Minor); `17-MP-10` partially validated; `17-P-73` periods corrected.
- **Numeric validation (audit 35):** no new Critical/Major/Medium; 1 new Minor `W4-NUM-01`; prior errata and known non-errors confirmed.
- **Public-claim audit (audit 37):** C-01–C-22 → 17 Validated, 5 Partially validated; 9 new uncovered-claim findings (1 Major `W4-PUB-03`, 4 Medium, 4 Minor) plus duplicates/qualifications; 9 audit-QA corrections.
- **Updated normalized register:** **347 active rows — 16 Critical / 78 Major / 134 Medium / 119 Minor** (raw row counts; overlap caveat). Full consolidation and errata: [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md).

---

## 11. Fifth-wave deep audit summary (Wave 5)

- **Provenance/source (audit 38):** eight missing X statuses archived (`1995011430429724895`, `2127144336290979994`, `2001231538495861127`, `2001235361352327336`, `2001235567531766130`, `2001238052916879571`, `2001897790176460855`, `2006394514479730765`); ASCE report and NIST NCSTAR 1-3B reopened; other sources search-confirmed; claim register provenance corrected.
- **Deep equations (audit 39):** `checks/verify_wave5_deep.py` confirms existing Eq. (147), coupling, dimension, Appendix C, mode-spectrum, `8/e^7`, and Compton checks; no new equation/model defect.
- **Residual mirror (audit 40):** 4,199 rows parsed; 158 technical-keyword clusters screened; new findings `W5-MIR-01` (Medium), `W5-MIR-02`, `W5-MIR-03` (Minor).
- **Updated normalized register:** **350 active rows — 16 Critical / 78 Major / 135 Medium / 121 Minor** (raw row counts; overlap caveat). Full consolidation: [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md).

---

## 12. Sixth-wave exhaustive audit summary (Wave 6)

- **Mirror (audit 41):** all 4,199 rows and 242 technical-topic clusters screened; 135 previously uncited clusters triaged; new findings `W6-MIR-01` (Medium), `W6-MIR-02` (Medium), `W6-MIR-03` (Medium), `W6-MIR-04` (Minor).
- **Media/citations (audit 42):** 66 images from all 41 paper-adjacent clusters OCRed; no new artifact finding. `[21]` resolved to Myrvold SEP (rev. 2022); `[77]` to Khrennikov, *Found. Phys. Lett.* 19:299–319 (2006).
- **Updated normalized register:** **354 active rows — 16 Critical / 78 Major / 138 Medium / 122 Minor** (raw row counts; overlap caveat). Full consolidation: [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md).

---

## 13. Seventh-wave residual-gap audit summary (Wave 7)

- **Operator basis (audit 43):** independent dimension-6 examples show the claim that every surviving term contains a gradient is false under the paper's own dimensions (`W7-OP-01`, Minor); the 7/4/3 count is unreproducible without missing selection rules. No new Critical/Major finding.
- **Action prefactor:** Eq. (80)'s Wheeler–Feynman coefficient is consistent with the standard symmetric direct-action normalization; distributional caveats remain.
- **Open gaps:** `[76]` remains closed-access; Figure 4/5 exact provenance, X root video, and mirror “3.6%” formula remain unresolved; all tracked in [`OPEN_GAPS.md`](OPEN_GAPS.md).
- **Updated normalized register:** **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts; overlap caveat). Full consolidation: [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md).

---

## 14. Eighth-wave source-closure summary (Wave 8)

- **Figure 5 (audit 44):** matched to the NOIRLab/NSO Kitt Peak FTS solar-spectrum image (N.A. Sharp, NOAO/NSO/Kitt Peak FTS/AURA/NSF); the paper omits credit. Confirms existing `13-FT-05`, no new row.
- **X root video:** transcription identifies a third-party Arvin Ash explainer; it is contextual, not author narration or derivation. No new row.
- **Inner consistency:** citation and equation cross-reference scan found no out-of-range reference.
- **Open gaps:** remaining items are access-limited or absent author data; tracked in [`OPEN_GAPS.md`](OPEN_GAPS.md).
- **Updated normalized register:** **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts; overlap caveat). Full consolidation: [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md).

---

## 15. Ninth-wave source-closure and claim-completeness summary (Wave 9)

- **Figure 4 source (audit 45):** exact match to the graph on p. 820 of Kamerlingh Onnes, *Comm. Phys. Lab. Leiden* No. 124c (1911), KNAW Proc. 14 II, 818–821; confirms existing `13-FT-04`.
- **3.6% formula:** recovered image is the classical thin-core vortex-ring energy \(E \simeq \frac12\rho\Gamma^2R[\ln(8R/a)-C]\); no parameter definitions or substitution produce 3.6%. Existing `20-INV-13`/`W4-PUB-09` covers it; `8/e^7` remains the known 0.03% coincidence.
- **Peacock `[38]` / Bohm `[7]`:** Peacock thesis body retrieved and confirms `15-CIT2-02`; Bohm 1951/1955 printing verified.
- **Inner-claim completeness:** all eight abstract claims map to existing findings; 256 equations, 76 sections, 22 public claims accounted for; no out-of-range citation/equation reference.
- **Updated normalized register:** **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts; overlap caveat). Full consolidation: [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md).

**One-line disposition:** Keep as a documented, self-refuting case study in overclaimed classical reconstruction; do not cite as an established derivation, do not repeat the fine-structure “solution,” and require an explicit soliton solution plus independent expert review before any physics claim is treated as more than a conditional conjecture.
