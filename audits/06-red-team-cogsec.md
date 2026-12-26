# 06 — Red-Team Review, Claim–Evidence Audit, and Source Credibility Evaluation

**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461, DOI `10.5281/zenodo.18109461`, 104 PDF pages. Companion public claims: X `@cirnosad` and Bluesky mirror `@cirnosad.bsky.social`.
**Review date:** 2026-12-24. **Review type:** defensive, artifact-level adversarial assurance. No person-level intent, protected trait, identity, or mental state is inferred.
**Evidence captured in:** `sources/cirnosad-claims.md` (claim register C-01–C-22), `sources/zenodo-18109461-layout.txt`, `sources/zenodo-18109461-draft.pdf`, `sources/x-2001336739877830780-fxtwitter.json`, `sources/x-cirnosad-profile-fxtwitter.json`, `sources/cirnosad-bsky-posts.jsonl`, `sources/zenodo-18109461-metadata.json`.

**Evidence labels:** `[OBSERVED]` directly quoted or seen in a supplied source or live fetch; `[DERIVED]` this review's calculation or logic; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` could not be checked.

**Scoring note:** Exploitability and impact are analyst estimates against the modeled adversary, not measurements. Two reviewers could reasonably move a score by one point and, at a band boundary, change a band. Priority bands: CRITICAL ≥15, HIGH 9–14, MEDIUM 4–8, LOW <4.

---

## 0. Bottom-line verdict

| Question | Verdict | Basis |
|---|---|---|
| Treat the artifact as an **established physics derivation**? | **NO-GO** | Four inherent CRITICAL findings: derivation depends on post-hoc calibration `χ = ℏ`; no soliton constructed; uniqueness claim contradicts the paper's own admissions; the model is unfalsifiable as presented. |
| **Share or amplify the specific public claim** (“fine structure mystery solved”, “proven / no postulates”)? | **NO-GO** | The public α claim is contradicted by the paper's own Appendix C (p. 97) and is numerically not reproduced at the stated `alpha_core = 1.615`; the “no postulates” claim is contradicted at pp. 26 and 53. |
| Share the artifact for **critical study**? | **GO-WITH-CONDITIONS** | Only with a pinned caveat that it is an unrefereed speculative preprint, scope-excluded for spin/gravity/Dirac, and that Appendix C rejects the ring-vortex α model. Never present it as a validated result. |
| Confidence in this assessment | **Medium overall** | High for document contradictions and arithmetic; Medium for source reliability (partial X timeline, no peer-review record); Low for intent (deliberately not assessed). |

**Headline numeric checks performed (`[DERIVED]`):**

- Solving the publicly posted `1 = 8π α (ln(8/α) − 1.615)` gives `α = 0.00741040`, i.e. `1/α = 134.946`, which is **+1.55% above** CODATA α (`1/137.036`), not within 1.2%. Varying `alpha_core` from 1.5 to 2.0 moves α from −1.05% to +11.48% relative to CODATA, not “−3% to +7%”.
- `8/e^7 = 0.00729506`, which is 0.0315% below CODATA α — the source of the “0.03%” post; the author himself says “The 7? I have no idea. Maybe it's just a coincidence” (C-10).
- The rest-frequency average `123.7 ± 3.9 EHz` is 0.114% above the CODATA-derived 123.559 EHz (0.036σ of the quoted error). That is a consistency check of Compton kinematics, not an independent validation of the framework.

---

## 1. Artifact map (target set for the red team)

| ID | Type | Load-bearing claim / assumption / dependency / trust boundary | Location | Evidence / status |
|---|---|---|---|---|
| A-01 | Claim | “The derivation of the Schrödinger equation, the Planck relation, the de Broglie relation, the Klein–Gordon equation and the London equation… without the introduction of quantum postulates.” | p. 1 abstract; pp. 4, 88–90; C-12 | `[OBSERVED]` |
| A-02 | Claim | The electron is “the sole physically and logically permissible ontology”, a vortex soliton of the nonlinear medium near the Schwinger limit. | p. 1 abstract; pp. 9–19; C-17 | `[OBSERVED]`; presented as process-of-elimination result |
| A-03 | Claim | `χ ≡ E0/ω0` is an intrinsic ratio; `E = χω`, `p = χk` follow from Lorentz invariance alone. | pp. 23–26, Eqs. (14), (29)–(31) | `[OBSERVED]`; algebra conditional on coarse-graining admission p. 25 |
| A-04 | Assumption / calibration | `χ` is subsequently identified with `ℏ`: “χ matched to ℏ in the final step” (p. 26); “χ = ℏ and g1 = 2q/ℏ are determined experimentally” (p. 53). | pp. 26, 53; line 2525 | `[OBSERVED]` — **direct contradiction of “derivation” framing** |
| A-05 | Claim | “Most general second-order Lagrangian” plus gauge invariance and internal consistency uniquely yields London and Klein–Gordon; nonrelativistic limit yields Schrödinger. | pp. 37–57, esp. pp. 43–44, 51–53 | `[OBSERVED]` — paper itself concedes cutoff is “mainly heuristic” (p. 44) and uniqueness “must continue to dimension ∞” (p. 51) |
| A-06 | Assumption / gap | A nonlinear and **nonlocal** restorative force is required; “the true ontic Lagrangian must be nonlocal” (p. 43); nonlocality is “described but not prescribed” (p. 89); “Possibly non-causal at least at the length scale of the electron” (p. 86 fn. 64). | pp. 20, 34, 43, 86–87, 89 | `[OBSERVED]` — unspecified kernel |
| A-07 | Gap admitted | “Now one objection might be that a soliton solution was never actually produced. Fair, but unreasonable.” | p. 89 | `[OBSERVED]` — no field configuration, parameters, or numerical solution |
| A-08 | Scope exclusion | “Spin has not been accounted for at all, as a way to control scope”; gravity is likewise outside the paper's remit; Klein–Nishina and Dirac are not derived. | pp. 4–5, 15, 86, 89 | `[OBSERVED]` — contradicts public C-17/C-19 |
| A-09 | Claim / measurement | Rest frequency `ω0` is measurable independently of `ℏ`; “The measurement needs no ℏ, no mass, no quantum postulates: only the speed of light and a wavelength.” | pp. 1, 84–87, Eq. (238) | `[OBSERVED]`; body calls the estimate “crude” (p. 84) |
| A-10 | Claim / dependency | Data extraction of `ω0` uses three selected Compton rows (Cs-137 at 90° and 120°, Tl-208 at 180°) and computes `123.7 ± 3.9 EHz`; Table 2 compares to CODATA 2022 using `ℏ` and `m_e`. | pp. 84–85, Tables 1–2 | `[OBSERVED]`; selection admitted: “picked for purely demonstrative purposes” |
| A-11 | Claim | Fine-structure origin / toy ring-electron model. Appendix C concludes: “The toy ring electron theory must be rejected as physically impossible on geometric grounds.” | pp. 93–98, quote p. 97; public C-01–C-03, C-09 | `[OBSERVED]` — self-rejection; public headline still says “solved” |
| A-12 | Claim | Photons are not ontic entities; antibunching is explained by source/detector dynamics and PCSFT-type classical fields. | Appendix A, pp. 91–92 | `[OBSERVED]`; heterodox and contested in cited literature |
| A-13 | Claim | Bell's theorem is not relevant because the framework is explicitly nonlocal; hidden variables are not beneath the field ontology. | Appendix B, p. 92 | `[OBSERVED]` — commits to nonlocal realism |
| A-14 | Assumption | Lorentz invariance; “reality is real” realism; charge and energy conservation; effective `U(1)` symmetry; homogeneity/isotropy; second-order Lagrangian (no Ostrogradsky ghosts); single phase frequency (fundamental, not breather); discrete charge; “low order” cutoff at dimension 4. | pp. 4, 16, 24–26, 37, 43–44, 88 | `[OBSERVED]`; several are substantive ontological assumptions, not “no new physics” |
| A-15 | Dependency | Kelvin thin-ring vortex formula (p. 95); NLSE core constant `alpha_core = 1.615` from BEC literature (p. 97); Schwinger-limit field strength (experimentally unreached); three Compton datasets [71], [72]; CODATA 2022 values (p. 85). | pp. 85, 95, 97 | `[OBSERVED]` |
| A-16 | Trust boundary | Self-published Zenodo preprint, pseudonymous author, no affiliation, no licence specified in Zenodo metadata, no peer review located; X root text differs from the mirror's earlier `[OUTDATED]` snapshot, and edit history is unavailable; Bluesky account is a third-party mirror “reposted with permission”; “private peer reviewers” unnamed (p. 99). | Zenodo metadata; capture notes; p. 99 | `[OBSERVED]` (metadata, mirror description, current X text); `[UNVERIFIED]` edit history/live X thread |
| A-17 | Public claim | “History is made: Fine structure mystery solved?”; “solved an outstanding question in physics: the origin of the fine structure constant”; “I found a robust source and it works even with some tuning within −3% to 7%.” | X status 2001336739877830780 (C-01); mirror `3mai4rsdxm22o` (marked `[OUTDATED]`) | `[OBSERVED]` |
| A-18 | Public claim | “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias”; “it was checked by 10 different instances of the highest powered LLMs”; “the LLM (Opus 4.5) actually corrected me.” | C-04; X root post | `[OBSERVED]` — LLM consensus used as social proof |
| A-19 | Public claim | “The real strength of my paper is I've introduced zero new physics in it… At least that was the case until I found the reason behind the fine structure constant.” | C-08 | `[OBSERVED]` — contradicted by A-04/A-06/A-11 |
| A-20 | Public claim | “I disprove this directly in the paper… deriving it without ‘non-classical’ postulation”; “I have proven it”; “The electron is basically the perfect clock. Once you understand this, all of QM falls out.” | C-13–C-17, C-19 | `[OBSERVED]` — exceeds paper scope (A-08) |

---

## 2. Adversary profile

### AP-1 (primary): Science-adjacent hype amplifier / AI-slop producer
- **Intent:** Convert the artifact into high-engagement “physics solved” content that builds reach, authority, or revenue; may also have ideological sympathy for heterodox science. Wants the artifact to produce a simple, shareable victory narrative.
- **Capability and resources:** LLM-assisted summarisation and image/text generation; basic familiarity with physics headlines; no need to understand the derivations. Can exploit the existing public post, the 104-page PDF's professional appearance, and the “checked by 10 LLMs” line.
- **Access:** Public X/Bluesky posts, Zenodo abstract, PDF; the artifact's entry points are the headline, abstract, and social proof. Trust boundary: readers who treat a Zenodo DOI and LLM consensus as peer review.
- **Risk tolerance:** High. Retractions and corrections travel far more slowly than the original claim; a “beautifully wrong” result still farms engagement.

### AP-2 (primary counter-case): Bad-faith debunker / heterodox-physics contrarian
- **Intent:** Discredit the author or the entire heterodox-physics space by using the weakest public claims (fine-structure numerology, conspiracy rhetoric, self-admitted errors) as a proxy for the whole artifact.
- **Capability and resources:** Screenshotting and quote-mining; basic numerical checking; familiarity with standard QFT/quantum pedagogy. Moderate effort, no special access.
- **Access:** Public thread, replies, Appendix C, the ABC claim register. May exploit the difference between the root post and the paper.
- **Risk tolerance:** High; context and later corrections can be ignored in a short post.

### AP-3 (alternative): Sincere under-resourced student / independent researcher
- **Intent:** Understand or extend an ambitious unified picture, or find a tractable route into “foundations”.
- **Capability:** Moderate-to-low; likely to trust the author's self-correcting process and “LLM-checked” statements; may not check 104 pages.
- **Access:** Public preprint only.
- **Risk tolerance:** Low personal exposure, but high vulnerability to V-08/V-14. This model is the main reason to correct the public record rather than merely rebut a bad-faith debunker.

### AP-4 (alternative): Preprint-mill / novelty citer
- **Intent:** Cite the paper as a source of a “first-principles” result to support an unrelated framework, without verifying the paper's own rejection of the model.
- **Capability:** Can copy the title claim and DOI; low effort.
- **Access:** Public Zenodo metadata and PDF.
- **Risk tolerance:** Medium. (See observed downstream citation in §5.2.)

---

## 3. Attack-surface probes (logical, operational, technical, informational, reputational)

| Probe | Dimension | Map ref | Result | Evidence | Finding |
|---|---|---|---|---|---|
| P-L1 | Logical | A-03 | **No finding** on the algebra of Eqs. (29)–(31) *conditional on* accepting the coarse-grained proportionality assertion at p. 25. The step `E/ω = p/k = χ` is internally consistent once that is granted. | p. 25: “averaging preserves proportionality, yielding P^µ = χK^µ” | — |
| P-L2 | Logical | A-04/A-14 | Calibration disguised as derivation: `χ` is introduced as a derived ratio, then “matched to ℏ in the final step”; `g1` is likewise determined experimentally. | p. 26; p. 53 | V-02 |
| P-L3 | Logical | A-06/A-07 | No solution, no kernel, no parameters. Existence is asserted from “realism” rather than constructed. | p. 89 | V-03 |
| P-L4 | Logical | A-05 | Uniqueness contradicts the paper's own admissions: dim-6 has 3 free parameters; uniqueness needs dim ∞; cutoff is heuristic. | pp. 43–44, 51–53 | V-04 |
| P-L5 | Logical | A-01/A-06 | No discriminating prediction; unspecified nonlocal dynamics can absorb anomalies. | pp. 89, 91–92, 97–98 | V-07 |
| P-L6 | Logical | A-11 | The headline α claim is not merely unverified; the paper rejects its ring-vortex basis. | p. 97 | V-01 |
| P-O1 | Operational | A-09/A-10 | The measurement route reduces to algebraically inverting the Compton shift; three rows selected; angle errors not propagated. | pp. 84–85; Table 1 | V-06, V-12 |
| P-O2 | Operational | A-10 | No full dataset, analysis code, or selection log supplied; “picked for purely demonstrative purposes”. | p. 85 | V-12 |
| P-O3 | Operational | A-06/A-07 | Cannot replicate or simulate the model without the nonlocal kernel and a candidate soliton. | p. 89 | V-03 |
| P-O4 | Operational | A-16 | **No finding:** Zenodo record and PDF are accessible; metadata (record id, date, DOI) is consistent with the captured PDF (`[OBSERVED]` capture notes + metadata). | `zenodo-18109461-metadata.json` | — |
| P-T1 | Technical | A-05/A-06 | No model artifact, numerical solver, or code; uniqueness proof is asserted partly manually and partly by unspecified “software”. | p. 52: “software was developed” (not released) | V-04 |
| P-T2 | Technical | A-10 | Error propagation: the reported ±3.9 EHz is the sample SD of three values (computed 3.97 from unrounded values; 3.95 from the paper’s rounded 122.1/128.2/120.8); angular uncertainties (90 ± 5°, 120 ± 5°) and possible selection bias are not propagated. | pp. 84–85; `[DERIVED]` | V-12 |
| P-T3 | Technical | A-18 | LLM agreement is unverifiable (no prompts, model versions, or transcripts for the “10 instances”); used as validation rather than as a tool log. | C-04; X root | V-08 |
| P-T4 | Technical | A-16 | Current X root text differs from the mirror's earlier `[OUTDATED]` snapshot; edit history unavailable; mirror labels older versions `[OUTDATED]`. | capture notes; C-01/C-02 | V-15 |
| P-I1 | Informational | A-17/A-11 | Quotable “History is made… solved” survives while the paper rejects the model; a debunker can quote both without context. | C-01 vs p. 97 | V-01, V-11 |
| P-I2 | Informational | A-01/A-20 | “No postulates” and “proven” frame the artifact as a solved paradigm; this is false to the paper's own limitations. | pp. 1, 26, 53; C-13–C-16 | V-02, V-05 |
| P-I3 | Informational | A-19 | “Zero new physics” contradicts the introduced χ, nonlocality, ontic wavefunction, and hidden-variable structure. | C-08; pp. 43, 92 | V-09 |
| P-I4 | Informational | A-17/A-20 | Conspiracy/hidden-knowledge framing (“physics was hijacked at Solvay”; “they scare students away”) offers a pre-built persecution narrative. | C-11, C-20; pp. 15–16, 99 | V-10 |
| P-I5 | Informational | A-16/A-17 | Downstream citation laundering: a third-party Zenodo paper cites Korobochka as having “derived an exact analytic expression for the fine structure constant α from first principles” and renames it “Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics.” | Zaiken, *Casimir-Driven Vacuum Energy Resonance…* (Zenodo 18129852, 2 Jan 2026), PDF lines 66–67 and ref. [6] (lines 139–140); `[OBSERVED]` | V-14 |
| P-I6 | Informational | — | **No finding:** no coordinated inauthentic amplification or bot network was observed in the supplied capture. (X timeline is login-walled; this is a bounded no-finding.) | capture notes | — |
| P-R1 | Reputational | A-16 | Source-presentation risk: 104-page PDF with 82 references and an epilogue resembles a finished research programme, but is self-published, pseudonymous, and unrefereed; “private peer reviewers” are unnamed. | p. 99; metadata | V-14 |
| P-R2 | Reputational | A-11/A-20 | Reputational spillover: the weakest claims give bad-faith debunkers a hook to dismiss all heterodox physics; the artifact's own later walk-backs are not consolidated. | C-01–C-11 | CH-01 |
| P-R3 | Reputational | — | **No finding:** no evidence of plagiarism or fabricated data was found in the reviewed material. (Not an exhaustive originality or integrity audit.) | review scope | — |

---

## 4. Vulnerability catalog

### 4.1 Ranked catalog (priority = exploitability × impact)

Impact is scored against the artifact's stated goal of establishing a classical-soliton re-derivation and against public-understanding harm if amplified; it is not a judgment about the author.

| ID | Dimension | Vulnerability | Map ref | Exploit path (adversary capability required) | Exp. | Impact | P | Band | Inherent / Remediable |
|---|---|---|---|---|---|---|---|---|---|
| V-01 | Informational / Logical | Headline fine-structure claim is self-refuted by the paper and not reproduced at stated parameters. | A-11, A-17 | Any reader can juxtapose C-01 with p. 97; a numerate debunker can solve the posted equation (no special access). | 5 | 5 | 25 | **CRITICAL** | Remediable (retract; residual archived copy) |
| V-02 | Logical | “No quantum postulates” while `χ` is calibrated to `ℏ` and `g1` fixed experimentally. | A-04, A-05 | Quote p. 26 “matched to ℏ” and p. 53 “determined experimentally” against the abstract; requires only reading. | 4 | 5 | 20 | **CRITICAL** | **Inherent** to claim as framed; remediable only by re-scoping the paper |
| V-03 | Logical / Operational | No soliton constructed; nonlocal kernel unspecified. | A-06, A-07 | Quote p. 89; a technical reviewer asks for the model, gets none; replication impossible. | 4 | 5 | 20 | **CRITICAL** | **Inherent** |
| V-04 | Logical | Uniqueness claim contradicted by the paper's own dim-6 free parameters, dim-∞ requirement, heuristic cutoff. | A-05 | Cite pp. 51–52 against the abstract's “unique” language. | 3 | 5 | 15 | **CRITICAL** | **Inherent** to the “unique” claim |
| V-05 | Informational | Public claims exceed paper scope: Dirac equation, “all of QM”, perfect clock. | A-08, A-20 | Quote C-17/C-19 against pp. 4–5, 86, 89. | 4 | 4 | 16 | **CRITICAL** | Remediable |
| V-06 | Operational / Technical | “Rest frequency measurable independently of ℏ” is a three-row demonstration that uses CODATA `ℏ`/`m_e` and matches CODATA to 0.11%. | A-09, A-10 | Recompute Table 1–2; point out the result is built into Compton kinematics. | 4 | 4 | 16 | **CRITICAL** | Remediable (re-hedge) |
| V-07 | Logical | Unfalsifiable/non-predictive structure: derived equations are known, nonlocal kernel absorbs deviations. | A-01, A-06 | Ask for one parameter-free novel prediction; none exists; answer is “described but not prescribed”. | 4 | 4 | 16 | **CRITICAL** | **Inherent** |
| V-08 | Informational | LLM agreement and “10 instances” used as validation; no logs. | A-18 | Quote C-04 + X root; point to unverifiability and rationalised dissent (“QED bias”). | 5 | 4 | 20 | **CRITICAL** | Remediable (remove; cannot un-ring) |
| V-09 | Informational / Logical | “Zero new physics” contradicts introduced χ, nonlocality, ontic wavefunction, hidden-variable structure. | A-19, A-06 | Quote C-08 alongside pp. 43, 92; charge of having “smuggled” assumptions. | 4 | 4 | 16 | **CRITICAL** | Remediable (retract phrase) |
| V-10 | Informational / Reputational | Conspiracy/hidden-knowledge framing lowers source credibility and supplies a persecution narrative. | A-17, A-20 | Quote C-11/C-20; frame as unorthodox grievance rather than physics. | 3 | 4 | 12 | **HIGH** | Remediable |
| V-11 | Informational | Retraction lag / timeline inconsistency: root headline live; walk-backs in replies/mirror; “chapter 11” never appeared. | A-17, A-11 | Side-by-side timeline (C-01 → C-06 → C-07 → C-10 → p. 97). | 4 | 4 | 16 | **CRITICAL** | Remediable (persistent correction) |
| V-12 | Technical | Selected three-point dataset; selection admitted; angular errors ignored; sample SD 3.97 reported as 3.9. | A-10 | Ask for full data and error model; replicate Table 1. | 4 | 3 | 12 | **HIGH** | Remediable |
| V-13 | Informational | Numerology “0.03%” and `8/e^7` with unexplained 7; author self-calls it coincidence. | A-11, C-09/C-10 | Quote “The 7? I have no idea. Maybe it's just a coincidence”; use as emblem of pattern-seeking. | 4 | 3 | 12 | **HIGH** | Remediable (label as coincidence) |
| V-14 | Reputational | Preprint format/authority mimicry; unnamed “private peer reviewers”; downstream citation laundering. | A-16, A-17, P-I5 | Cite as “first principles” without checking Appendix C (observed). | 4 | 3 | 12 | **HIGH** | Mostly inherent (self-publication); remediable by disclosure/correction |
| V-15 | Technical | Third-party mirror is not independent; X edit history unavailable; partial capture. | A-16 | A defender misreads mirror posts as independent corroboration; an adversary claims “author already retracted” without evidence. | 3 | 2 | 6 | **MEDIUM** | Inherent to evidence access; remediable by archiving |
| V-16 | Logical | Direct algebra of Eqs. (29)–(31) is unobjectionable conditional on the coarse-graining step. | A-03 | **No finding recorded as a vulnerability** — noted to avoid overstating the critique. | 1 | 1 | 1 | **LOW** | — |

### 4.2 Mitigations and adversary re-test (CRITICAL and HIGH)

| ID | Mitigation | Re-test against AP-1/AP-2 | Residual |
|---|---|---|---|
| V-01 | Pin an explicit retraction: “Appendix C rejects the toy ring-vortex model; the fine-structure result is withdrawn; at the posted `alpha_core = 1.615` the equation gives `1/α = 134.95`, not 1.2%.” | Debunker still screenshots the archived root; fix bounds new readers only. | High until the original is deleted/corrected everywhere. |
| V-02 | Re-scope the paper and abstract: “conditional reconstruction of spinless quantum mechanics from an assumed classical soliton with `χ` calibrated to `ℏ`”; remove “without postulates”. | “Still calibration” attack is defused by explicit labeling; holds only if every derivation step marks empirical inputs. | Medium (title/abstract can be edited; archived claims persist). |
| V-03 | Publish the explicit nonlocal kernel and a numerical existence/stability solution, or state in the abstract: “no soliton solution constructed; existence conjectural”. | Adversary's p. 89 quote loses force if the abstract states it first; an abstract alone does not supply the missing model. | High until a model exists. |
| V-04 | Drop “unique” for KG/Schrödinger and state “conditional on a dimension-4 cutoff, with three unconstrained dimension-6 parameters omitted”. | The pp. 51–52 contradiction is neutralised only by downgrading the claim; holds if done transparently. | Medium. |
| V-05 | Correct C-17/C-19: no Dirac derivation, no spin, no gravity; scope is spinless non-relativistic QM reconstruction. | Debunker can still use archived posts; correction limits good-faith spread. | Medium. |
| V-06 | Reanalyse full Compton data with angle errors; state the exercise is a kinematic consistency check, not independent validation; remove “proves measurable independently of ℏ” from the abstract (keep the modest pp. 84–87 demonstration). | “Built into Compton” objection is answered by re-scoping; holds if the claim is limited to “kinematically measurable in principle”. | Low–Medium. |
| V-07 | State one concrete parameter-free prediction or discriminating deviation (e.g. a specified nonlocal kernel signature) and commit to a test. | Without such a prediction the adversary's “unfalsifiable” charge is not met; a vague promise does not hold. | High until a prediction exists. |
| V-08 | Delete LLM-agreement claims; if any model interaction is retained, publish prompts/outputs and treat them as tool logs, not evidence. | Archived posts remain; new readers see a correction. | Medium. |
| V-09 | Retract “zero new physics”; list the introduced assumptions (χ, nonlocality, ontic wavefunction, nonlocal hidden variables, effective U(1)). | “No new physics” and “Bohmian” cannot be quoted together if retracted. | Medium. |
| V-10 | Remove conspiracy framing; issue a short epistemic-posture correction. | Archived posts remain; long-term reputational repair only. | Medium–High. |
| V-11 | Publish a dated correction and timeline note; link the Appendix C rejection from every public α post. | The original “History is made” root still exists; correction is a partial fix. | Medium. |
| V-12 | Release full dataset, selection criteria, and error propagation; use more than three rows. | A reanalysis is reproducible; holds if data released. | Low. |
| V-13 | Label `8/e^7` plainly as a numerical coincidence; no theoretical claim. | Already largely self-labelled; residual is low unless amplified by third parties. | Low. |
| V-14 | State “unrefereed preprint” prominently; name any peer reviewers or state none; correct the downstream Zaiken citation that misstates the title/result. | Third-party citation laundering persists until corrected; disclosure reduces new occurrences. | Medium–High. |

### 4.3 Compounding chains

| Chain | Sequence | Worst outcome | Re-band |
|---|---|---|---|
| **CH-01 (headline collapse)** | V-01 (solved α post) → V-11 (walk-backs scattered) → V-13 (0.03% numerology) → AP-2 quotes all three to dismiss the entire heterodox programme. | Any future nonstandard result is tainted by association; the artifact's own self-correction becomes evidence of unseriousness. | **CRITICAL (25)** |
| **CH-02 (unfalsifiability loop)** | V-02 (calibration as derivation) + V-04 (uniqueness contradicted) + V-03 (no soliton) + V-07 (no prediction) → every objection is answered by “demanding a soliton solution is unfair” (p. 89). | The claim cannot be evaluated, replicated, or falsified; it is not a scientific claim in its present form. | **CRITICAL (20)** |
| **CH-03 (AI-slop amplification)** | V-08 (LLM agreement) + V-05 (scope creep) + V-14 (preprint format) + downstream citation → AI/hype channels report “proven”; third-party papers cite “exact first-principles derivation”. | Public record gains false citations; readers treat an unrefereed conjecture as settled. | **CRITICAL (20)** |
| **CH-04 (empirical anchor overreach)** | V-06 (independent-ℏ claim) + V-12 (three selected rows) → the one “experimental” section is presented as validation for the whole edifice. | Supporters point to a 0.11% match that is algebraic, not a test of the soliton hypothesis. | **HIGH (16)** |
| **CH-05 (posture contradiction)** | V-09 (“zero new physics”) + V-10 (conspiracy) + C-19 (Dirac/aether claim) → both supporters and debunkers can frame the author as an unorthodox grievance figure rather than a physicist. | Reputational spillover; good-faith engagement becomes harder. | **HIGH (12)** |

### 4.4 Adversarial narrative

**Adversary AP-2 (debunker), in their voice:**

> “The author announces to 139,000 followers ‘History is made: Fine structure mystery solved?’ — and then the paper itself, Appendix C, page 97, says ‘The toy ring electron theory must be rejected as physically impossible on geometric grounds.’ The same week he writes ‘There's are two really stupid errors in this equation’ and ‘The 7? I have no idea. Maybe it's just a coincidence.’ And the headline formula, at his own `alpha_core = 1.615`, gives 1/134.95, not 1/137.036 — 1.55% off, not 1.2%. This is not a solved mystery; it is a solved exercise in numerology.
>
> Then look at the alleged derivation. Page 26: ‘χ matched to ℏ in the final step.’ Page 53: ‘χ = ℏ and g1 = 2q/ℏ are determined experimentally.’ This is calibration, not derivation. Page 89: ‘a soliton solution was never actually produced.’ Page 51: for uniqueness ‘the analysis… must continue to dimension ∞, because the dimensional argument was purely heuristic.’ Page 52: three new free parameters. And the missing nonlocal force is ‘described but not prescribed.’ So the theory cannot be computed, cannot be checked, and cannot fail. If a 104-page PDF with 82 references can be called a derivation, the word has no meaning.”

**Adversary AP-1 (amplifier), in their voice:**

> “Physics is broken — and one independent researcher, using LLMs, has finally fixed it. A 104-page Zenodo paper derives Schrödinger, Planck, Klein–Gordon and the fine-structure constant from classical electromagnetism. ‘I have proven it.’ The secret? The electron is a soliton, a perfect clock. Even ten frontier models checked the math. The fine-structure result is accurate to 0.03%! Share it before the establishment buries it.”

**Analyst mitigation (calibrated, defensive):**

1. **Pre-bunk rather than trade quote for quote.** A single pinned, factual correction — “Appendix C rejects the ring model; at `1.615` the formula yields `1/134.95`; the paper constructs no soliton and calibrates χ to ℏ” — removes AP-1's hook and denies AP-2 the claim that the critique is hidden.
2. **Separate the levels.** Treat the artifact as (i) an unrefereed philosophical programme, (ii) a formal conditional derivation with empirical calibration, and (iii) a self-correcting public narrative. Reject “established physics” at level (iii), while allowing a context-dependent, labelled discussion at (i)–(ii).
3. **Refuse the persecution frame.** Do not adopt the “suppressed knowledge” vocabulary; emphasize that standard quantum mechanics' predictive success is not in dispute and that the paper explicitly says “no new results have been derived, just a restructuring” (pp. 89–90).
4. **Demand the discriminating artifact.** The only durable rebuttal to both AP-1 and AP-2 is a specified nonlocal kernel, a constructed stable soliton, and one parameter-free prediction that differs from standard physics. Until then, “NO-GO as established” is the defensible position.

---

## 5. Claim–evidence audit

### 5.1 Public claim–evidence mapping

| ID / source | Claim (exact excerpt) | Paper evidence offered | Verdict | Severity | Correction / reframing |
|---|---|---|---|---|---|
| C-01 (17 Dec 2025, X root) | “History is made: Fine structure mystery solved?”; “My model may have solved… the origin of the fine structure constant.” | None in paper; Appendix C rejects the ring-vortex toy model (p. 97). Public formula gives 1/134.95 at `alpha_core = 1.615` (`[DERIVED]`). | **Overclaim / unsupported** | High | Withdraw. State: “A ring-vortex toy model was explored and rejected in Appendix C; no fine-structure derivation exists in the paper.” |
| C-02 (21 Dec 2025) | “got me within 1.2% of the fine structure constant by solving… `1 = 8 * pi * alpha (Log_e(8/alpha) - alpha_core)` Where alpha_core is 1.615”; “All LLMs… agree with the math.” | The implicit equation is equivalent to Appendix C Eq. (254) with `β=κ=1, γ=2, δ=1.615, m_pred/m=1`; the stated 1.2% precision is not reproduced, the paper rejects the toy model (p. 97), and LLM agreement is not independent evidence (`[DERIVED]`). | **Overclaim / unsupported** | High | Correct the calculation and the provenance of `1.615`; remove the LLM-agreement sentence; state that the toy model was rejected. |
| C-03 (21 Dec 2025) | “It was a ROBUST value… alpha_core from 1.5–2, the values… only changed between −3% to +7%.” | Not in paper; our sweep gives −1.05% to +11.48% (`[DERIVED]`). | **Overclaim / unsupported** | High | Report the actual sweep with the exact equation and normalization. |
| C-04 (21 Dec 2025) + X root | “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias”; “checked by 10 different instances of the highest powered LLMs.” | No prompts, outputs, or logs; no independent expert review. | **Unsupported** (LLM-agreement-as-evidence) | High | Delete as evidence. If retained, publish logs and label as exploratory tool use, not validation. |
| C-05 / C-06 (21 Dec 2025) | “This will be in chapter 11”; then “I may have to revise the conclusion (there's a free variable… a 2pi factor that is odd)… It will be in the appendix rather than the chapters.” | Appendix C, not a chapter; paper rejects the model. | **Shifting target** | Medium | State the final status plainly: model rejected, not a chapter result. |
| C-07 (22 Dec 2025) | “There's are two really stupid errors in this equation. Ugh. You'll see in the paper.” | No public erratum linked to the original root; Appendix C is the only final treatment. | **Unresolved correction / retraction lag** | Medium | Pin an erratum to the root post. |
| C-08 (22 Dec 2025) | “The real strength of my paper is I've introduced zero new physics in it… At least that was the case until I found the reason behind the fine structure constant.” | Paper introduces χ, a nonlocal nonlinear force, an ontic wavefunction and explicit nonlocal realism (pp. 43, 89, 92); Appendix C rejects the α claim. | **Overclaim / internal contradiction** | High | Withdraw “zero new physics”; list introduced assumptions; repeat that the α model was rejected. |
| C-09 / C-10 (22 Dec 2025) | “Accurate to 0.03%… The 7? I have no idea. Maybe it's just a coincidence.” `8/e^7`. | Not in paper. `8/e^7 = 0.00729506` = −0.0315% vs CODATA α (`[DERIVED]`); no derivation of “7”. | **Unsupported / self-admitted coincidence** | Medium | Label as a numerical coincidence; no claim of origin. |
| C-11 (22 Dec 2025) | “Either I am the smartest person to have ever lived, or there's a conspiracy in physics to suppress *understanding*… Trust me, bet on the latter.” | No evidence; not a technical claim. | **Unsupported** (rhetorical) | Medium | Remove; retract the conspiracy framing. |
| C-12 (1 Jan 2026) | “The derivation of the Schrödinger equation, the Planck relation… quantum mechanics emerging in the form of the unique low-energy limit of nonlinear electromagnetism under Lorentz invariance.” | Paper abstract (p. 1); conditional derivation, χ calibrated to ℏ (p. 26), nonlocal kernel unspecified (p. 89). | **Overclaim** | High | Say: “a conditional reconstruction under an assumed classical soliton with one calibration constant χ = ℏ.” |
| C-13/C-14/C-15 (15 Jan 2026) | “I have proven it”; “I disprove this directly in the paper… without ‘non-classical’ postulation”; “I prove that it is a required relation for an electron… simply a process of elimination.” | Abstract p. 1; intro p. 4; χ calibration pp. 26, 53; nonlocal kernel missing p. 89. | **Overclaim** | High | “Constructs a conditional derivation that reproduces known equations; it does not prove the soliton ontology or derive the quantum constant.” |
| C-16 (15 Jan 2026) | “the most parsimonious possible derivation of non-interacting QM”; “deriving the Schrödinger equation from scratch.” | §§9–10; admits the cutoff is heuristic (p. 44) and uniqueness would require dimension ∞ (p. 51); acknowledges “no new results… just a restructuring” (pp. 89–90). | **Overclaim / partly underclaim** | Medium | Acknowledge the paper's own “restructuring” statement; limit novelty claim. |
| C-17 (26 Feb 2026) | “The electron is basically the perfect clock. Once you understand this, all of QM falls out.” | Paper: spin omitted (pp. 4–5, 89); gravity omitted; no soliton constructed; no α result. | **Unsupported / overclaim** | High | Restrict to spinless low-energy sector; list exclusions. |
| C-19 (26 Feb 2026) | “deriving the Klein–Gordon/Dirac equation from an aether-like mesh model.” | Paper explicitly says Dirac/Klein–Nishina is out of scope (p. 86) and no aether-like mesh derivation was located. | **Unsupported** | High | Withdraw; no Dirac derivation exists in the paper. |
| C-20 (21 Dec 2025) | “Physics was hijacked at Solvay and a decade before. Lenard was right”; “the entire particle/‘quanta’ fetish is schizophrenic.” | No evidence; polemical framing. | **Unsupported** (rhetorical) | Medium | Remove. |
| Paper abstract p. 1 | “without the introduction of quantum postulates”; “χ… becomes a constant ratio via Lorentz invariance alone”; “rest frequency… measurable independently of ℏ.” | pp. 23–26, 53, 84–87. | **Overclaim** (headline); body is partly hedged (“crude estimate”, p. 84). | High | Move the qualifiers into the abstract and conclusion. |
| Paper p. 89 | “a soliton solution was never actually produced. Fair, but unreasonable.” | Self-admission; no construction anywhere. | **Unsupported** as a demonstration of existence | High | State the existence as a conjecture; “realism” is not a constructive proof. |
| Paper p. 97 / Appendix C | “The toy ring electron theory must be rejected as physically impossible on geometric grounds.” | Internal analysis; ring model rejected. | **Supported** (as a self-limitation) | — | This is the correct scope statement; public claims should match it. |
| Paper p. 52–53 | “3 new independent parameters whose values must be determined experimentally”; “χ = ℏ and g1 = 2q/ℏ are determined experimentally.” | Self-admission. | **Well-supported as a limitation**, but contradicts “unique” and “no postulates”. | High | Reframe the derivation as conditional/calibrated. |

### 5.2 Pattern findings

1. **Systematic confidence amplifier.** “Must”, “unique”, “proves”, “history is made”, “significant and new result” appear alongside admissions of heuristic cutoff and missing soliton. Confidence language is not evidence and is treated as a claim about evidence strength (pp. 1, 26, 51, 89).
2. **Circular calibration presented as derivation.** The central identity `E = χω` is derived conditional on existence of a fundamental soliton, then `χ` is fixed to `ℏ` by experiment. This is a legitimate parameter matching in a phenomenological model, but it is not “deriving quantum mechanics without postulates” (A-04, V-02).
3. **Retraction-lag and partial walk-backs.** The strong root claim remains accessible; walk-backs appear in replies with `[OUTDATED]` labels only on the mirror; the paper's own rejection is in Appendix C. A reader is more likely to see the headline than p. 97 (C-01 vs p. 97; V-11).
4. **LLM agreement treated as validation.** “All LLMs agree”; “10 different instances”; “Opus 4.5 corrected me.” This is an appeal to tool authority/social proof; disagreement is pre-labelled “QED bias” (C-04, X root). No independent expert review was located.
5. **Appeals to hidden knowledge / conspiracy.** “Physics was hijacked at Solvay”; “they scare students away”; “the pedagogy is completely wrong”; “Schwinger knew.” These lower source credibility and make the artifact easier to weaponise (C-11, C-20).
6. **Shifting target.** Sequence: fine structure “solved” and “chapter 11” (17–21 Dec) → free variable, “2pi factor odd”, appendix (21 Dec) → “two really stupid errors” (22 Dec) → “I have to admit defeat” (22 Dec) → paper rejects toy ring (31 Dec) → “I have proven” / “all of QM falls out” (15 Jan–26 Feb). The public target moved from “α solved” to “QM proven” without a consolidated correction.
7. **Citation laundering (observed downstream).** A third-party Zenodo preprint (Zaiken, 2 Jan 2026) states: “Independently, recent work by Koro (6) has derived an exact analytic expression for the fine structure constant α from first principles in relativistic soliton mechanics,” and cites a retitled version, “Exact Analytic Derivation of the Fine Structure Constant from Relativistic Soliton Mechanics” (ref. [6]). This is false to the paper's own Appendix C and to the actual title. `[OBSERVED]` in the downloaded PDF; lines 66–67 and ref. [6] (lines 139–140).
8. **Numerology risk.** The `8/e^7` coincidence is self-recognised as unexplained; the `0.03%` precision is a property of a simple rational/e-power combination, not a prediction. This pattern is a magnet for both genuine enthusiasm and bad-faith debunking.
9. **Unfalsifiability.** The paper reproduces known equations, admits “no new results have been derived, just a restructuring” (pp. 89–90), leaves the nonlocal force “described but not prescribed” (p. 89), and offers no parameter-free prediction that differs from standard quantum mechanics. Any anomaly can be absorbed by the unspecified kernel, so the framework cannot currently be tested against its competitors (V-07, CH-02).

**No systematic pattern of fabricated citations or data was detected within the reviewed scope.** The evidence quality is weak and self-contradictory, but the reviewed record supports a finding of **overclaiming and unresolved correction**, not fabrication.

---

## 6. Source Credibility Evaluation (Admiralty / NATO)

### 6.1 Source reliability (letter) — the source, not this claim

**Letter: D — “not usually reliable” (provisional; could be C or E under a different reviewer's weighting).**

| Factor | Evidence | Assessment |
|---|---|---|
| Proximity | Author is the originator and has direct access to the derivations; the paper is the primary artifact. | Favours reliability on questions of what the paper says (not on physics truth). |
| Track record | No peer-reviewed physics record located; self-published Zenodo preprint; public claims include admitted errors and an abandoned α model. | Against reliability as a physics source. |
| Motive | Strong advocacy for a realist programme; conspiracy framing; large public audience (139,735 followers at capture); incentive for engagement. | Raises caution; not evidence of deliberate deception. |
| Independence | No independent replication; Bluesky mirror is a third-party republication “with permission”, not corroboration; the one downstream citation misdescribes the paper. | Absent. |
| Corrections | Some corrections exist (C-06, C-07, Appendix C), but the headline is not retracted. | Partial credit; insufficient for C. |

**Why not E:** the author does correct errors and the paper itself includes limitations and a self-rejection; the record is not fraudulent. **Why not C:** “fairly reliable” would require a track record of accurate technical claims or independent review, neither of which exists. The letter grades the source's technical reliability, not the author's general character.

### 6.2 Specific-claim credibility (number) — the claim, not the source

| Specific claim | Confirming / contradicting / absent evidence | Number | Meaning |
|---|---|---|---|
| C-01 “Fine structure mystery solved” | Contradicted by paper p. 97 and by our reproduction (1/134.95 at stated parameters). No independent confirmation. | **5** | Improbable. |
| Abstract / C-12 “Derives Schrödinger, Planck, de Broglie, KG without postulates” | Mathematically conditional and calibrated; no independent review; internal overclaims. | **4** | Doubtful. |
| C-17/C-19 “all of QM falls out”; “Dirac from aether-like mesh” | Contradicted by paper scope (pp. 4–5, 86, 89); no derivation located. | **5** | Improbable. |
| Abstract/p. 86 “rest frequency measurable independently of ℏ” | Plausible kinematic restatement of Compton shift; measurement demonstration weak and selected; the agreement is built into the algebra. | **3** | Possibly true (as kinematics), not as validation. |
| “The toy ring model must be rejected” (p. 97) | Directly observed in the paper; corroborated by public C-06/C-09. | **1** | Confirmed (statement about the paper). |
| “Photons are not ontic entities” (Appendix A) | Heterodox, contested literature; no independent confirmation; philosophical claim. | **4** | Doubtful. |
| “0.03% via `8/e^7`” (C-09) | Numerically verified as a coincidence (−0.0315%); author admits “no idea” and “maybe coincidence”; no mechanism. | **5** | Improbable as evidence of origin. |
| “Spin/gravity are out of scope” (pp. 4–5, 15, 89) | Directly observed. | **1** | Confirmed (document-scope fact). |

**Combined grades (source letter + specific claim number):**

- Fine-structure “mystery solved”: **D5**.
- “No-postulate derivation of QM”: **D4**.
- “Rest-frequency measurement independent of ℏ”: **D3**.
- “Dirac/aether derivation”: **D5**.
- “Toy ring model rejected / spin-gravity out of scope”: **D1** (document-level fact; source letter applies to technical claims, while the claim is a direct observation of the document's content).

**Two-axis discipline:** the D letter does **not** prove the physics wrong, and the 3 number does **not** make the source reliable. The D letter says this source lacks an independently validated track record; the number says this specific claim is confirmed/contradicted/possible given available evidence. They are independent judgments.

### 6.3 Downstream use bounds

| Combined grade | Permitted use |
|---|---|
| **D5** | Withhold from factual, educational, or policy use. Cite only as a documented claim being rebutted or as an example of a failed claim. |
| **D4** | May be mentioned only as an unverified, unrefereed conjecture, with explicit “no peer review; no soliton constructed; χ calibrated to ℏ”. Not usable as evidence for any physics conclusion. |
| **D3** | May be used only as a restatement of standard Compton kinematics, not as validation of Relativistic Soliton Mechanics. |
| **D1** (document fact) | May be used to describe the artifact's own scope (spin/gravity excluded, ring model rejected). |

**Weakest evidence link:** whether the author still endorses the fine-structure claim in the live X thread. The captured root is an edited “UPDATE” post; the full X timeline is login-walled, and the mirror labels older versions `[OUTDATED]`. A current retraction could exist outside our capture. **Alternative explanation most likely to overturn V-01:** the “1.2%” claim refers to a different equation or a different `alpha_core` convention (e.g. `1.6` gives 1.20% in our check); if so, the public post is still misleading for stating `1.615`, but the fault is a transcription error rather than a mathematical one. **Next discriminating check:** obtain the author's live clarification and the exact formula/parameter convention; independently re-derive Appendix C's constraint.

---

## 7. Go / No-Go

### 7.1 Treat the artifact as an established physics derivation: **NO-GO**

- **Inherent CRITICAL findings:** V-02 (calibration as derivation), V-03 (no soliton constructed), V-04 (uniqueness contradicted by own free parameters), V-07 (unfalsifiable).
- Because these are inherent, no mitigation short of redesigning the programme can close them. Remediable public-communication findings (V-01, V-05, V-08, V-09, V-11) would improve the record but would not make the paper an established derivation.
- **Residual risk if treated as established:** category error in public science communication; downstream citation laundering (already observed); erosion of trust in legitimate heterodox work when the weakest claims collapse.

### 7.2 Share or amplify the specific public claim: **NO-GO**

- “Fine structure mystery solved”, “no postulates”, “proven”, “all of QM falls out” are contradicted by the artifact's own Appendix C, pp. 26/53, and pp. 4–5/86/89.
- **GO-WITH-CONDITIONS** only for critical sharing that includes, in the same post: (a) unrefereed Zenodo preprint, (b) Appendix C rejects the ring model, (c) χ calibrated to ℏ, (d) no soliton constructed, (e) spin/gravity/Dirac excluded.
- Do not present the “0.03%” or “within 1.2%” figures without the actual reproduction and the fitted-parameter caveat.

### 7.3 Residual risk

| Risk | Likelihood if uncorrected | Impact | Notes |
|---|---|---|---|
| Hype amplification of “physics solved” | High | Medium–High | Root post remains public; 139.7k-follower account. |
| Downstream citation laundering | Observed (one instance) | Medium | Third-party Zenodo paper already cites a non-existent “first principles” α derivation. |
| Bad-faith dismissal of all heterodox physics | High | Medium | CH-01; the artifact's conspiracy framing supplies the hook. |
| Good-faith student misled | Medium | Medium | Long PDF + LLM social proof lowers barriers. |
| Correction fatigue / Streisand effect | Medium | Low–Medium | Need a single quiet, pinned factual correction rather than a structural rebuttal War. |

### 7.4 Next discriminating checks (in priority order)

1. **Independent derivation audit of §10.** Re-derive the “unique” Lagrangian result with the paper's own dimension-6 terms and an explicit nonlocal kernel. Does any uniqueness survive? If not, V-04 is settled.
2. **Construct or numerically demonstrate a stable localized soliton** in the specified nonlocal model. If no model can be written, V-03 is settled against the paper.
3. **Reproduce the Appendix C / public fine-structure equation with the author's exact conventions.** Compute the 1.5–2.0 sweep and ask whether `alpha_core = 1.615` or `1.6` was intended. This settles V-01/V-13.
4. **Reanalyse the Compton extraction** using the full dataset, angle uncertainties, and a pre-registered selection; test whether `ω0` is recovered without using CODATA values. This settles V-06/V-12.
5. **Obtain the full live X thread and any correction/Community Note.** The mirror is not independent and the X timeline was login-walled; this settles whether the public claim has been remediated.
6. **Check peer review and independent citation status.** At capture, the Zenodo search result showed “0 citations”; the only downstream citation observed misdescribes the result. Re-check in 6–12 months for any serious journal discussion.

---

## 8. Coverage gaps, alternative models, and confidence

### Coverage gaps
- **X timeline:** login-walled; only one direct status JSON (`2001336739877830780`), one profile JSON, and a third-party Bluesky mirror (4,199 posts through 13 Dec 2026) were available. The mirror is explicitly a republication, not independent evidence, and tags some older versions `[OUTDATED]`.
- **Thread context:** the root post's replies and any later retraction may not be fully captured; the “UPDATE” wording shows the post was edited, but no edit history exists.
- **Forum discussion:** a DefencePK forum thread matching the title returned HTTP 403 and could not be inspected; its content is `[UNVERIFIED]`.
- **Peer review / independent expert assessment:** none located in searches. Absence is not proof of error; it bounds source credibility.
- **Prior art:** the paper cites Hestenes, Consa, Lamb, Scully, and others; this review did not exhaustively check whether the claimed derivations already exist in the literature (e.g., classical soliton reconstructions of the Schrödinger equation).
- **Full 104-page equation audit:** this review focused on load-bearing claims (χ, nonlocality, uniqueness, scope, α, rest frequency, Compton) and the public claim register; it did not recompute every line of the Lagrangian algebra.

### Alternative adversary models preserved
- **AP-3 sincere student** is the most likely amplifier of V-08/V-14, not the hype account. Controls should be reader-facing statements, not just rebuttals of bad actors.
- **AP-4 novelty citer** explains the observed Zaiken citation; it does not require bad faith, only low verification effort.
- **Sincere but mistaken researcher:** a fourth alternative is that the author genuinely believes the programme and is self-correcting in public (supported by C-06/C-07/Appendix C). Under this model the correct response is corrective and non-punitive; the artifact-level findings and fixes are unchanged.

### Confidence
- **High:** document-level contradictions (page-anchored quotes), the arithmetic reproduction of the α formula, the rest-frequency calculation, and the existence of the self-rejection in Appendix C.
- **Medium:** source-reliability letter D (no peer-review record; partial public timeline); the rate of downstream citation laundering (only one instance checked).
- **Low / not assessed:** author intent or private identity (deliberately not inferred); complete live-thread state; whether the author would now endorse the corrected or retracted α claim.

### What this review cannot determine
It cannot determine whether the underlying *idea* of an electromagnetic soliton ontology has merit on independent theoretical grounds; it can only determine that this artifact does not establish it, is internally overclaimed, and should not be treated as an established derivation or amplified as a solved problem. It also cannot determine whether any hidden retraction exists outside the captured public record.

---

*End of report.*
