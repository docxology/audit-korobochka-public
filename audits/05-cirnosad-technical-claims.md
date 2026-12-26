# Audit 05 — Technical claims of @cirnosad / Korobochka

**Audit date:** 2026-12-24 (America/Los_Angeles)  
**Primary artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461, DOI `10.5281/zenodo.18109461`, 104 PDF/printed pages.  
**Public record:** X root `2001336739877830780` (`https://x.com/cirnosad/status/2001336739877830780`, created 17 Dec 2025 17:00:36 UTC, captured via FxTwitter); Bluesky mirror `@cirnosad.bsky.social` (`https://bsky.app/profile/cirnosad.bsky.social`, 4,199 posts captured through 2026-12-13); claims register `sources/cirnosad-claims.md`.  
**Evidence labels:** `[OBSERVED]` direct quote/document text; `[DERIVED]` calculation/logical consequence; `[INFERENCE]` judgment; `[UNVERIFIED]` could not be checked. Page numbers are PDF/printed page numbers (cover = p. 1).  
**Quote accuracy vs truth:** tables separately mark whether a public quote is accurately captured and whether the technical content is true or supported.

## 0. Source key (exact links)

| Key | URL | Date (UTC) / note |
|---|---|---|
| X-root | https://x.com/cirnosad/status/2001336739877830780 | created 2025-12-17 17:00:36; current text has `UPDATE:` prefix; edit history unavailable |
| Bsky-profile | https://bsky.app/profile/cirnosad.bsky.social | mirror account; third-party republication, not independent |
| B-3mai4rsdxm22o | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4rsdxm22o | 2025-12-21 06:47:35; mirror root labeled `[OUTDATED]` |
| B-3mai4ryerjr2o | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4ryerjr2o | 2025-12-21 06:47:35; thread reply |
| B-3mai4ryerjs2o | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4ryerjs2o | 2025-12-21 06:47:35; thread reply |
| B-3mai4ryerju2o | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4ryerju2o | 2025-12-21 06:47:35; thread reply |
| B-3mai4ryerjv2o | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4ryerjv2o | 2025-12-21 06:47:35; thread reply |
| B-3mai4v5mv4k26 | https://bsky.app/profile/cirnosad.bsky.social/post/3mai4v5mv4k26 | 2025-12-21 06:49:27; walk-back |
| B-3makdpjbtrk2w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdpjbtrk2w | 2025-12-22 03:56:54; `[OUTDATED]` |
| B-3makdpjbzn22w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdpjbzn22w | 2025-12-22 03:56:54; `[OUTDATED]`, image removed |
| B-3makdpjc3lk2w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdpjc3lk2w | 2025-12-22 03:56:54 |
| B-3makdpnlznk2w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdpnlznk2w | 2025-12-22 03:56:54 |
| B-3makdyo43gk2w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdyo43gk2w | 2025-12-22 04:02:01 |
| B-3makdyo4acs2w | https://bsky.app/profile/cirnosad.bsky.social/post/3makdyo4acs2w | 2025-12-22 04:02:01 |
| B-3makfbtv2ns2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbtv2ns2c | 2025-12-22 04:25:03 |
| B-3makfbxe4ek2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbxe4ek2c | 2025-12-22 04:25:03 |
| B-3makfbzvzhk2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbzvzhk2c | 2025-12-22 04:25:03 |
| B-3makfbzw2gs2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbzw2gs2c | 2025-12-22 04:25:03 |
| B-3makfbzw4fc2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbzw4fc2c | 2025-12-22 04:25:03 |
| B-3makfbzw4fd2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbzw4fd2c | 2025-12-22 04:25:03 |
| B-3makfbzw6dt2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfbzw6dt2c | 2025-12-22 04:25:03 |
| B-3makfjp2ltd2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfjp2ltd2c | 2025-12-22 04:29:26 |
| B-3makfowjtwe2c | https://bsky.app/profile/cirnosad.bsky.social/post/3makfowjtwe2c | 2025-12-22 04:32:16 |
| B-3mbexzh6j4k2r | https://bsky.app/profile/cirnosad.bsky.social/post/3mbexzh6j4k2r | 2026-01-01 18:09:35 |
| B-3mcgrt7rl4l25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrt7rl4l25 | 2026-01-15 04:49:15; thread root |
| B-3mcgrtjyssg25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrtjyssg25 | 2026-01-15 04:49:15; C-13 quote post |
| B-3mcgrtjytrp25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrtjytrp25 | 2026-01-15 04:49:15 |
| B-3mcgrtjyuqx25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrtjyuqx25 | 2026-01-15 04:49:15 |
| B-3mcgrtjywpl25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrtjywpl25 | 2026-01-15 04:49:15 |
| B-3mcgrtjyxot25 | https://bsky.app/profile/cirnosad.bsky.social/post/3mcgrtjyxot25 | 2026-01-15 04:49:15; C-16 Part D/E quote |
| B-3mfrh7rvj7t2q | https://bsky.app/profile/cirnosad.bsky.social/post/3mfrh7rvj7t2q | 2026-02-26 14:54:17 |
| B-3mfrh7rwx4l2q | https://bsky.app/profile/cirnosad.bsky.social/post/3mfrh7rwx4l2q | 2026-02-26 14:54:17 |
| B-3mfrhc6bk7d2q | https://bsky.app/profile/cirnosad.bsky.social/post/3mfrhc6bk7d2q | 2026-02-26 14:55:37 |
| B-3mahyfmf4nk2v | https://bsky.app/profile/cirnosad.bsky.social/post/3mahyfmf4nk2v | 2025-12-21 05:29:11 |
| B-3mahubvsryk27 | https://bsky.app/profile/cirnosad.bsky.social/post/3mahubvsryk27 | 2025-12-21 04:15:16 |
| B-3mahubq7ios27 | https://bsky.app/profile/cirnosad.bsky.social/post/3mahubq7ios27 | 2025-12-21 04:15:16 |
| CODATA-NIST | https://physics.nist.gov/cuu/Constants/Table/allascii.txt | 2022 CODATA listing; accessed 2026-12-24 |
| Kimble-1977 | https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.39.691 | Kimble, Dagenais & Mandel, *Photon Antibunching in Resonance Fluorescence*, PRL 39, 691 (1977) |
| Bell-2015-e | https://www.nature.com/articles/nature15759 | Hensen et al., loophole-free Bell test with electron spins (2015) |
| Bell-2015-ph | https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.115.250402 | Shalm et al., loophole-free Bell test with photons (2015) |
| Schrodinger-1927 | https://doi.org/10.1002/andp.19273870210 | Schrödinger, *Über den Comptoneffekt* (1927); paper p. 89 itself cites this idea |
| EJP-1983 | https://doi.org/10.1088/0143-0807/4/4/003 | *The Compton effect—a classical treatment* (1983) |

---

## 1. Bottom line

**Overall verdict: the headline public fine-structure claim is contradicted by the final paper and is numerically overstated; several broader “derivation” and “disproof” claims are unsupported by the artifact; the Compton frequency extraction is a valid but limited kinematic exercise; some quotes are accurate while their truth claims are not.**

1. **Critical (F1):** The public `1 = 8π α (ln(8/α) − 1.615)` equation is not a derivation of the fine-structure constant. It appears only as a **toy-model consistency equation** in Appendix C (Eqs. 254–256, pp. 96–97). It has α on both sides (prefactor and logarithm), and the logarithm contains α because the model **assumes** `a = r_e = α λ̄_C` (equivalently `R/a = 1/α`). The paper fits the current factor `γ = 2` (“An almost perfect fit is simply 2”), then declares that value geometrically impossible and concludes: **“The toy ring electron theory must be rejected as physically impossible on geometric grounds.”** The tolerance is fitted, not derived.
2. **High (F2):** Direct reproduction of the stated equation at `δ = 1.615` gives a root `α = 0.007410396` — **+1.549%** relative to CODATA α, not “within 1.2%.” At the known α, the paper’s Eq. 255 mass ratio is 0.98756 (1.24% low, quoted 98.75%). Varying `δ` from 1.5 to 2 gives **−1.05% to +11.48%**, not “−3% to +7%”; the claimed range would require roughly `δ ≈ 1.41–1.84`. The 22 Dec post calling the 1.615 constant “gamma” conflates the paper’s `δ` with its `γ`; using `γ = 1.615` gives 72.9% error.
3. **High (F3):** The separate “0.03%” `8/e^7` approximation is a genuine numerical coincidence (`8/e^7 = 0.00729506` vs α `0.00729735`, relative error −0.0315%, absolute error 2.30×10⁻⁶) but it is **not in the paper**, relies on the unexplained integer 7, and the public author explicitly says “The 7? I have no idea. Maybe it's just a coincidence.” α is known to ~1.5×10⁻¹⁰ relative; 0.0315% is ~2×10⁶ times larger.
4. **High (F4):** The Compton rest-frequency inversion (Table 1, Eq. 236) is algebraically independent of explicit ℏ and `m_e`, and gives `f̄₀ = 123.73 ± 3.97 EHz` from three rows (CODATA `m_e c²/h = 123.559 EHz`). But the stated `±3.9` is the scatter of three points, not propagated uncertainty: the stated `θ = ±5°` alone gives ±10.7 and ±6.5 EHz on the first two rows, and two rows come from one student lab report. Table 2 compares using `m_e` and `ℏ`; the gamma energies were converted to frequencies using `h`. The abstract’s “measurable independently of ℏ” and “no ℏ needed” are therefore only semantic/partial; `E = ℏω` is the general Planck–Einstein relation, not a photon-only postulate, and the paper defines `χ ≡ E₀/ω₀` then identifies `χ = ℏ` from experiment.
5. **High (F5):** The paper does **not** derive the Dirac equation, spin, gravity, QED, or “all of QM.” It explicitly limits scope to a **spinless** scalar Klein–Gordon/Schrödinger reconstruction “up to 1927/1928,” says “Dirac equation could not have been derived,” “Spin has not been accounted for at all,” “gravity and spin” are outside its remit, admits “a soliton solution was never actually produced,” and leaves the nonlocal restoring force “described but not prescribed” and the Flux Closure section “[To be completed in the final revision…].” Public claims of deriving “Klein–Gordon/Dirac … from an aether-like mesh model,” that “all of QM falls out,” or that “pedagogy is completely wrong and I have proven it” are unsupported/contradicted by the supplied artifact.
6. **High (F6):** “Zero new physics” and “process of elimination without postulation” are overstated. The paper retains “two categories—stable field disturbances (solitons) or higher dimensional disturbances yet to be discovered” (p. 14); it assumes realism and “interpretation-free status” as criteria; charge quantization is assumed; `g₁` and `κ` are fixed by experiment; the nonlocal nonlinear force is unspecified; and it appeals to Bohmian mechanics (nonlocal realism) while saying standard QM requires throwing away realism.
7. **High (F7):** “I disprove photons directly in the paper” overstates Appendix A. Appendix A is an interpretive/semiclassical argument, not a mathematical disproof; the paper explicitly does not derive the Klein–Nishina cross-section. Bell/nonlocality Appendix B is broadly correct that Bell’s theorem rules out *local* hidden-variable theories and permits nonlocal realism, but the framework’s nonlocality is unspecified and “possibly non-causal” (p. 86 fn. 64), and public “process of elimination” rhetoric ignores nonlocal realist alternatives.
8. **Medium (F8):** The public chronology shows partial walk-backs (`[OUTDATED]` on the mirror, “free variable… 2π factor,” “two really stupid errors,” “admit defeat”) and final Appendix C rejection, but **no consistent public retraction/correction** of the 17 Dec headline; the X root remains live with “UPDATE: My model may have solved…” and the `−3% to 7%` claim. This is a communication-integrity problem, not a physics proof.
9. **Low (F9):** “All LLMs agree with the math” is treated as validation; the same equation was later said to have “two really stupid errors,” and no independent expert evaluation or replication was located.

**Strongest defensible result within the artifact:** Appendix C tests the ring-electron toy model, finds the fitted `γ = 2` geometrically impossible, and rejects the model. The Compton frequency extraction is a legitimate classroom-level kinematic inversion. Neither supports the public “mystery solved” claim.

---

## 2. Claim–evidence table

### 2.1 Fine-structure, numerical, and Compton claims

| ID / date (UTC) / source | Public claim (minimum exact quote) | Artifact / independent check | Verdict | Quote accuracy → truth |
|---|---|---|---|---|
| **C-01** X-root, created 2025-12-17 17:00:36 (currently with `UPDATE:`); mirror copy B-3mai4rsdxm22o 2025-12-21 06:47:35 `[OUTDATED]` | “History is made: Fine structure mystery solved? … My model may have solved an outstanding question in physics: the origin of the fine structure constant. I found a robust source and it works even with some tuning within -3% to 7% over a massive range of non-linear fields.” | Paper Appendix C pp. 93–97 rejects “The toy ring electron theory … as physically impossible on geometric grounds” (p. 97); Eq. 254–256 is a toy-model consistency check, not a derivation. Numeric check: root at δ=1.615 is +1.55% vs α; range over δ∈[1.5,2] is −1.05% to +11.48%. No scan over “massive range of non-linear fields” appears in Appendix C—only δ variation. | **contradicted** | Quote captured accurately from X root. Truth: contradicted by final artifact and arithmetic; “may have solved” still overstates an admitted toy model. |
| **C-02** B-3mai4ryerjr2o, 2025-12-21 06:47:35 (mirrored X thread) | “plugging these two approximation in got me within 1.2% of the fine structure constant by solving the following implicit equation: `1 = 8 * pi * alpha (Log_e(8/alpha) - alpha_core)` Where alpha_core is 1.615 in the NLSE.” | Formula matches Appendix C Eq. 254 with `mpred/m = 1`, β=κ=1, γ=2, δ=1.615: `1 = 8πα(ln(8/α)−1.615)`. Eq. 254 p. 96; Eq. 256 p. 97 solves it with Lambert W. Our root: α=7.410396×10⁻³ (+1.549% vs CODATA); at CODATA α, Eq. 255 ratio=0.98756 (1.244% low). α occurs in prefactor and log; log α comes from assumed R/a=1/α (a=r_e=αλ̄_C; Eq. 243–245, 253). | **partially supported** (formula is in Appendix C; precision/circularity/role overclaimed) | Quote accurate in mirror (root 21 Dec; X root is 17 Dec). Truth: the equation exists, but it is not a 1.2%-accurate independent α prediction; it is a fitted circular toy-model equation. |
| **C-03** B-3mai4ryerjs2o, 2025-12-21 06:47:35 | “It was a ROBUST value for thin ring vortices. Even if you adjusted the alpha_core from 1.5-2, the values for the fine structure constant only changed between -3% to +7%.” | Solving Eq. 254=1 (γ=2, β=κ=1) for δ=1.5→2.0 gives: α=7.22090×10⁻³ (−1.05%), … δ=2.0→8.13507×10⁻³ (+11.48%). The −3%/+7% span would require δ≈1.409–1.836. Sensitivity d lnα/dδ=0.2289 per unit; γ is far more important (d lnα/d lnγ=−2.458). | **contradicted** | Quote accurate. Truth: claimed range not reproduced; 1.5–2 actually spans ~12.5 percentage points. |
| **C-04** B-3mai4ryerju2o, 2025-12-21 06:47:35 | “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias.” | No transcript/independent check supplied; 22 Dec 03:56 post says “There's are two really stupid errors in this equation.” LLM agreement is not independent validation. | **unverifiable** (as validation) | Quote accurate. Truth: unverified and internally undercut by later error admission. |
| **C-05** B-3mai4ryerju2o / B-3mai4ryerjv2o, 2025-12-21 | “This will be in chapter 11 of my paper. I've already sketched out the full derivation. … This SIGNIFICANTLY strengthens an already game changing paper.” | Final paper: no chapter 11 fine-structure derivation; Appendix C (pp. 93–97) tests a toy ring model and rejects it. 21 Dec 06:49 post itself says “It will be in the appendix rather than the chapters.” | **contradicted** (relative to final artifact) | Quote accurate in captured mirror. Truth: draft intention did not survive; final paper contains rejection, not chapter 11 derivation. |
| **C-06** B-3mai4v5mv4k26, 2025-12-21 06:49:27 | “I may have to revise the conclusion (there's a free variable that makes the determination a bit less concrete to my taste -- and a 2pi factor that is odd) but it's still very interesting. A restriction on geometric ‘current loop’ models. It will be in the appendix rather than the chapters.” | Final paper Appendix C has free parameters β, γ, κ, δ (Eq. 253–254), fixes γ=2 and calls it impossible; concludes toy ring rejected (p. 97). | **supported** (as a partial walk-back) | Quote accurate. Truth: accurately anticipates Appendix C status and free-parameter problem. |
| **C-07** B-3makdpjc3lk2w, 2025-12-22 03:56:54; see also B-3makdpnlznk2w | “There's are two really stupid errors in this equation. Ugh. You'll see in the paper.” / “So no one relies on the above incorrect formula.” | Prior post B-3makdpjbtrk2w is `[OUTDATED]`; image removed (B-3makdpjbzn22w). Final Appendix C does not list an erratum; Eq. 254–256 differs in variables/role from the public formula; paper rejects the model. | **supported** (admission of error) | Quote accurate. Truth: error admission is corroborated by final rejection; exact errors never stated in captured record. |
| **C-08** B-3makdyo43gk2w / B-3makdyo4acs2w, 2025-12-22 04:02:01 | “The real strength of my paper is I've introduced zero new physics in it. It's a complete restructuring of everything everyone already knows … At least that was the case until I found the reason behind the fine structure constant. Now it's become something else...” | Paper conclusion p. 89: “no new results have been derived, just a restructuring”; but paper introduces unspecified nonlocal nonlinear medium/force (p. 89), χ calibration (pp. 23, 60, 71), free couplings g₁,κ (pp. 52, 65, 71), assumes realism, interpretation-free criterion, charge quantization (pp. 13, 88). Appendix C rejects the fine-structure “reason” (p. 97). | **partially supported** (narrow “restructuring” sense; broad “zero new physics”/“now something else” contradicted) | Quote accurate. Truth: “zero new physics” is misleading given unspecified dynamics/free couplings; the fine-structure exception is rejected by the final paper. |
| **C-09** B-3makfbtv2ns2c / B-3makfbzw2gs2c, 2025-12-22 04:25:03 | “Fine structure constant. How strange. Accurate to 0.03%. I don't feel confident enough to include this amazing thing in my paper so I'll share it on here. Has anyone encountered this approximation before? … I can't explain it … I have to admit defeat and leave this in someone else's hands.” | Reply B-3makfowjtwe2c identifies “this 8/e^7 approximation … good to 2 parts in a million.” Our check: `8/e^7 = 0.00729505572444`; CODATA α=0.0072973525643; absolute diff 2.29684×10⁻⁶ (2.30 ppm absolute); relative error −0.031475% (matches “0.03%”). `ln(8/α_CODATA)=6.9996852`, i.e. 0.0003148 below 7. Paper PDF has no `8/e^7`, no “0.03%”, no Eq. 257; Appendix C has only δ=1.615 and 98.75% (Eq. 255). | **partially supported** (numerical approximation true; derivation/status not) | Quote accurate; truth: the 0.03% figure is a real coincidence of `8e⁻⁷`, not a derived relation and not in the paper; “not confident enough to include” matches absence from paper. |
| **C-10** B-3makfbzw4fd2c / B-3makfowjtwe2c, 2025-12-22 04:25–04:32 | “The R comes from the wavelength we've detected. The 7? I have no idea. Maybe it's just a coincidence.” / “I've searched everywhere and no one has found this 8/e^7 approximation. In absolute terms it's good to 2 parts in a million.” | Confirms R=λ_C assumed; 7 is unexplained; our computation: 7 is simply `ln(8/α_CODATA)` rounded; the near-equality `α ≈ 8e⁻⁷` is the same coincidence. Limited web search did not locate an exact prior “8/e^7” source; novelty not exhaustively checked. | **partially supported** | Quote accurate. Truth: admission of unexplained 7 is consistent with our finding; “2 ppm” is absolute (relative 315 ppm), not relative; prior-art novelty `[UNVERIFIED]`. |
| **C-11** B-3makfjp2ltd2c, 2025-12-22 04:29:26 | “Either I am the smartest person to have ever lived, or there's a conspiracy in physics to suppress *understanding* … Trust me, bet on the latter.” | Not a technical claim; no evidence supplied; artifact-level assessment only. | **unverifiable** (non-technical) | Quote accurate. Truth: not assessable as physics; conspiracy framing is not evidence and reduces accountability. |
| **C-12** B-3mbexzh6j4k2r, 2026-01-01 18:09:35 | Paper announcement: “Relativistic Soliton Mechanics … The derivation of the Schrödinger equation, the Planck relation, ... with quantum mechanics emerging in the form of the unique low-energy limit of nonlinear electromagnetism under Lorentz invariance.” | Matches title/abstract p. 1. Scope caveats: spin out of scope (p. 5, 89), gravity out (p. 15), Dirac not derived (p. 86), no soliton solution (p. 89), nonlocal force unspecified (p. 89). The actual derivation begins from a bilinear scalar-field Lagrangian with free couplings, not a solved nonlinear EM medium. | **partially supported** (title/abstract quote accurate; “unique low-energy limit” not independently established) | Quote accurate. Truth: the paper does derive a spinless scalar KG/Schrödinger low-energy form under assumptions; “unique low-energy limit of nonlinear electromagnetism” overstates an ansatz-based reconstruction. |
| **C-13** B-3mcgrtjyssg25 (thread root B-3mcgrt7rl4l25), 2026-01-15 04:49:15 | “Those who know QM through coursework, or popular media, have learnt it entirely incorrectly. The pedagogy is completely wrong and I have proven it in my recently published draft Relativistic Soliton Mechanics (2025) [1].” | Paper claims to “overthrow the prevailing pedagogy” (p. 89) but explicitly covers spinless QM “up to 1928” (p. 90), omits spin/Dirac/gravity, does not derive Born rule (asserted p. 4), leaves open nonlocal force and soliton solution (p. 89), and leaves Flux Closure unfinished (p. 66). | **unsupported** | Quote accurate. Truth: not a proof that standard pedagogy is wrong; scope is a subset of QM and contains acknowledged gaps. |
| **C-21** B-3makdpjbtrk2w, 2025-12-22 03:56:54 (`[OUTDATED]`) | “Now I have an equation that can determine the combined effect of the geometry and non-linearity of an electron containment field. Plug gamma = 1.615 from the NLSE soliton (solved numerically in 1970) and you get within 1.2% of the fine structure constant.” | Paper Appendix C p. 97 uses **δ = 1.615** as core characteristic from BEC NLSE [82] (Roberts & Grant 1971; paper ref [82]); `γ` is current factor: γ=2 fitted and rejected, or geometric γ=1/(2π). Plugging γ=1.615 into Eq. 254 gives mass ratio 0.644 at CODATA α and root α=0.012614 (+72.86%); not 1.2%. | **contradicted** | Quote accurate as captured `[OUTDATED]` post. Truth: symbol confusion between γ and δ; the stated number does not reproduce. |
| **C-22** B-3makfbxe4ek2c / B-3makfbzw4fc2c / B-3makfbzw4fd2c, 2025-12-22 04:25 | “If you identify R/a=1/alpha, then you get something very close to an integer out of the logarithm… What?! … It came from identify the Compton wavelength with R and the classical radius with a.” / “The 8 comes pure from ring geometry.” / “The R comes from the wavelength we've detected. The 7? I have no idea.” | Paper Eq. 243–245 p. 94 defines `r_e = a = e²/(4πε₀mc²)` and `α = r_e/λ̄_C`; Eq. 253 p. 96 sets `R = βλ̄_C`, `a = καR`; with β=κ=1, R/a=1/α exactly. Thus α is inserted via the geometry assumption, and `ln(8R/a)=ln(8/α)≈7`. The 8 in `ln(8R/a)−δ` is from the Kelvin/Neumann thin-ring formula (Eqs. 246, 250). | **supported** (as an admission of the inputs) | Quote accurate. Truth: confirms the circularity/input assumptions; this is the opposite of an independent α prediction. |
| **N-01** (paper abstract/public summary, checked in assignment) | “the rest frequency of the electron proves measurable independently of ℏ” (paper abstract p. 1); “measurement needs no ℏ, no mass, no quantum postulates: only the speed of light and a wavelength” (p. 86); public “no ℏ needed” / “E=hbar omega is not a quantum relation” (C-20). | Eq. 236 (p. 84) involves only f, f′, θ; algebraically independent of ℏ and m_e. But Table 1 converts gamma energies to frequencies via `E=hf`; Table 2 computes `f₀` from CODATA `m_e` and `ℏ` (p. 85); the identification of f₀ as electron rest frequency is `m_e c²/h`. Paper Eq. 14 defines `χ ≡ E₀/ω₀` (p. 23); Eq. 31 `E=χω` (p. 24–25); Eq. 167 `χ=h/2π=ℏ` (p. 60); p. 71 “fixing χ=ℏ through other experiments … or fixing g₁=2e/ℏ one can obtain χ.” | **partially supported** (narrow algebraic inversion; broad “independent of ℏ/mass” and “not a quantum relation” contradicted) | Quote accurate. Truth: no explicit ℏ is used to invert the Compton shift; but mass/ℏ enter the identification and comparison, and `E=ℏω` is the universal Planck–Einstein relation, not photon-specific. |

### 2.2 Derivation, scope, photons, Bell, and pedagogy claims

| ID / date / source | Public claim (minimum exact quote) | Artifact / independent evidence | Verdict | Quote accuracy → truth |
|---|---|---|---|---|
| **C-14** B-3mcgrtjytrp25, 2026-01-15 04:49:15 | “I disprove this directly in the paper, by deriving it without “non-classical” postulation. All standard treatments claim an energy-frequency relation that is assigned to a mythical object known as a photon.” | Paper derives `E=χω` from `χ≡E₀/ω₀` (p. 23–25), then identifies `χ=ℏ` from experiment (p. 60, 71); Appendix A p. 91 argues photons are not ontic entities. No derivation of Klein–Nishina cross-section (p. 86); no single-photon/Bell test derivation. Standard QM assigns `E=ℏω` to matter waves too, not only photons. | **unsupported** | Quote accurate. Truth: overstates an interpretive argument and a conditional derivation; “disprove” not established. |
| **C-15** B-3mcgrtjyuqx25, 2026-01-15 04:49:15 | “I prove that it is a required relation for an electron, without postulation simply a process of elimination. The standard formulation of quantum mechanics requires one to throw away realism.” | Paper §3.6 p. 14: after elimination, “What remains: two categories—stable field disturbances (solitons) or higher dimensional disturbances yet to be discovered.” §3.6 p. 13 sets “interpretation-free status” as criterion; p. 88 assumes “reality is real”; p. 88 says charge quantization is assumed; p. 4 says Born rule follows along “the path of Bohmian mechanics” (nonlocal realist). Appendix B p. 92 accepts nonlocal hidden-variable realism. | **unsupported** | Quote accurate. Truth: “unique” process of elimination is not what paper says; realism is not abandoned by all standard formulations (Bohmian, many-worlds); relation is conditional/definitional. |
| **C-16** B-3mcgrtjywpl25 / B-3mcgrtjyxot25, 2026-01-15 | “Poincaré's tour de force, E=mc^2, inventing relativity, deriving electromagnetism from conservation laws and Lorentz invariance … the most parsimonious possible derivation of non-interacting QM … deriving the Schrödinger equation from scratch.” | Paper credits Poincaré for EM from conservation/Lorentz (pp. 5–8, 88); derivation uses a chosen bilinear Lagrangian, U(1) simplification, free couplings, and nonlocal nonlinearity (pp. 37–57, 89). “Most parsimonious” is not proved against all alternatives; spin/Dirac/gravity omitted. | **partially supported** (historical framing and spinless derivation exist; “most parsimonious/from scratch” overclaimed) | Quote accurate. Truth: historical claims partially accurate; uniqueness/parsimony `[UNVERIFIED]` and weakened by assumptions. |
| **C-17** B-3mfrhc6bk7d2q, 2026-02-26 14:55:37 | “The electron is basically the perfect clock. Once you understand this, all of QM falls out. … I independently came up with some of the things David Hestenes put together. Him and Oliver Consa are doing God's work right now.” | Paper p. 30: “A soliton with a single phase frequency is a perfect clock, and accordingly the phase is interchangeable with time”; p. 46: “the soliton behaves like a perfect clock in its rest frame.” But paper does not derive all QM: spin not accounted (p. 89), Dirac not derived (p. 86), gravity out (p. 15), no soliton solution/nonlocal force unspecified (p. 89); “no claim … further than 1928” (p. 90). Paper cites Consa [28,29] and de Broglie; prior Hestenes lineage not independently checked. | **partially supported** (perfect-clock quote and nonlocal phase interpretation; “all of QM falls out” contradicted; priority unverified) | Quote accurate. Truth: limited spinless reconstruction, not all of QM; novelty/independence `[UNVERIFIED]`. |
| **C-18** B-3mfrh7rwx4l2q, 2026-02-26 14:54:17 | “…and so it travels at the speed of light at all times… A wave medium under constant elasticity and density has one speed, c.” | Paper p. 27: “The circulation of energy within a soliton travels at light speed c, yet since the circulation remains closed … the envelope of the soliton can move at speeds up to c.” Thus internal circulation is at c, but the electron as a whole (envelope) is subluminal; at rest its envelope is at rest. | **partially supported** (internal circulation claim; “electron travels at c at all times” false if read as whole electron) | Quote accurate. Truth: requires internal/external distinction; contradicts massive-electron kinematics if applied to envelope. |
| **C-19** B-3mfrh7rvj7t2q, 2026-02-26 14:54:17 | “One thing I realised while deriving the Schrödinger equation and then going full autistic and deriving the Klein-Gordon/Dirac equation from an aether-like mesh model is that the actual ‘medium’ hosting the electron was either the electron itself, or it was made up of light…” | Supplied paper derives a spinless scalar KG equation (Eq. 127/134, pp. 52–53) and Schrödinger limit (p. 54–55), but explicitly: “Dirac equation could not have been derived” (p. 86), “Spin has not been accounted for at all” (p. 89), no claim beyond 1928 (p. 90). No “aether-like mesh model” appears; “aether” is historical discussion only (pp. 5–8). If this refers to separate unpublished work, it is not in the supplied artifact. | **contradicted** (w.r.t. supplied paper; separate work `[UNVERIFIED]`) | Quote accurate in mirror. Truth: paper contradicts Dirac/aether-mesh derivation claim; no such derivation exists in 104-page artifact. |
| **C-20** B-3mahubvsryk27 / B-3mahubq7ios27, 2025-12-21 04:15:16; see also B-3mahyfmf4nk2v | “why E=hbar omega is not a quantum relation and why the entire particle/‘quanta’ fetish is schizophrenic.” / “physics was hijacked at Solvay … Lenard was right…” | Standard physics: `E=ℏω` is the Planck–Einstein relation for quantum systems generally (matter and field); `ℏ` sets quantum scale. Paper defines `χ≡E₀/ω₀` and calibrates `χ=ℏ` via blackbody/hydrogen (pp. 23, 60, 71); it does not eliminate `ℏ`, merely renames it and asserts an ontic frequency. “Hijacked at Solvay/Lenard” is not a technical argument and is `[UNVERIFIED]` historically. | **unsupported** (physics part); historical part **unverifiable** | Quote accurate. Truth: `E=ℏω` is standard quantum relation, not photon-only; “not quantum” is semantic; Solvay/Lenard claim unsupported. |
| **P-01 / paper abstract** | “with quantum mechanics emerging in the form of the unique low-energy limit of nonlinear electromagnetism under Lorentz invariance” (paper p. 1); public C-12 repeats. | Paper starts from a chosen bilinear scalar-field coupling (pp. 38–51), uses U(1) restriction, free `g₁`, `κ`, and an unspecified nonlocal nonlinear restoring force; “uniqueness” is only within restricted ansatz; no soliton solution or full nonlinear EM field equation is provided (pp. 86–89). | **partially supported** | Quote accurate. Truth: conditional spinless reconstruction, not a demonstrated unique limit of nonlinear electromagnetism. |
| **P-02 / paper abstract and p. 86–87** | “rest frequency of the electron proves measurable independently of ℏ” (p. 1); “Seven postulates reduced to one” (p. 87); “The measurement needs no ℏ, no mass, no quantum postulates” (p. 86). | See N-01 above. `χ≡E₀/ω₀`; `E=χω`; `χ=ℏ` experimentally; Table 2 uses m_e, ℏ; Table 1 energies converted via h; standard Compton formula uses h/(m_e c). | **partially supported** | Quote accurate. Truth: frequency-shift inversion is independent of explicit ℏ; physical identification/comparison and standard formula are not. |
| **P-03 / paper scope and public** | No public explicit “gravity derived” quote located; public C-19 claims Dirac from aether mesh. Paper §4 p. 15: “certainly gravity and spin, whose full treatment requires a program of its own”; p. 89 “Spin has not been accounted for at all”; p. 86 Dirac not derived. | No gravity derivation in paper; no Dirac derivation; spin omitted; no soliton solution actually produced (p. 89); nonlocal force “described but not prescribed” (p. 89); Flux Closure “[To be completed in the final revision…]” (p. 66). | **contradicted** (for Dirac/gravity/all-QM claims) | Quote accuracy: C-19 captured accurately; truth: contradicted by artifact. |
| **P-04 / public C-08** | “I've introduced zero new physics… complete restructuring of everything everyone already knows.” | Paper conclusion p. 89: “no new results have been derived, just a restructuring”; but adds unspecified nonlocal nonlinear medium/restoring force (p. 89), χ/phase representation, free g₁,κ fixed by experiment (pp. 52, 65, 71), realism and charge quantization assumptions (pp. 13, 88). | **partially supported** (narrow sense; broad claim contradicted) | Quote accurate. Truth: “zero new physics” only if one counts unspecified nonlocal dynamics and fitted couplings as not “new”; as stated, misleading. |
| **P-05 / public C-15** | “without postulation simply a process of elimination.” | Paper p. 13–14 explicitly uses “interpretation-free status” criterion and leaves “two categories—stable field disturbances (solitons) or higher dimensional disturbances yet to be discovered”; p. 88 assumption “reality is real”; p. 88 charge quantization assumed; p. 4 Born rule “redundant, any standard reference suffices” (not derived). | **contradicted** | Quote accurate. Truth: not a unique assumption-free elimination; paper itself leaves alternatives/assumptions. |
| **P-06 / public C-17** | “Once you understand this, all of QM falls out.” | Paper scope up to 1928, spinless; spin/Dirac/gravity/QFT omitted; no soliton solution; nonlocal force unspecified; Flux Closure incomplete; Born rule asserted. | **contradicted** | Quote accurate. Truth: overstates limited spinless reconstruction. |
| **P-07 / public C-14** | “I disprove this directly in the paper… mythical object known as a photon.” | Appendix A p. 91: “No experiment has demonstrated the existence of photons as ontic entities propagating through space”; cites Lamb–Scully, PCSFT (itself says “No claim is made that PCSFT is a valid framework”); no Klein–Nishina derivation (p. 86); no single-photon/Bell test analysis. | **unsupported** | Quote accurate. Truth: interpretive argument, not disproof; misses discriminating QED/quantum-optics results. |
| **P-08 / public C-13 (B-3mcgrtjyssg25)** | “The pedagogy is completely wrong and I have proven it.” | Paper claims to overthrow pedagogy (p. 89) but explicitly limits to spinless pre-1928/1928 QM and acknowledges gaps. | **unsupported** | Quote accurate. Truth: no proof of blanket pedagogical wrongness; scope limited. |
| **P-09 / public C-15 and paper Appendix B** | “Bell's theorem is not relevant here; the framework does not deal with local ‘hidden variables’ but a continuous spacetime-filling ontic field. Similar to QED, but without the quantization.” (paper p. 92); public “standard formulation … requires one to throw away realism.” | Appendix B correctly states Bell’s theorem rules out local hidden-variable theories and permits nonlocal realism (Bohmian); but paper’s nonlocality is unspecified and “Possibly non-causal at least at the length scale of the electron” (p. 86 fn. 64); “causality goes unpostulated” (p. 29 fn. 17). Loophole-free Bell tests (2015) with photons and electron spins confirm Bell violation, ruling out local realism under standard assumptions, but not nonlocal realism as such. | **partially supported** (Bell theorem scope statement; public “requires abandoning realism” contradicted; nonlocal dynamics/causality unresolved) | Quote accurate. Truth: Appendix B is largely correct about Bell; public use to claim unique elimination/realism requirement is not; unspecified nonlocality remains a gap. |
| **P-10 / paper pp. 84–87 and Table 1–2** | “the rest frequency of the electron proves measurable independently of ℏ”; “Compton’s experiment can determine ω0, which is independent of other measured constants” (p. 85–86). | Inversion Eq. 236 uses f, f′, θ only; Table 1 values give 123.73±3.97 EHz vs CODATA 123.559 EHz. But Table 2 uses m_e, ℏ; p. 85 fn. 63 acknowledges “another choice of selections would be off by 5–10 EHz”; θ errors dominate. Standard Compton derivation uses h/(m_e c); paper derives conditionally from ω0. | **partially supported** | Quote accurate. Truth: useful kinematic measurement, not a new ℏ/mass-independent ontic frequency; error bar understated. |
| **P-11 / paper p. 78–84 and public C-14** | “fresh treatment of Compton scattering” (abstract p. 1); public claims this disproves photons. | Paper derives Compton shift Eq. 232 from soliton dispersion and ωγ=c\|kγ\| (pp. 83–84); it says “based on an idea Schrödinger proposed in 1927” (p. 89) and omits Klein–Nishina cross-section (p. 86). Classical Compton treatments exist (Schrödinger 1927; EJP 1983). | **partially supported** (shift formula rederived; no cross-section; not a photon disproof) | Quote accurate. Truth: kinematically valid rederivation, not a replacement for QED/Compton cross-section or proof against photons. |

---

## 3. What is derived vs fitted vs assumed

**Direct answer to the variable/role question (`[OBSERVED]`/`[DERIVED]`):** The public formula `1 = 8π α [ln(8/α) − α_core]` is **identical in form to setting `m_pred/m = 1` in Appendix C Eq. (254)** with β=κ=1, γ=2, `alpha_core ≡ δ = 1.615`. The paper contains Eqs. (254)–(256) on pp. 96–97; **no Eq. (257) appears in the supplied PDF/layout text**. In the paper `δ` is the core-structure constant (1.615 from BEC NLSE [82]); `γ` is the current factor (“almost perfect fit is simply 2”, then declared geometrically impossible); `α` appears **both** in the prefactor `2πα γ²/β` and inside the logarithm via `a = καR` with β=κ=1, which gives `R/a = 1/α` (because `a = αλ̄_C = r_e`). The paper's role for Eq. (254) is a mass-ratio test (Eq. 255 gives 98.75%) followed by an inversion “if the mass needs to be an absolute fit” (Eq. 256) and rejection of the toy model—not a derivation of α.

| Ingredient | Status in paper | Evidence / consequence |
|---|---|---|
| Kelvin/Neumann thin-ring vortex/inductance energy `E = ½ρΓ²R[ln(8R/a)−δ]` | **Imported classical analogy**, not derived from a medium field equation | Eq. 246 p. 95; Eq. 250 p. 96; paper says estimate “involves guessing at charge by assuming a geometry, while ignoring generation of the Coulomb field, spin, and so on” (p. 95). |
| `I = γec/R`, `R = βλ̄_C`, `a = καR` | **Ansatz/geometry assumption** | Eq. 252–253 p. 96; β, γ, κ, δ all free; paper says “the expression is under-specified” (p. 96). |
| β=1, κ=1 | **“popular choice”** assumed | p. 97. κ=1 with R=βλ̄_C gives `a = αλ̄_C = r_e`, i.e. `R/a = 1/α`. |
| δ=1.615 | **Fitted/borrowed constant** from BEC vortex calculation | p. 97 “NLSE δ = 1.615 from Bose-Einstein condensates [82]” (Roberts & Grant 1971, J. Phys. A 4, 55–72); Kelvin solid-core δ=7/4 p. 95. Applying macroscopic BEC NLSE constant to electron relies on unproved scale-free assumption; paper has no scale-free proof (public X root claim unsupported). |
| γ=2 | **Fitted** (“almost perfect fit is simply 2”) and then **declared impossible** | Eq. 254 p. 96; p. 97: “the γ factor is impossible—a ring electron should have a γ equal to 1/(2π)”; fn. 70 says 2 was a double-cover inversion of magnitude. |
| α in prefactor `2πα` | **Derived algebra** from electromagnetic coupling (μ₀e²c/2ℏ = 2πα) | Eq. 251→254; standard relation; but α is known input when testing mass ratio. |
| α inside `ln(8/(κα))` | **Inserted by assuming a=r_e=αλ̄_C and R=λ̄_C** | Eq. 243–245 p. 94; Eq. 253 p. 96; public 22 Dec reply explicitly: “identify R/a=1/alpha.” This makes the equation implicit/circular for predicting α. |
| Eq. 254 mass ratio = 98.75% | **Derived output after fixing β=κ=1, γ=2, δ=1.615 and inputting CODATA α** | Eq. 255 p. 97; our calculation 0.9875646 (98.756%, 1.244% low). |
| Eq. 256 required α | **Inversion of Eq. 254**; Lambert W solution; paper then rejects model | Eq. 256 p. 97; with γ=2 yields α=7.4104×10⁻³ (+1.55%); with geometric γ=1/(2π), W argument −3.95 is outside [−1/e,0), no physical α solution. |
| `8/e^7` “0.03% approximation” | **Not in paper; separate numerical coincidence** | Public 22 Dec posts; `ln(8/α_CODATA)=6.9996852`; no `8/e^7`, `e^7`, or `0.03` in paper text; author says 7 unexplained. |
| `χ ≡ E₀/ω₀`; `E=χω`; `χ=ℏ` | **Definition + empirical calibration**, not prediction of ℏ | Eq. 14 p. 23; Eq. 29–31 p. 24–25; Eq. 167 p. 60; p. 71 “fixing χ=ℏ through other experiments … or fixing g₁=2e/ℏ one can obtain χ”; p. 53 “χ=ℏ … determined experimentally.” |
| Compton rest frequency extraction | **Algebraic inversion of standard Compton shift**, no explicit ℏ in Eq. 236; inputs/comparison use h, m_e, ℏ | Eq. 236 p. 84; Table 1–2 p. 85; p. 86–87 claims. |
| Nonlocal nonlinear restoring force, g₁, κ | **Unspecified/fit to experiment** | pp. 52, 65, 71, 89; κ from London penetration depth (p. 65); g₁ from hydrogen/Rydberg (p. 71); force “described but not prescribed” (p. 89). |
| Soliton solution | **Never constructed** | p. 89 “a soliton solution was never actually produced. Fair, but unreasonable”; p. 89 specifies only existence deduction. |

---

## 4. Itemized findings

### F1 — Critical — The public fine-structure “solution” is a circular, fitted toy model that the paper itself rejects

**Evidence (`[OBSERVED]` / `[DERIVED]`)**

- X-root (created 2025-12-17 17:00:36 UTC): “My model may have solved an outstanding question in physics: the origin of the fine structure constant… It was a ROBUST value for thin ring vortices. Even if you adjusted the alpha_core from 1.5-2, the values for the fine structure constant only changed between -3% to +7%.” Public formula from 21 Dec mirror thread: “`1 = 8 * pi * alpha (Log_e(8/alpha) - alpha_core)` Where alpha_core is 1.615 in the NLSE.”
- 22 Dec reply B-3makfbxe4ek2c: “If you identify R/a=1/alpha, then you get something very close to an integer out of the logarithm… What?! … It came from identify the Compton wavelength with R and the classical radius with a.” And B-3makfbzw4fc2c: “The 8 comes pure from ring geometry.”
- Paper p. 94 Eq. 243–245: `r_e = a = e²/(4πε₀mc²)`; `α = r_e/λ̄_C = e²/(4πε₀ℏc)`.
- Paper p. 96 Eq. 253: `R = βλ̄_C`, `a = καR`; Eq. 254 p. 96: `m_pred/m = (2πα γ²/β)[ln(8/(κα)) − δ]`. p. 97 Eq. 255: substitute α gives `m_pred/m = 98.75%`; “An almost perfect fit is simply 2.”; “the γ factor is impossible—a ring electron should have a γ equal to 1/(2π).”; “The toy ring electron theory must be rejected as physically impossible on geometric grounds.” Eq. 256 gives required α via `W₋₁`; no Eq. (257) appears in the supplied paper (text search of PDF/layout).
- Public formula = Eq. 254 with `m_pred/m=1`, β=κ=1, γ=2, `alpha_core ≡ δ=1.615`. It has α in the prefactor (`2πα`) and in the logarithm (`ln(8/α)`).
- With β=κ=1, `R/a = (βλ̄_C)/(καR) = 1/(α)`; more precisely `a = καR = αλ̄_C = r_e` when β=κ=1. Thus α is **assumed in the geometry**, not predicted from it. With γ=2, the equation is `1 = 8πα[ln(8/α)−1.615]`.

**Analysis — `[INFERENCE]`**

- The approximation does not derive α: it finds the fixed point of a relation in which α already appears through `r_e/λ̄_C`, uses a current factor `γ` fitted to 2 (“almost perfect fit”), uses β=κ=1 by choice, and imports δ=1.615 from a BEC vortex calculation. The paper's own result is that the fitted `γ=2` is geometrically impossible and the toy ring model must be rejected.
- `[DERIVED]` With γ=2, Eq. 254 at CODATA α equals 0.98756 (1.24% low); requiring `m_pred/m=1` gives α=7.4104×10⁻³ (+1.55% vs CODATA). Exact agreement at CODATA α would require γ=2.01255 (within 0.63% of 2; γ² dependence magnifies α), while the paper's geometric value γ=1/(2π)=0.1592 gives mass ratio 0.00625 at CODATA α and a maximum LHS of 0.0932 over α∈(0,1), so **no physical α solution exists** with the geometrically required γ; Eq. 256's W argument is −3.9489, outside the stated domain [−1/e, 0).
- Even setting aside the paper's rejection, “α on both sides” and the `R/a=1/α` input make the “prediction” a consistency condition, not a derivation. Public “fine structure mystery solved” is therefore contradicted by the final artifact and by the geometry assumption.

**Correction / next check**

- Correct the public claim: label the ring-electron toy model as rejected; remove “mystery solved” and the `−3% to +7%` robustness claim; state that the formula is Eq. 254 of Appendix C and that its α-dependence comes from the assumed `a=r_e` geometry and fitted γ=2.
- A legitimate future test must independently specify `R/a`, the current factor γ, β, κ, δ, and the nonlinear medium; derive them from the field equations; solve for α without inserting r_e; and achieve precision comparable to CODATA (or explain the approximation order).

---

### F2 — High — Numerical claims “within 1.2%” and “−3% to +7%” do not reproduce; symbol confusion yields a 72.9% error

**Evidence**

- C-02 (21 Dec 06:47): “within 1.2% of the fine structure constant” with `α_core=1.615`; C-03: “alpha_core from 1.5-2 … only changed between -3% to +7%.”
- C-21 (22 Dec 03:56, `[OUTDATED]`): “Plug gamma = 1.615 from the NLSE soliton (solved numerically in 1970) and you get within 1.2% of the fine structure constant.”
- Paper p. 97: δ=1.615 (core characteristic); γ is current factor (2 fitted/rejected, geometric 1/(2π)); ref [82] Roberts & Grant **1971** (post says 1970; minor date discrepancy).

**Reproduction (`[DERIVED]`)**

Solving `1 = 8πα(ln(8/α) − δ)` (γ=2, β=κ=1):

| δ | α root | 1/α root | rel. error vs CODATA α=0.0072973525643 |
|---|---:|---:|---:|
| 1.500 | 0.007220901826 | 138.4869 | **−1.048%** |
| 1.600 | 0.007385052935 | 135.4086 | **+1.202%** |
| 1.615 | 0.007410396144 | 134.9456 | **+1.549%** |
| 1.700 | 0.007557756818 | 132.3144 | +3.569% |
| 2.000 | 0.008135071777 | 122.9245 | **+11.480%** |

- At α_CODATA, Eq. 254 ratio is 0.9875646 = 98.756% (paper says 98.75%, 1.244% low); that is a mass-ratio shortfall, not an α accuracy. Solving for α at δ=1.615 gives **+1.549%**, not 1.2%. (δ=1.60 would give +1.202%, but the stated value is 1.615.)
- Claimed −3% to +7% over [1.5,2] would require δ≈1.409 to 1.836 (our bisection); at δ=2 the actual error is +11.48%.
- Sensitivity: `d lnα/dδ = 0.2289` per unit (δ±0.1 gives ±2.3% in α); `d lnα/d lnγ = −2.458`; `d lnα/d lnβ = +1.229`; `d lnα/d lnκ ≈ 0.228`. γ dominates and is fixed/fitted; “robustness” over δ alone does not establish robustness of the geometry.
- Symbol confusion: plugging γ=1.615 into Eq. 254 gives m_pred/m=0.64395 at CODATA α and root α=0.012614 (+72.86% vs CODATA), not 1.2%. In the paper, 1.615 is δ, not γ.
- “Massive range of non-linear fields” (X-root): Appendix C contains no field-amplitude/equation scan; only a δ parameter substitution in the Kelvin/vortex formula. The “source” is a classical thin-ring formula plus a BEC value.

**Analysis — `[INFERENCE]`**

- The claimed precision figures are inaccurate for the stated formula/constants. The 1.2% figure appears to confuse the 1.24% mass-ratio shortfall (Eq. 255) with the 1.55% α-root error. The robustness range is materially wrong at the upper end (11.5% vs 7%).
- Even the true variation over [1.5,2] is ~12.5 percentage points; this is not “solved” at the precision of α (relative uncertainty ~1.5×10⁻¹⁰).

**Correction / next check**

- Report exact numbers and signs; separate mass-ratio prediction from α inversion; rename δ vs γ; state the actual δ range and the fixed/fitted parameters; do not claim precision without solving the stated equation.

---

### F3 — High — The “0.03%” `8/e^7` approximation is a numerical coincidence, not in the paper, and has an unexplained fitted integer

**Evidence**

- B-3makfbtv2ns2c (22 Dec 04:25): “Fine structure constant. How strange. Accurate to 0.03%… I can't explain it… I have to admit defeat…”
- Replies: “The 7? I have no idea. Maybe it's just a coincidence.” (B-3makfbzw4fd2c); “this 8/e^7 approximation … good to 2 parts in a million” (B-3makfowjtwe2c); “The 8 comes pure from ring geometry” (B-3makfbzw4fc2c); “The R comes from the wavelength we've detected” (B-3makfbzw4fd2c); “If you identify R/a=1/alpha…” (B-3makfbxe4ek2c).
- Paper: Appendix C has δ=1.615 and 98.75% (p. 97), not `8/e^7`; full PDF grep finds no `8/e`, `e^7`, `0.03`, or `1.2%`; no Eq. (257).

**Reproduction (`[DERIVED]`)**

```
8/e^7                    = 0.007295055724436132
CODATA alpha             = 0.0072973525643
absolute difference      = 2.2968398638682774e-6   (2.30 ppm absolute)
relative difference      = -0.0314749746%          (~0.03%)
ln(8/CODATA alpha)       = 6.999685200710206       (0.0003147993 below 7)
```

- “0.03%” is correct as a **relative** error; “2 parts in a million” is correct only as an **absolute** error (relative error is 315 ppm). The relation is simply `α ≈ 8e⁻⁷` because α happens to lie near `8e⁻⁷`; equivalently `ln(8/α) ≈ 7.000` to 3×10⁻⁴.
- α is known to relative 1.5×10⁻¹⁰; 0.0315% is ~2×10⁶ times larger than the uncertainty.
- The 8 comes from the classical thin-ring log `ln(8R/a) − δ` (Eqs. 246, 250); the 7 is not derived from geometry, dynamics, or the NLSE—it is an empirical near-integer in `ln(8/α)`.
- A limited web search did not locate an exact prior `8/e^7` α expression; novelty is `[UNVERIFIED]`, but the arithmetic shows it is a two-integer coincidence unless a derivation of 7 is supplied.

**Analysis — `[INFERENCE]`**

- The public record mixes two distinct numerical claims: the `8/e^7` 0.03% coincidence (not in paper) and the implicit-equation 1.2% claim (Appendix C, actually 1.55% α root / 1.24% mass). Neither is a derivation of α. The author’s own “The 7? I have no idea” is an admission that the integer is unconstrained; this is the definition of numerology absent a mechanism.
- `c/velocity_of_inner_hydrogen_atom_orbit` reply (B-3makfbzw6dt2c) is the same `1/α≈137` coincidence, not an independent derivation.

**Correction / next check**

- Label `8/e^7` as a numerical curiosity; withdraw it as evidence for a fine-structure derivation; if claiming a derivation, show why the integer 7 and factor 8 follow from the geometry/dynamics without fitting α, and compare against known precision.

---

### F4 — High — Compton rest-frequency measurement: valid kinematic inversion, but “independent of ℏ/mass” and error bars are overstated

**Evidence**

- Paper abstract p. 1: “the rest frequency of the electron proves measurable independently of ℏ.” p. 86: “The measurement needs no ℏ, no mass, no quantum postulates: only the speed of light and a wavelength.” p. 87: “Seven postulates reduced to one.”
- Eq. 236 p. 84: `ω₀ = (1−cosθ)/(1/ω′_γ − 1/ω_γ)`; Table 1 p. 85:
  - Cs-137 `f=160.07`, `f′=69.28 ± 0.5`, `θ=90 ± 5°`, ref [71] (student lab report);
  - Cs-137 `f=160.07`, `f′=55.73 ± 0.4`, `θ=120 ± 5°`, ref [71] (same lab report);
  - Tl-208 `f=632.06`, `f′=55.13`, `θ=180°`, ref [72] (Knoll textbook), no stated errors.
- Paper reports `f̄₀ = (122.1 + 128.2 + 120.8)/3 = 123.7 ± 3.9 EHz` (Eq. 237 p. 85); Table 2 uses CODATA `c`, `ℏ`, `m_e` and reports `f₀ = 123.559 EHz`.
- Footnote 63 p. 85: “another choice of selections would be off by 5–10EHz which still is acceptable taking the variances and systematic errors into account.”

**Reproduction (`[DERIVED]`)**

| Row | f₀ (EHz) | ∂f₀/∂f′ (EHz per EHz) | ± from f′ | ∂f₀/∂θ (EHz/deg) | ± from θ=±5° |
|---|---:|---:|---:|---:|---:|
| Cs-137 90° | 122.146 | 3.108 | ±1.55 | 2.132 | **±10.66** |
| Cs-137 120° | 128.245 | 3.530 | ±1.41 | 1.292 | **±6.46** |
| Tl-208 180° | 120.796 | 2.400 | not stated | ~0 | not stated |

- Mean = 123.7290 EHz; sample SD = **3.969 EHz** (paper ±3.9; population SD 3.24). CODATA `m_e c²/h = 123.5589965 EHz` (Table 2 rounds 123.559); mean is +0.138% high, within the scatter.
- The ±3.9 is the unweighted scatter of three points, **not** propagation of the quoted uncertainties. The angle uncertainty alone gives ±10.7 and ±6.5 EHz, larger than ±3.9; row 3 has no stated error. First two rows are from one lab report [71], not two independent experiments; row 3 is from a textbook [72].
- Eq. 236 contains no ℏ or `m_e`; so the algebraic inversion is independent of them. However: (i) Table 1 gamma energies (MeV/keV) were converted to frequencies via `E=hf`; (ii) Table 2 comparison uses `m_e` and `ℏ`; (iii) the identification `f₀ = m_e c²/h` is the electron rest-energy scale; the standard Compton shift is `λ′−λ = (h/(m_e c))(1−cosθ)`. Thus “no ℏ, no mass” is only an algebraic statement about the ratios, not an independent derivation of a new ontic frequency.
- Paper Eq. 14 p. 23 defines `χ ≡ E₀/ω₀`; Eq. 31 p. 24–25 writes `E=χω`, `p=χk`; Eq. 167 p. 60 sets `χ=h/2π=ℏ`; p. 71 says fixing `χ=ℏ` from other experiments determines `g₁` (or fixing `g₁=2e/ℏ` determines `χ`); p. 53 says “χ=ℏ … determined experimentally.” Thus ℏ is calibrated, not derived; the “Planck relation” is a ratio identity given a single-frequency soliton assumption.

**Analysis — `[INFERENCE]`**

- The Table 1 exercise is a legitimate kinematic inversion and reasonably matches CODATA to ~0.14%. It is not a precision measurement (`±3.9` too small, row dependence acknowledged 5–10 EHz) and does not establish that the electron has an ontic rest frequency independent of quantum constants. `E=ℏω` is the universal Planck–Einstein relation, applying to matter waves, atomic transitions, and field quanta, not specifically a “photon” relation. The paper's `χ` route is a relabeling/conditional derivation, and its identification `χ=ℏ` uses experiment.
- Public “E=ℏω is not a quantum relation” (C-20) is misleading: `ℏ` is the quantum of action; `E=ℏω` is a standard quantum relation (and in classical wave terms defines frequency conversion). Redefining the symbol to `χ` and matching it to `ℏ` does not remove ℏ from the physics.

**Correction / next check**

- Replace “independent of ℏ/mass” with: “the frequency-shift ratio directly determines `f₀` without inserting ℏ numerically; comparison with theory uses CODATA `m_e`, `ℏ`.” Propagate θ and f′ errors (or state they are neglected); report the 5–10 EHz selection spread; identify sources as one lab report + one textbook, not three independent experiments.
- Clarify `χ` is defined as `E₀/ω₀` and calibrated to `ℏ`; state `E=ℏω` is universal, not photon-specific.

---

### F5 — High — “Derives KG/Dirac/gravity/all QM” and “pedagogy proven wrong” are contradicted by the paper's own scope

**Evidence**

- Abstract p. 1 claims derivation of Schrödinger, Planck, de Broglie, Klein–Gordon, London equations; p. 5: “spin lies outside the present scope”; p. 15: “certainly gravity and spin, whose full treatment requires a program of its own”; p. 86: “electrons have not received a proper spin treatment and so the Dirac equation could not have been derived”; p. 86: “the Klein–Nishina formula … lies beyond the paper's remit.”
- p. 89: “Spin has not been accounted for at all, as a way to control scope.”; “a soliton solution was never actually produced. Fair, but unreasonable.”; “the described but not prescribed nonlocality”; p. 66: Flux Closure section “[To be completed in the final revision of this paper. … It was taken out from the paper to meet the deadline and will be added next year.]”; p. 90: “ignoring spin, and the Stern–Gerlach experiment”; p. 90: “no claim is made to get further than that point” (1928).
- p. 4: “the Born rule follows as a corollary via the ontic charge density—not via postulate. The latter assertion follows the path of Bohmian mechanics—repeating the derivation here would be redundant, so any standard reference suffices.” (asserted, not derived).
- Public C-19: “deriving the Klein-Gordon/Dirac equation from an aether-like mesh model”; C-17: “all of QM falls out”; C-13: “pedagogy is completely wrong and I have proven it”; C-14: “I disprove this directly in the paper.”

**Analysis — `[INFERENCE]`**

- The supplied paper derives a **spinless scalar** Klein–Gordon equation for a coupled scalar field (Eqs. 127–134 pp. 52–53) and its nonrelativistic Schrödinger limit (pp. 54–55), under a chosen bilinear Lagrangian with free `g₁`, `κ` and an unspecified nonlocal nonlinearity. It does **not** contain a Dirac equation, spin, gravity, lattice/mesh model, QED, or all of QM; no soliton solution is constructed; one section is explicitly unfinished. “Aether-like mesh model” does not appear; aether is historical background only.
- Therefore public C-19 is contradicted by the supplied artifact (if it refers to separate unpublished work, that work is `[UNVERIFIED]` and absent from the supplied record). “All QM falls out” and “pedagogy completely wrong and proven” are unsupported: the artifact covers a 1928-era spinless subset and concedes major gaps, including Born rule assertion and nonlocal dynamics.
- The paper's own title/abstract claims should be read with these scope statements: they are claims about a **conditional reconstruction** of spinless wave mechanics, not a complete replacement for QM/QFT or a proof that standard pedagogy is wrong.

**Correction / next check**

- Distinguish scalar Klein–Gordon vs Dirac equation; state explicitly that spin, Dirac, gravity, QED, Born rule derivation, and soliton construction are outside/absent; remove “all QM falls out” and “proven pedagogy wrong” until those results exist and are independently reviewed.
- If a separate aether/mesh derivation exists, supply it; otherwise state C-19 is unsupported.

---

### F6 — High — “Zero new physics” and “process of elimination without postulation” rest on assumptions and unspecified dynamics; paper itself leaves alternatives

**Evidence**

- p. 13: necessary conditions include “interpretation-free status”; p. 14: after eliminating point/rigid alternatives: “What remains: two categories—stable field disturbances (solitons) or higher dimensional disturbances yet to be discovered.” p. 88: “the core assumption of the paper is that reality is real”; p. 88: “charge is quantized … assumption”; p. 89: nonlocal force “described but not prescribed”; p. 89: “it has been deduced that the solution must exist given the core assumption of realism”; p. 52 Eq. 127 contains `m²c²/χ²` and free `g₁`; pp. 65, 71 fix `κ` and `g₁` from London penetration depth/hydrogen.
- p. 86 fn. 64: nonlocal cohesive interaction “Possibly non-causal at least at the length scale of the electron”; p. 29 fn. 17: “causality goes unpostulated”; p. 4 invokes “the path of Bohmian mechanics”; Appendix B pp. 91–92 endorses nonlocal hidden-variable realism/Bohm.
- Public C-08: “I've introduced zero new physics… complete restructuring”; C-15: “without postulation simply a process of elimination”; C-12: “unique low-energy limit of nonlinear electromagnetism.”

**Analysis — `[INFERENCE]`**

- The “process of elimination” is not a deductive uniqueness proof: the paper explicitly leaves a second category (higher-dimensional disturbances) and eliminates alternatives using a contestable “interpretation-free” criterion plus realism and charge-quantization assumptions. It also acknowledges that Bohmian mechanics (a nonlocal realist interpretation) exists; thus public “standard QM requires throwing away realism” is false. The paper's own appeal to Bohmian mechanics shows nonlocal realism is an alternative to the soliton ontology.
- “Zero new physics” conflates “no new particles” with “no new dynamics.” The model introduces an unspecified nonlocal nonlinear medium/restoring force, a scalar ontic wavefunction and phase, `χ`, and free couplings `g₁`, `κ` fixed by experiment. The paper says “no new results … just a restructuring” (p. 89), but the nonlocal dynamics and soliton existence are not derived or specified. This is not a parameter-free derivation.
- The nonlocal, possibly non-causal interaction also raises a Lorentz-covariance/causality tension that the paper leaves unresolved (p. 86 fn. 64; p. 29 fn. 17). No microcausal construction is given.

**Correction / next check**

- State assumptions explicitly (realism, interpretation-free criterion, charge quantization, single-frequency soliton, nonlocal medium) and do not describe them as “without postulation.” Supply a concrete nonlocal Lorentz-invariant equation and soliton solution, or label the framework phenomenological. Compare against nonlocal realist alternatives (Bohmian, etc.) instead of claiming unique elimination. Clarify “zero new physics” as “no new particle content” only.

---

### F7 — High — Photon/Bell/antibunching/Compton claims overstate interpretive appendices and omit discriminating evidence

**Evidence**

- Appendix A p. 91: “No experiment has demonstrated the existence of photons as ontic entities propagating through space.”; cites Lamb–Scully anti-photon paper, says photoelectric effect admits semiclassical explanation; claims classical stochastic fields satisfy `g⁽²⁾(0) ≥ 1` by Cauchy–Schwarz and that source dynamics/detector modes can produce antibunching; cites Khrennikov PCSFT but says “No claim is made that PCSFT is a valid framework.”
- Appendix B p. 92: Bell’s theorem rules out local hidden-variable theories; framework is “explicitly nonlocal”; “Bell’s theorem is not relevant here; the framework does not deal with local ‘hidden variables’ but a continuous spacetime-filling ontic field. Similar to QED, but without the quantization.”
- p. 86: Klein–Nishina cross-section “lies beyond the paper’s remit, given that electrons have not received a proper spin treatment and so the Dirac equation could not have been derived.”
- Public C-14: “I disprove this directly in the paper… mythical object known as a photon.” C-20: “E=hbar omega is not a quantum relation… particle/‘quanta’ fetish is schizophrenic.” C-15: “standard formulation … requires one to throw away realism.”
- Paper p. 78–84 derives the Compton **frequency shift** Eq. 232 by wave kinematics; p. 89 says “based on an idea Schrödinger proposed in 1927”; classical-wave Compton treatments exist (Schrödinger 1927; EJP 1983).
- Standard evidence: Kimble, Dagenais & Mandel 1977 (paper's own ref [75]) observed photon antibunching; loophole-free Bell tests with photons (Shalm et al. 2015) and electron spins (Hensen et al. 2015) violate Bell inequalities under standard assumptions; QED predicts Klein–Nishina, Lamb shift, g−2, etc.; single-photon experiments and quantum optics are standard, though “photon ontology” remains philosophically debated.

**Analysis — `[INFERENCE]`**

- Appendix A is an interpretive/semiclassical argument, not a mathematical disproof of photons. Some phenomena (photoelectric effect, Compton frequency shift) can be treated semiclassically; that does not establish that the quantum field description is false, and the paper does not derive the cross-sections/statistics that discriminate models (Klein–Nishina explicitly omitted). The claim that standard QFT merely imposes a “photon postulate” misrepresents quantization of the EM field and the broad experimental record.
- The `g⁽²⁾(0) ≥ 1` statement is true for classical stationary intensity correlations with passive intensity detection; the proposed detector/source-dynamics escape is speculative and not a derivation in the paper. Quantum-optics antibunching experiments (including the paper's own ref [75]) and Bell tests remain evidence for nonclassical field correlations; semiclassical models have known limitations. The public “I disprove photons directly in the paper” is unsupported.
- Appendix B's statement about Bell’s theorem is largely accurate: it excludes local hidden-variable theories, not nonlocal realism; loophole-free tests confirm violation of local realism under standard assumptions. But “Bell’s theorem is not relevant here” glosses over the fact that the framework is **nonlocal by assertion**, with nonlocality “possibly non-causal” (p. 86 fn. 64) and no covariant dynamics specified. The public “standard QM requires throwing away realism” is contradicted by nonlocal realist options (Bohmian, which the paper itself invokes). The Compton shift rederivation is a valid kinematic exercise but not new (Schrödinger 1927) and not a photon disproof.

**Correction / next check**

- Downgrade “disprove photons” to “argue for a non-photon ontic interpretation”; address Klein–Nishina, single-photon/antibunching, and Bell experiments; state that the paper does not derive them. Specify a Lorentz-covariant nonlocal dynamics/microcausality condition or acknowledge the causality gap. Remove the claim that standard QM necessarily abandons realism; cite nonlocal realist alternatives. Clarify that Compton shift kinematics is shared by wave and photon treatments and does not discriminate ontology.

---

### F8 — Medium — Public correction record is inconsistent; headline fine-structure claim remains live while paper rejects it

**Evidence (`[OBSERVED]` from captures)**

- 2025-12-17 17:00:36 UTC: X-root created; current text has “UPDATE: My model may have solved…”; retains “robust… −3% to 7%” and “will be in chapter 11” (mirror 21 Dec thread includes chapter 11; X current root includes update text; exact edit time `[UNVERIFIED]`).
- 2025-12-21 06:47:35 UTC: mirror root labeled `[OUTDATED]` by mirror; 06:49:27 post says may revise conclusion/free variable/2π factor, move to appendix.
- 2025-12-22 03:56:54 UTC: `[OUTDATED]` “It has escalated… Plug gamma=1.615…” plus “two really stupid errors” and “no one relies on the above incorrect formula.” Image removed.
- 2025-12-22 04:25:03 UTC: “0.03%” thread with “admit defeat” and `8/e^7` replies.
- 2025-12-31: Zenodo paper; Appendix C p. 97 rejects toy ring electron.
- 2026-01-01: public paper announcement omits fine-structure claim.
- 2026-01-15: thread returns to “I have proven…”, “I disprove…”, “process of elimination.”
- 2026-02-26: “perfect clock… all of QM falls out,” “deriving… Klein-Gordon/Dirac… aether-like mesh model.”

**Analysis — `[INFERENCE]`**

- There are genuine later walk-backs, but they are scattered and partly third-party labels (`[OUTDATED]` on mirror), not a clear public retraction. The X root remains accessible with the “solved” headline and numerical robustness claim; a reader seeing it or the mirror thread receives the rejected claim. The 22 Dec “now it's become something else” and 15 Jan proof claims continue to overstate the artifact.
- This is not a technical finding about the physics, but it affects credibility and risk of miscommunication: public evidence is mixed and stale claims remain prominent.

**Correction / next check**

- Post a clear correction/retraction on both X and mirror, link Appendix C, state that the toy ring electron theory is rejected and `γ=2` is geometrically impossible; remove/annotate all fine-structure “solved” claims and the `8/e^7` coincidence; label the 21/22 Dec equation posts as erroneous with reason. Avoid treating LLM agreement as validation.

---

### F9 — Low — LLM agreement used as validation; independent expert review absent

**Evidence**

- 2025-12-21 C-04: “All LLMs I've ran it through agree with the math, just not the foundations which is expected due to their QED bias.” X root: “checked by 10 different instances of the highest powered LLMs.”
- 2025-12-22: “two really stupid errors in this equation.”
- Supplied metadata: Zenodo record type `working paper`, no peer-review/replication records; capture contains no independent expert evaluation.

**Analysis — `[INFERENCE]`**

- LLM agreement is not a proof and does not substitute for independent calculation or peer review; the later admission of errors in the same equation shows why. Absence of review is not proof of wrongness, but the public claim “solved” relies on LLM checks plus self-assessment, not external validation. This is an epistemic/methodological weakness, not a personal attack.

**Correction / next check**

- State clearly that LLM agreement is not validation; seek independent expert review and publish any expert feedback/errata; report only reproducible calculations.

---

## 5. Numerical reproduction details (standalone Python)

All calculations below were run as standalone Python (no repo checks). Constants: CODATA 2022 α = 7.2973525643×10⁻³ (uncertainty 1.1×10⁻¹² absolute, relative ~1.5×10⁻¹⁰; NIST table accessed 2026-12-24); `h=6.62607015×10⁻³⁴ J s`; `m_e=9.1093837139×10⁻³¹ kg`; `c=299792458 m/s`.

### 5.1 Implicit equation and sensitivity

```python
import math
a0 = 7.2973525643e-3
def eq(a, d, g=2.0, b=1.0, k=1.0):
    return (2*math.pi*a*g*g/b) * (math.log(8/(k*a)) - d)
def root(d, g=2.0, b=1.0, k=1.0):
    lo, hi = 1e-6, 0.5
    for _ in range(200):
        m = (lo+hi)/2
        if (eq(lo,d,g,b,k)-1)*(eq(m,d,g,b,k)-1) <= 0: hi = m
        else: lo = m
    return (lo+hi)/2

for d in [1.5, 1.6, 1.615, 1.7, 2.0]:
    r = root(d)
    print(d, r, 1/r, 100*(r-a0)/a0)
print("Eq254 at CODATA alpha:", eq(a0, 1.615))
```

Output (exact run):

```
1.500 root = 0.007220901826116  (1/root 138.486857, rel. error -1.0477%)
1.600 root = 0.007385052935407  (1/root 135.408643, rel. error +1.2018%)
1.615 root = 0.007410396143875  (1/root 134.945552, rel. error +1.5491%)
1.700 root = 0.007557756817517  (1/root 132.314392, rel. error +3.5685%)
2.000 root = 0.008135071777449  (1/root 122.924545, rel. error +11.4798%)
Eq254 at CODATA alpha: 0.9875645856544395  (= -1.2435% below 1)
```

(Values/percentages above are exact outputs from the script; the first line's `1.500` root is 7.220901826116×10⁻³.)

Additional checks:

```
fitted gamma needed at CODATA alpha = 2.0125526090978463
gamma = 1/(2*pi): ratio at CODATA alpha = 0.006253825796360168
gamma = 1/(2*pi): max of Eq254 over alpha in (0,1) = 0.093160121968551
W argument for gamma=1/(2*pi) = -3.9488939408605654  (outside [-1/e, 0))
gamma=1.615: mass ratio at CODATA alpha = 0.6439476603546377
gamma=1.615: root alpha = 0.012614409822029382 (+72.86%)
d ln alpha / d delta = 0.22887 per unit
d ln alpha / d ln gamma = -2.4577
d ln alpha / d ln beta = +1.2289
```

Lambert W consistency: solving `w e^w = -e^1.615/(64π)` gives `w = -5.36931292207107`; `1/(-8πw) = 0.007410396143875031`, matching the bisection root (Eq. 256 with γ=2, β=κ=1, δ=1.615).

### 5.2 `8/e^7`

```python
import math
a0 = 7.2973525643e-3
v = 8/math.e**7
print(v, a0-v, 100*(v-a0)/a0, abs(v-a0)*1e6, math.log(8/a0)-7)
```

Output:

```
8/e^7                 = 0.007295055724436132
CODATA - 8/e^7        = 2.2968398638682774e-06
relative error        = -0.03147497456961095 %
absolute error in ppm = 2.2968398638682774
ln(8/alpha_CODATA)-7  = -0.0003147992897938323
```

### 5.3 Table 1 extraction and CODATA

```python
import math
rows = [(160.07, 69.28, 90, 0.5, 5),
        (160.07, 55.73, 120, 0.4, 5),
        (632.06, 55.13, 180, None, 0)]
vals = []
for f, fp, th, efp, eth in rows:
    N = 1 - math.cos(math.radians(th))
    D = 1/fp - 1/f
    f0 = N/D
    vals.append(f0)
    print(f0, f0/(fp*fp*D), (f0/(fp*fp*D)*efp if efp else None),
          math.sin(math.radians(th))/D*math.pi/180,
          (math.sin(math.radians(th))/D*math.pi/180*eth if eth else None))
mean = sum(vals)/3
sd = math.sqrt(sum((v-mean)**2 for v in vals)/2)
print(mean, sd)
c=299792458.0; me=9.1093837139e-31; h=6.62607015e-34
print("CODATA f0 =", me*c*c/h/1e18, "EHz")
```

Output:

```
122.14615706575613  3.1084498  1.5542  2.1318526  10.65926
128.24469666474982  3.5302827  1.4121  1.2922786   6.46139
120.79617215260082  2.4004926  None   1.29e-16   None
mean 123.72900862770227   sample SD 3.9685253750464575
CODATA f0 = 123.55899654893408 EHz
```

### 5.4 χ = ℏ and E = χω structural point

```text
Eq. 14 p. 23:  χ ≡ E0 / ω0
Eq. 21,27:     E = γE0, ω = γω0
Eq. 29-31:     E/ω = (γE0)/(γω0) = E0/ω0 = χ  ->  E = χω
Eq. 167 p. 60: χ = h/(2π) = ℏ   ("Measuring the blackbody radiation yields the constant.")
p. 71:         "fixing χ = ℏ through other experiments, one can obtain g1,
                or by fixing g1 = 2e/ℏ one can obtain χ."
```

`[DERIVED]` Eq. 31 is an algebraic ratio once χ is defined and the single-frequency soliton assumption is accepted; the numerical value ℏ is fixed by experiment (blackbody, hydrogen), not predicted. This is the core of the “E=ℏω is not a quantum relation” claim: a relabeling of ℏ as χ and a reinterpretation of phase frequency, not an elimination of ℏ.

---

## 6. Contradiction timeline (UTC)

| Time (UTC) | Event / exact quote | Source | Status relative to final artifact |
|---|---|---|---|
| 2025-12-17 17:00:36 | X-root created: “History is made: Fine structure mystery solved? … UPDATE: My model may have solved … origin of the fine structure constant … robust … -3% to 7%…” | X-root; current text has UPDATE; mirror copy B-3mai4rsdxm22o 2025-12-21 06:47:35 labeled `[OUTDATED]` | Still live; no retraction. Contradicted by Appendix C rejection and our arithmetic. Exact X edit history `[UNVERIFIED]`. |
| 2025-12-21 06:47:35 | Mirror bulk thread: formula `1 = 8π α (ln(8/α) − alpha_core)`, alpha_core=1.615; “within 1.2%”; “ROBUST … 1.5-2 → −3% to +7%”; “will be in chapter 11” | B-3mai4rsdxm22o / 3mai4ryerjr2o / js2o / ju2o / jv2o | Mirror root `[OUTDATED]`; final paper moves to Appendix C and rejects; 1.2%/range wrong. |
| 2025-12-21 06:49:27 | “I may have to revise the conclusion (there's a free variable … and a 2pi factor that is odd) … It will be in the appendix rather than the chapters.” | B-3mai4v5mv4k26 | Accurate partial walk-back; matches Appendix C. |
| 2025-12-22 03:56:54 | `[OUTDATED]`: “Plug gamma = 1.615 … within 1.2% of the fine structure constant.” Then: “There's are two really stupid errors in this equation… You'll see in the paper.” / “So no one relies on the above incorrect formula.” | B-3makdpjbtrk2w / jbzn22w / jc3lk2w / jnlznk2w | Explicit error admission; later final paper rejects model; exact error not listed. |
| 2025-12-22 04:02:01 | “The real strength of my paper is I've introduced zero new physics… At least that was the case until I found the reason behind the fine structure constant. Now it's become something else...” | B-3makdyo43gk2w / 4acs2w | “Zero new physics” partially supported as no-new-results; fine-structure “reason” rejected in final Appendix C. |
| 2025-12-22 04:25:03 | “Fine structure constant. How strange. Accurate to 0.03%… I can't explain it … I have to admit defeat…” Replies: “The 7? I have no idea…”; “8/e^7…” | B-3makfbtv2ns2c / fbxe4ek2c / fbzw2gs2c / fbzw4fd2c / fowjtwe2c | 0.03% numerically true for 8/e^7; not in paper; 7 unexplained; independent of implicit equation 1.2% claim. |
| 2025-12-22 04:29:26 | Conspiracy self-assessment (“either smartest … or conspiracy …”) | B-3makfjp2ltd2c | Non-technical; no bearing on physics; epistemic posture. |
| 2025-12-31 15:55 (record created) | Zenodo 18109461: paper; Appendix C Eqs. 254–256; 98.75%; γ=2 impossible; toy ring electron rejected; no Eq. 257; no 8/e^7 or 0.03%. | Paper pp. 93–97; metadata | Final artifact contradicts “fine structure solved”; Appendix C rejects the toy model. |
| 2026-01-01 18:09:35 | Paper announcement; omits fine-structure claim; states derivation of Schrödinger/Planck/etc. | B-3mbexzh6j4k2r | Matches title/abstract; scope caveats apply. |
| 2026-01-15 04:49:15 | “I disprove this directly in the paper… mythical photon”; “I prove … required relation … process of elimination”; “pedagogy completely wrong and I have proven it.” | B-3mcgrt7rl4l25 / jyssg25 / jytrp25 / jyuqx25 / jywpl25 / jyxot25 | Strong claims contradicted by paper's spinless scope, no Dirac/gravity/soliton solution, and Appendix A/B status. |
| 2026-02-26 14:54–14:55 | “deriving … Klein-Gordon/Dirac … from an aether-like mesh model”; “electron is basically the perfect clock … all of QM falls out.” | B-3mfrh7rvj7t2q / rwx4l2q / c6bk7d2q | Paper says Dirac not derived, spin not accounted, no aether mesh model, no soliton solution; “perfect clock” quote exists pp. 30, 46 but limited scope. |

---

## 7. Coverage gaps, confidence, and next checks

**Coverage gaps**

- **Full X timeline not accessible:** login-walled; only root X capture + selected FxTwitter JSON + third-party Bluesky mirror. The mirror covers 4,199 posts but is a republication and marks some items `[OUTDATED]`. X edit history, deleted replies, and the “two really stupid errors” equation image are unavailable; exact original versions/times are `[UNVERIFIED]`. The mirror timestamps (e.g., 21 Dec 06:47) are mirror capture/repost times; X root creation is 17 Dec 17:00:36 UTC.
- **No independent peer review, replication, or expert evaluation** was located in the supplied record; metadata lists a Zenodo working paper. Absence of review is not a proof of wrongness; it bounds external corroboration.
- **No access to separate work** behind C-19 (“aether-like mesh model” Dirac derivation); supplied paper does not contain it. If it exists elsewhere, it is `[UNVERIFIED]` and outside this artifact audit.
- **Historical/priority claims** (Hestenes/Consa lineage, Poincaré derivation priority, “no one has approached this”) were not exhaustively checked against primary historical literature; `[UNVERIFIED]`. Limited web searches found classical Compton treatments (Schrödinger 1927; EJP 1983) and anti-photon/semiclassical literature; no exact prior `8/e^7` source was located, but the search is not exhaustive.
- **Standard-physics interpretive claims** (ontic photon, Bell/nonlocality, realism) are philosophically contested; our verdicts distinguish what is standard/axiomatic (Bell theorem scope, QED predictions, E=ℏω general) from interpretive positions. No protected-trait, identity, mental-state, or location inference is made.
- The paper's full Lagrangian uniqueness proof (dimension-3/4 monomial elimination, integrability conditions) was not independently re-derived here; we rely on the paper's own statements and explicit scope admissions. That detailed algebra is a separate specialist check.

**Confidence**

- **High confidence** in numeric reproductions (root α=0.0074104; errors; 8/e^7; Table 1/2 arithmetic; γ=2 vs 1/(2π) domain) and in direct document quotes/page references.
- **High confidence** that the public fine-structure headline is contradicted by Appendix C's own rejection and that “Dirac/gravity/all QM” claims are contradicted by the paper's explicit scope statements.
- **Medium confidence** in broad standard-physics judgments about photon ontology/Bell realism because these involve interpretive choices and because the paper's Appendix A/B are arguments rather than derivations; however, the public “disprove/proven” wording is unsupported regardless.
- **Low/unverified confidence** on prior-art novelty, exact X edit history, and any separate unpublished mesh-model work.

**Next discriminating checks**

1. Obtain archived/X edit history and full reply thread for X-root to establish when `UPDATE:` was added and whether a retraction was posted; ask the author for the exact “two really stupid errors” and the removed equation image.
2. Obtain any separate manuscript for the claimed “aether-like mesh” Dirac derivation (C-19); if none exists, record C-19 as unsupported.
3. Ask for the derivation of the integer 7 in `8/e^7` and of γ=2/β=κ=1/δ=1.615; test whether any parameter-free derivation yields these without inputting α/r_e.
4. Independent specialist re-check of the paper's Lagrangian uniqueness derivation (bilinear ansatz, U(1) restriction, nonlocal force).
5. Search primary literature for prior fine-structure/ring-vortex/vortex-inductance approximations and for `8/e^7`; compare novelty claims.
6. If any new derivation is offered: require prediction of α from independently specified geometric/dynamical parameters at precision comparable to CODATA (or explicit approximation order), and prediction of a discriminating observable (e.g., Klein–Nishina cross-section or photon-statistics test) rather than kinematic identities.
