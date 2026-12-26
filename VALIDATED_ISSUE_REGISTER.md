# Validated Issue Register — Third-Wave Normalization + Wave-4/5/6/7/8/9 Validation

**Audit ID:** `audit-korobochka-2026-12-24` (Waves 3–9)
**Audit date:** 2026-12-24. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104-page PDF; public claims C-01–C-22 and third-party Bluesky mirror.
**Scope:** normalized register of (A) the 90 canonical first-wave A–E rows from [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) / [`RED_TEAM_AUDIT.md`](RED_TEAM_AUDIT.md), (B) the 207 second-wave new findings, (C) the 26 new third-wave findings, (D) duplicates/false positives/withdrawn items, (E) programmatic summary counts, (F) key Wave-3 corrections/errata, (G) the 24 new Wave-4 final-validation findings, (H) Wave-4 corrections/errata, (I) the 3 Wave-5 residual findings, (J) Wave-5 corrections/audit-QA notes, (K) the 4 Wave-6 residual findings, (L) Wave-6 media/citation reconciliation notes, (M) the 1 Wave-7 residual finding, (N) the Wave-8 source-closure note (no new rows), and (O) the Wave-9 source-closure and claim-completeness note (no new rows).
**Validation sources:** Wave 3 — [`audits/25-redteam-math-validation.md`](audits/25-redteam-math-validation.md), [`audits/26-redteam-foundations-validation.md`](audits/26-redteam-foundations-validation.md), [`audits/27-redteam-experimental-citation-validation.md`](audits/27-redteam-experimental-citation-validation.md), [`audits/28-redteam-mirror-validation.md`](audits/28-redteam-mirror-validation.md), [`audits/29-redteam-aics-external-validation.md`](audits/29-redteam-aics-external-validation.md), [`audits/30-redteam-provenance-validation.md`](audits/30-redteam-provenance-validation.md). Wave 4 — [`audits/31-final-critical-validation.md`](audits/31-final-critical-validation.md), [`audits/32-final-major-validation.md`](audits/32-final-major-validation.md), [`audits/33-final-paper-gap-hunt.md`](audits/33-final-paper-gap-hunt.md), [`audits/34-final-mirror-gap-hunt.md`](audits/34-final-mirror-gap-hunt.md), [`audits/35-final-numeric-validation.md`](audits/35-final-numeric-validation.md), [`audits/37-final-public-claim-audit.md`](audits/37-final-public-claim-audit.md) (no audit 36 exists). Wave 5 — [`audits/38-wave5-provenance-and-primary-source-audit.md`](audits/38-wave5-provenance-and-primary-source-audit.md), [`audits/39-wave5-deep-equation-and-model-audit.md`](audits/39-wave5-deep-equation-and-model-audit.md), [`audits/40-wave5-residual-mirror-and-history-audit.md`](audits/40-wave5-residual-mirror-and-history-audit.md). Wave 6 — [`audits/41-wave6-exhaustive-mirror-review.md`](audits/41-wave6-exhaustive-mirror-review.md), [`audits/42-wave6-media-and-citation-crosscheck.md`](audits/42-wave6-media-and-citation-crosscheck.md). Wave 7 — [`audits/43-wave7-residual-gaps-and-operator-basis.md`](audits/43-wave7-residual-gaps-and-operator-basis.md). Wave 8 — [`audits/44-wave8-source-closure-and-inner-consistency.md`](audits/44-wave8-source-closure-and-inner-consistency.md). Wave 9 — [`audits/45-wave9-source-closure-and-claim-completeness.md`](audits/45-wave9-source-closure-and-claim-completeness.md).
**Overall verdict:** **NO-GO unchanged** (see [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md)); Wave 4 confirms all 16 Critical and revalidates 70/78 Major rows plus adds 24 new findings (0 Critical, 1 Major, 7 Medium, 16 Minor) without reversing any core finding. Wave 5 closes the main provenance-capture gaps, adds deep equation checks, and records 3 new residual findings (0 Critical, 0 Major, 1 Medium, 2 Minor). Wave 6 exhausts the residual mirror clusters, OCRs the paper-adjacent media, resolves the two remaining bibliographic identities, and records 4 new mirror findings (0 Critical, 0 Major, 3 Medium, 1 Minor). Wave 7 closes the reachable operator-basis and source gaps, records 1 new Minor operator finding (`W7-OP-01`), and logs the remaining access-limited items in [`OPEN_GAPS.md`](OPEN_GAPS.md). Wave 8 resolves Figure 5 provenance and identifies the X root video as a third-party explainer; it adds no new finding rows.

---

## 1. Methodology and normalized severity definitions

**Evidence labels:** `[OBSERVED]`, `[DERIVED]`, `[INFERENCE]`, `[UNVERIFIED]`; full derivations and quotations live in the linked audit reports. The mirror is a **third-party permissioned republication**, not independent corroboration; the full X timeline was **not** read. No personal identity, protected-trait, location, or intent inference is made.

**Normalized severity definitions (used in every table):**

| Level | Definition |
|---|---|
| **Critical** | Invalidates a headline thesis/public claim or directly reverses a load-bearing source. |
| **Major** | Material load-bearing error or overstatement that substantially weakens a central claim; does not by itself invalidate the entire headline. |
| **Medium** | Local error or gap that weakens a claim without overturning it. |
| **Minor** | Metadata, typography, notation, isolated citation gap, or illustrative overstatement. |

**Mapping and override rules.** Prior `Critical` → **Critical**; prior `High`, `High/Medium`, and `Medium/High` → **Major** unless a Wave-3 report explicitly corrects the severity; prior `Medium` → **Medium**; prior `Low` → **Minor**; prior `Low–Medium` → **Medium** (higher band) unless explicitly normalized lower (e.g., `15-CIT2-02`, `23-EX-06` → Minor). Raw labels are retained in the **Raw** columns; third-wave overrides are stated in the status/correction cells and in Part F. W3 status categories: `Validated`, `Partial` (partially validated), `Duplicate`, `Not rechecked`, and for new W3 findings `New/W3-derived`. Withdrawn/false-positive items are excluded from severity counts (Part D).

**Row-counting convention.** Part A reproduces all 90 canonical rows; Part B reproduces all 207 second-wave new IDs; Part C lists all 26 W3 new IDs. Counts are **raw row counts**, not independent unique-issue counts. Several rows are exact duplicates or cross-report overlaps and are flagged; a deduplicated/overlap caveat is given in Part E. `11-EQ-03` is unassigned/absent; `22-RC-01`–`RC-15` are audit-QA corrections, not artifact findings.

---

## 2. Validation summary — audits 25–30

Each row uses the report's own summary/table. "New W3" counts are the new findings recorded in that report.

| Report / team | Rows checked | Scope checked | Validated | Partially validated | Duplicate | False positive / withdrawn | Unverified | New W3 findings |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **25** — Math/equation validation | 90 consolidated rows | All 256 equations screened; duplicates grouped; `SYM-13` Figure 6 excluded as figure finding | 68 | 6 | 15 | 1 (`21-SYM-12` Eq. 166 FP; `SYM-13` excluded) | 0 rows (subclaims: dim-6 list/code; future completion) | 4 (`W3-MATH-01`–`04`; all Minor) |
| **26** — Foundations/ontology/literature | 56 required-tier IDs | Audit 00/07/08 + GAP-02–10, GAP-19–23; secondary rows documented separately | 48 | 3 | 5 | 0 whole findings (F-06 `g=1` partial subclaim FP) | 0 | 5 (`W3-FND-01`–`05`: 1 Major, 4 Medium) |
| **27** — Experimental/figures/history/citations | 78 assigned rows | Audit 03:14, 04:18, 13:21, 14:14, 15:11; all 82 references rechecked | 70 | 4 | 1 | 1 (`15-CIT2-01` withdrawn; `15` §9 map corrected) | 2 (`04-L-36`/`15-CIT2-05`) | 3 (`W3-EC-01`–`03`; all Minor) |
| **27** — First-wave RED_TEAM C rows | 10 citation rows | C-01–C-10 | 8 | 2 | 0 | 0 | 0 | — |
| **28** — Mirror physics/engineering validation | 24 Critical/High rows | Findings in 17/18/20; 4,199-row residual scan (3,596 uncited; 799 broad / 523 strong keyword matches) | 22 | 2 (`17-MP-03`, `20-INV-02`) | 0 exact (overlaps consolidated in §3) | 0 | 0 | 3 (`W3-MIR-01`–`03`: 2 Medium, 1 Minor) |
| **29** — AI/CS/crypto + external-X validation | 32 existing rows | 25 audit 19 + 7 audit 23; 4,199-row AI/crypto rescreen; 104 external thread PDFs screened | 29 | 2 (`19-MA-03`, `23-EX-03`) | 1 full (`19-MA-06` = `17-MP-24`) + 2 partial (`19-MA-21`, `19-MA-23`) | 0 | 0 as findings | 5 (`W3-AI-01`–`05`: 2 Medium, 3 Minor) |
| **30** — Provenance/metadata/chronology | 30 rows (12 PROV + 18 INV) + 22 C | Record/file hashes, citation graph, mirror recounts; 1 PROV audit-limitation row (`24-PROV-12`) | 23 (9 PROV + 14 INV) | 5 (1 PROV + 4 INV) | 1 (`24-PROV-11`) | 0 | 0; 22/22 C quotes checked | 6 (`W3-PROV-01`–`06`: 2 Medium, 4 Minor) |

**Report-level normalized severity summaries (from each report):**
- **25:** 90 consolidated rows: 68 Validated, 6 Partially validated, 15 Duplicate, 1 False positive; no new Critical/Major/Medium equation defect; 4 new Minor. Known non-errors confirmed (Eqs. 148–151 `c` factors; Eq. 232; Eq. 4; Eq. 5; Eqs. 254–256 algebra exact apart from model/domain failures).
- **26:** 56 required-tier IDs → 48/3/5/0/0; after merging 5 exact duplicates, 51 unique = **10 Critical, 31 Major, 7 Medium, 3 Minor**. With 5 new W3-FND: 56 unique = **10 Critical, 32 Major, 11 Medium, 3 Minor**.
- **27:** 78 assigned rows = 70 Validated, 4 Partially validated, 1 Duplicate, 2 Unverified, 1 withdrawn/false positive; normalized **1 Critical, 11 Major, 26 Medium, 39 Minor, 1 withdrawn**. RED_TEAM C rows: **1 Critical, 3 Major, 3 Medium, 3 Minor**.
- **28:** 24 Critical/High findings: 22 Validated, 2 Partially validated, 0 false positive, 0 unverified, 0 exact duplicates; 3 new W3-MIR.
- **29:** 25 audit-19 rows: 5 Validated Major, 1 downgraded Medium (`MA-03`), 11 Medium validated, 7 Minor validated, 1 duplicate (`MA-06`); 7 audit-23 rows: 2 Major, 3 Medium, 2 Minor; 0 false positives; 2 partial duplicates; 5 new W3-AI; 17 prior-report corrections.
- **30:** PROV-01–12 = 9 Validated, 1 Partially validated, 1 Duplicate, 1 audit-limitation; no Critical/Major; Medium 7, Minor 5. INV-01–18 = 14 Validated, 4 Partially validated; Major 3 (`INV-02`, `05`, `06`), Medium 11, Minor 4. 6 new W3-PROV (2 Medium, 4 Minor).

---

## 3. Part A — Canonical first-wave register (90 rows), grouped by normalized severity

Raw labels are the original first-wave labels. Status is the Wave-3 result mapped to the best matching finding/component; `Not rechecked` means no Wave-3 table row maps directly to the master row. All rows retain their canonical IDs.

### A.1 Critical (12 rows)

| ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| A-01 | Critical | **Critical** | No soliton solution constructed; nonlocal nonlinear force unspecified; existence asserted from “realism” (p. 89; p. 43; p. 86 n. 64). | **Validated** — audit 26 A-01/F-03/F-17/L-03; audit 25 `02-F-01`. |
| A-02 | Critical | **Critical** | χ defined not derived; E=χω and p=χk kinematic; χ=ℏ fitted; one species (p. 23 Eq. 14; pp. 24–25). | **Validated** — audit 26 A-02/F-16/L-12; audit 27 C-10/C-09. |
| A-03 | Critical | **Critical** | “Most general/unique Lagrangian” fails: KG reverse-engineered, heuristic cutoff, dim-6 parameters, omitted operators (pp. 41–52). | **Validated** — audit 25 `02-F-01/F-05/F-11`; audit 26 L-04; extended by Critical `16-GAP-01`. |
| A-04 | Critical | **Critical** | “No postulates/no new physics” false; ≥15 assumptions/fitted inputs; p. 89 “just a restructuring”. | **Validated** — audit 26 F-03 (wording: not all premises “hidden”; count illustrative). |
| A-39 | Critical | **Critical** | QM not delivered beyond a spinless wave equation: no Born rule/measurement, spin/statistics, multiparticle entanglement; local L vs asserted nonlocal Bell correlations. | **Validated** — audit 26 A-03/F-02/L-02; audit 25 `16-GAP-01` context. |
| B-01 | Critical | **Critical** | Process-of-elimination non-exhaustive, question-begging, contradicted by paper’s own admissions (pp. 13–17, 88). | **Validated** — audit 26 F-01; `08 A-12` duplicate. |
| B-02 | Critical | **Critical** | Spin used to eliminate point/rigid rivals, then omitted; model fails own §4 spin/gravity/pair-creation conditions. | **Validated** — audit 26 F-02; `16-GAP-04` duplicate. |
| B-03 | Critical | **Critical** | Appendix B evades Bell: classical field is beable/hidden-variable space; nonlocality asserted not formalized; causality unpostulated. | **Validated** — audit 26 F-04; L-07 duplicate. |
| C-01 | Critical | **Critical** | Pippard 1953 [52] explicitly doubts London theory; p. 65 cites [49–52] as confirming London; [49] wrong title. | **Validated** — audit 27 C-01/`04-F-01` (also `03-F-13` duplicate). |
| D-01 | Critical | **Critical** | Public “fine structure mystery solved” contradicted by Appendix C rejection; root +1.549% not 1.2%; −3%/+7% range false; `8/e^7` coincidence. | **Validated** — audit 26 F-21/A-13; audit 30 C-02/C-03/`W3-PROV-06`. |
| E-01 | Critical | **Critical** | “First derivation” contradicted by Madelung, Bohm, Nelson, Wallstrom, de Broglie double solution, Drezet, Gomila, PCSFT; p. 89 “just a restructuring”. | **Validated** — audit 26 L-01/F-10. |
| E-02 | Critical | **Critical** | Electron soliton unconstructed; Derrick/Hobart/Coleman not evaded; electron-size/g−2/EDM/pair-instability bounds ignored. | **Validated** — audit 26 L-03/L-05. |

### A.2 Major (42 rows)

| ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| A-05 | High | **Major** | ψ=√ρe^{iθ} and ρ=T⁰⁰/∫T⁰⁰ are ansatz not derived; ψ,ρ,θ not Lorentz-invariant as claimed. | **Validated (component)** — audit 25 crosswalk row 37 (norm Medium component; label explicitly component, per audit 31 §7); audit 01 not re-tabled. |
| A-06 | High | **Major** | Charge density ∝T⁰⁰ conflicts with exact Coulomb flux at λ̄C; tail energy ≈1.864 keV (0.365% m_ec²). | **Validated** — audit 25 crosswalk row 33. |
| A-07 | High | **Major** | Linear Maxwell stress/Poynting used for a theory requiring nonlinear/nonlocal EM; source term dropped. | **Validated** — audit 25 crosswalk rows 10/13. |
| A-09 | High | **Major** | Coarse-graining P^μ=χK^μ asserted not proved; energy-weighted momentum vs phase-gradient average. | **Validated (component)** — Wave 4 audit 32 recheck of p. 25; audit 25 crosswalk row 31 was misattributed (`E=χω`/A-02); component norm Medium. |
| A-10 | High | **Major** | KG/Schrödinger reverse-engineered from assumed dispersion; non-unique; linear KG has no soliton/confinement. | **Not rechecked in W3** — audit 01 not re-tabled; `02-F-01/F-05/F-11` validate KG/uniqueness components. |
| A-19 | High | **Major** | Covariant A² term sign wrong in (100)/(168)/(190) vs variation and spatial (179)/(191); Eq. (169) inherited. | **Validated** — audit 25 `02-F-02`/`11-EQ-05`/`21-SYM-03`. |
| A-20 | High | **Major** | Eq. (147) exact sign error: −(ω0−g1φ/2)² should be −(ω0+g1φ/2)²; flips V sign vs own KG/charge convention. | **Validated** — audit 25 `02-F-03`/`11-EQ-04`/`21-SYM-01`. |
| A-22 | High | **Major** | London equation conditional mean-field check; imports phase rigidity, constant n_s, E=0, measured λ_L; Pippard contradicts. | **Validated** — audit 25 `02-F-04`; audit 27 `03-F-05`. |
| A-23 | High | **Major** | “Maximal coupling” basis incomplete; dim-5 parity restriction unsupported; dim-6 enumeration unpublished/unverified. | **Validated** — audit 25 `02-F-05`. |
| A-24 | High | **Major** | Global θ0 phase invariance conflated with local gauge invariance; final L is minimal coupling with compensating phase never stated. | **Validated** — audit 25 `02-F-06`. |
| A-29 | Low | **Major** | Transcription/typos: Eq. 100 missing factors; Eq. 185 z/x; Fig. 6 labels; Fig. 3 axis scale; “Eq. 198 R_H” vs R∞. | **Partially validated** — audit 27 `03-F-08`/`03-F-12`/`13-FT-06`; Fig. 3 component re-normalized Major; coordinate/notation slips Minor. **Wave 4 (audit 32): bundle; Major component is `13-FT-03`; not an independent Major.** |
| A-30 | High | **Major** | Room-temperature step drops positive A_ν\lvertψ\rvert² density using “decoherence”; random phases do not null \lvertψ\rvert² (p. 62 Eq. 173). | **Validated** — audit 26 A-06; audit 25 Eq. (173) correction; audit 27 `03-F-05`. |
| A-31 | High | **Major** | Eq. (234) Compton formula missing 2π; correct shift is h/(mc)(1−cosθ). | **Validated** — audit 27 `03-F-02`; audit 25 Eq. (234). |
| A-32 | High | **Major** | Blackbody section restates Planck law, imports E_n=nhf0; no derivation of mode density/mean energy. | **Validated** — audit 27 `03-F-01`. |
| A-33 | High | **Major** | “ω0 independent of ℏ” circular in implementation: Table 1 E→f uses h; Table 2 uses m_e,ℏ. | **Validated** — audit 27 `03-F-03`. |
| A-40 | High | **Major** | No allowed pure-EM soliton window: at λ̄C field ≈αE_c and energy ≈1.86 keV; r_e 137E_c; 10⁻²⁰ m ≈72 GeV. | **Validated** — audit 26 A-09. |
| B-04 | High | **Major** | Point-particle elimination relies on classical pathologies/QFT category errors (renormalization, spin, Lamb shift, l=0 density). | **Validated** — audit 26 F-05. |
| B-05 | High | **Major** | Rigid-body elimination overgeneralized: g=1 assumes identical distributions; hidden radius; Poincaré stress replaced by unknown force. | **Partially validated** — audit 26 F-06; the `g=1` bullet is partly a false positive because the paper qualifies “assuming identical charge and mass distributions”. |
| B-06 | High | **Major** | Poincaré “La fin de la matière” quoted as absolute while essay is tentative and notes Kaufmann; “positive electrons” anachronism. | **Validated** — audit 26 F-07; exact sentence is from 1908 *Science and Method*, not the 1906 essay. |
| B-07 | High | **Major** | QFT/Lamb/Casimir/Kelvin/Maxwell/Skyrme misrepresented; Skyrme called QCD competitor while own footnote says effective large-N QCD. | **Validated** — audit 26 F-08. |
| B-08 | High | **Major** | Soliton analogies (hurricane, traffic, fiber) and generic pass-through claim do not establish a 3+1D EM soliton. | **Validated** — audit 26 F-09. |
| B-09 | High | **Major** | Priority/novelty claim unsupported; “Poincaré proved Maxwell from conservation+Lorentz” overstated/false. | **Validated** — audit 26 F-10. |
| B-10 | High | **Major** | Exclusion of Q-balls/Skyrmions/dark solitons/compactons/Hopfions incomplete; nonlocality loophole unproved. | **Validated** — audit 26 F-11. |
| B-11 | High | **Major** | Breather exclusion relies on overbroad radiation claim and misused lifetime bounds; Zitterbewegung inconsistent. | **Validated** — audit 26 F-12. |
| B-12 | High | **Major** | Euler–Heisenberg/Schwinger discussion speculative; EH invalid near E_c; stability claimed “not eliminated” without model. | **Validated** — audit 26 F-13. |
| B-13 | High | **Major** | Vorticity conservation → fixed frequency not derived; superfluid “Lorentz invariance” analogy flawed. | **Validated** — audit 26 F-14. |
| B-14 | High | **Major** | “ω0 measured independently” is a low-precision consistency check with selected rows/error bars, not definitive soliton test. | **Validated** — audit 26 F-15/A-10; audit 27 `03-F-03/F-04`. |
| B-15 | High | **Major** | §12 soliton-existence argument non sequitur; Newton analogy fails; nonlocality both necessary and “does not participate”. | **Validated** — audit 26 F-16/F-17. |
| B-16 | High | **Major** | Appendix A mathematical error on g²(0) bound; “photon postulate” strawman; empirical record (Kimble 1977, Grangier 1986, Thorn 2004) not engaged. | **Validated** — audit 26 F-18; L-08 duplicate. |
| B-17 | High | **Major** | Appendix C ring-model rejection circular/overgeneralized; α inserted via a=r_e=αλ̄C; sensitivity claim numerically false. | **Partially validated** — audit 26 F-19; “circular geometry” overstated (self-consistent/tuned ansatz importing r_e); sensitivity false stands. |
| B-18 | High | **Major** | Appendix C universality/ℏ-variation speculation contradicts §§7/12; “all experiments used electrons”/muonic-H claims unsupported. | **Validated** — audit 26 F-20 (wording on muonic hydrogen tightened). |
| C-02 | High | **Major** | [64] Soffer & Weinstein cited for “indefinite Rabi oscillations”; actual paper is nonlinear KG resonance/radiation damping/metastability. | **Validated** — audit 27 C-02/`04-F-02`. |
| C-03 | High | **Major** | [77] Khrennikov 2010 no matching record; conflates 2006 FPL paper; [21] Wüthrich SEP entry does not exist. | **Validated** — audit 27 C-03/`04-F-04/F-05`. |
| C-05 | Medium–High | **Major** | [33] Huntemann limit ~1.6×10⁻¹⁶/yr on m_p/m_e, not 10⁻¹⁸ electron-mass stability; Borexino [32] channel-specific. | **Validated** — audit 27 C-05/`04-F-06` (explicit norm Major). |
| D-02 | High | **Major** | Retraction lag/timeline inconsistency: root remains live; walk-backs scattered in replies/mirror; “chapter 11” derivation absent. | **Duplicate** — Wave 4 (audit 32 §5.1; audit 37): same issue as `20-INV-02`; content validated; count once. |
| D-03 | High | **Major** | “Dirac/gravity/all QM/aether-like mesh/proven pedagogy” unsupported or contradicted by paper scope. | **Validated** — audit 26 F-21/A-13. |
| D-04 | High | **Major** | LLM agreement used as validation (“10 different instances”, “all LLMs agree”); no logs; later “two really stupid errors”; disagreement pre-labelled “QED bias”. | **Validated** — audit 26 F-21; audit 29 `19-MA-23` partial duplicate of 05 F9/06 V-08. |
| D-05 | High | **Major** | “Zero new physics”/“process of elimination without postulation” overclaims; hidden assumptions/fitted constants. | **Validated** — audit 26 F-21/F-03. |
| D-06 | High | **Major** | “Independent of ℏ”/“no ℏ needed”/“definitive test” overstate a three-row kinematic consistency check. | **Validated** — audit 26 F-15/A-10; audit 27 `03-F-04`. |
| E-03 | High | **Major** | Electron-soliton/Zitter lineage omissions and critiques (Hestenes, Barut, Fleury–Rousselle 2025, dos Santos–Fleury 2025). | **Validated** — audit 26 L-10. |
| E-04 | High | **Major** | QED renormalization characterized as pathology/curve-fitting; precision tests (g/2, α running, Lamb shift) not engaged. | **Validated** — audit 26 L-06/L-05. |
| E-05 | High | **Major** | Bell/photon literature incomplete; loophole-free Bell tests and photon-optics record not engaged; no multiparticle entanglement derivation. | **Duplicate** — audit 26 L-07(L-08) merged into B-03/B-16 (Critical/Major); kept for traceability. |

### A.3 Medium (27 rows)

| ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| D-07 | Medium–High | **Medium** | Epistemic posture: conspiracy framing, numerology, self-described “perfect clock/all QM”; credibility finding, not a load-bearing technical claim. | **Validated (Wave 4)** — audit 32 recheck; Major→Medium recommended and applied; no mental-state/intent inference. |
| A-08 | High | **Medium** | Rest-frame k^μ=(ω0/c,0,ky,kz) contradicts dispersion unless local/aggregate distinguished. | **Partially validated / Duplicate `21-SYM-05`** — audit 25 crosswalk row 23: High→Medium corrected; no strict local mass-shell contradiction; local/aggregate conflation. |
| A-11 | Medium | **Medium** | Phase/Fourier/action sign inconsistency; θ=ωt−kx vs standard Fourier in Eq. 62; Eq. 35 vs Eq. 70 action sign. | **Validated** — audit 25 `21-SYM-06`. |
| A-12 | Medium | **Medium** | Center-of-energy first moment logarithmically divergent for Coulomb tail (p. 23 Eq. 15). | **Validated** — audit 25 crosswalk row 15. |
| A-13 | Medium | **Medium** | “Frequency speeds up” confuses lab phase frequency with proper clock rate; “no speed limit/postulate superfluous” not shown. | **Not rechecked in W3**. |
| A-14 | Medium | **Medium** | Current continuity and Hamilton–Jacobi asserted before field equation; phase multivalued/circulation unresolved. | **Validated** — audit 25 crosswalk row 40 (single-valued phase requirement). |
| A-15 | Medium | **Medium** | S³/Hopf/SU(2) “necessity” unsupported; ψ nondifferentiable at ρ=0. | **Not rechecked in W3**. |
| A-16 | Medium | **Medium** | Eq. (65) 1D ∂x² promoted to 3+1D □ without justification; Eq. (67) notation gap. | **Validated** — audit 25 crosswalk rows 65–67; `W3-MATH-03` adds earlier promotion at Eq. (62). |
| A-21 | Medium | **Medium** | Noether current Eq. (112) and compatibility Eq. (114) sign errors; g2 survives only through cancellation with A-19. | **Validated** — audit 25 `02-F-07`/`21-SYM-03`. |
| A-25 | Medium | **Medium** | Schrödinger derivation restricted to static electrostatic, positive-frequency, moderate-potential envelope; drops A² leading for magnetic fields. | **Validated** — audit 25 `02-F-08`. |
| A-26 | Medium | **Medium** | “Bilinear property” only for fixed external potential; L_int is cubic/quartic; self-consistent system nonlinear. | **Validated** — audit 25 `02-F-09`. |
| A-27 | Medium | **Medium** | Dimensional/power-counting heuristic; [ψ],κ dimensions inconsistent with kinetic normalization. | **Validated** — audit 25 `02-F-10`. |
| A-28 | Medium | **Medium** | “Unique non-dissipative second-order PDE” not proved; exclusions physical/phenomenological; dispersion already encodes KG. | **Validated** — audit 25 `02-F-11`. |
| A-34 | Medium | **Medium** | Table 1 provenance/uncertainty: two Cs rows same student report, Tl row textbook; ±3.9 scatter not angle error (±10.7/±6.5). | **Validated** — audit 27 `03-F-04`. |
| A-35 | Medium | **Medium** | Hydrogen section qualitative; no transition probabilities; Eq. (198) yields R∞ not R_H. | **Partially validated** — audit 27 `03-F-08` (Eq. 198 R∞; Fig. 6 wording corrected), `03-F-09`; audit 25 Eq. (198). |
| A-36 | Medium | **Medium** | §11.3 Flux Closure absent (placeholder); heavy reliance on incomplete section for London/flux claims. | **Validated** — audit 27 `03-F-07` + `13-FT-01`. |
| A-38 | Low | **Medium** | Appendix C 98.75% fit using γ=2 then rejected; geometric γ=1/(2π) gives ~0.625%/no real α solution; `8/e^7` and 0.03%/1.2% X-only. | **Validated** — audit 27 `03-F-10` (norm Medium override); audit 25 Eqs. (255)–(256); `21-SYM-21`. |
| B-19 | High | **Medium** | Background/history errors and internal inconsistencies (Planck/Einstein, Kelvin/Maxwell, Compton, Schrödinger priority, Skyrme). | **Validated** — audit 26 F-22; audit 26 correction #17: history cluster Medium (the raw High also aggregates `04-F-03/F-11`). |
| C-04 | Medium–High | **Medium** | [47] Planck 1901 already has Energieelemente and h; “quanta came later because of Einstein” distorted. | **Validated** — audit 27 C-04/`04-F-03` (explicit norm Medium). |
| C-06 | Medium | **Medium** | [43] Schwinger Nobel mis-cited; [35]/[36] Zitter dispute misread and author list wrong; [49] title; missing primary sources. | **Partially validated** — audit 27 C-06; narrow `[35]/[36]` “dispute” wording (author-list defect stands). |
| C-07 | Medium | **Medium** | [62]/[63] Aharonov–Bohm 1961 not “natural line broadening” counterexample; [73] narrower; [82] δ not NLSE δ. | **Validated** — audit 27 C-07; `04-L-28/L-33/L-39`. |
| C-10 | Medium | **Medium** | Bibliography relies on fringe/heterodox sources for anti-photon/topology claims; confabulated [21]; critical points under-sourced. | **Validated** — audit 27 C-10. |
| D-08 | High | **Medium** | Downstream citation laundering: Zaiken Zenodo 18129852 calls “Koro” paper exact analytic α derivation with false title. | **Validated** — audit 30 `24-PROV-03` (norm Medium); same finding as `24-PROV-03`; no intent inferred. |
| D-09 | Medium | **Medium** | Capture limits: X timeline login-walled; mirror third-party republication; edit history/removed image unavailable. | **Not rechecked in W3** — access limits re-noted in audit 30 §7. |
| E-06 | Medium | **Medium** | Compton “fresh treatment” algebraically standard; ω0 standard Compton frequency c/λ_C; data selected/crude. | **Duplicate** — audit 26 L-11 merged into F-15/B-14 (Major). |
| E-07 | Medium | **Medium** | Stability/citation overstatement; Huntemann factor mismatch; Schwinger field identity; SLAC E-144/LUXE context omitted. | **Duplicate** — audit 26 L-13/L-16 merged into B-11/B-12 (Major). |
| E-08 | Medium | **Medium** | No peer review/arXiv/replication; Zenodo stats are reach; OpenAlex 2 non-peer-reviewed; no code/data/soliton. | **Validated** — audit 26 L-15; audit 30 `24-PROV-02/07`. |

### A.4 Minor (9 rows)

| ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| A-17 | Low | **Minor** | 4-momentum normalization inconsistency (P=(E/c,p) vs P·P=m²c⁴). | **Not rechecked in W3**. |
| A-18 | Low | **Minor** | B=0 at rest conflicts with internal circulation/S=E×H; Eq. 9, Eq. 63 undefined/speculative; Eq. 9/247 radical typo. | **Partially validated** — audit 25 `21-SYM-04` confirms Eqs. (9)/(247) typo; High→Minor corrected; no load-bearing defect. |
| A-37 | Low | **Minor** | Thomson cross-section quoted not derived; photoelectric no equation; Pippard citations misrepresented. | **Validated** — audit 27 `03-F-13` (duplicate C-01)/`03-F-14`. |
| B-20 | Medium/Low | **Minor** | Missing/unclear citations, notation, typos; missing primary sources (see §5). | **Validated** — audit 26 F-23. |
| C-08 | Low | **Minor** | 68 OK (incl. [7] Bohm), 10 minor bib defects, 2 mismatches, 2 not found; all 82 cited. | **Partially validated** — audit 27 C-08; tally corrected to **67 OK, 11 minor, 2 mismatch, 2 no record**. |
| C-09 | Low | **Minor** | Quotations [3]–[6] accurate; Poincaré omits qualifying clause; Hobson contested; Kimble/Bell quotes accurate. | **Validated** — audit 27 C-09. |
| D-10 | Low | **Minor** | No evidence found of coordinated inauthentic amplification/bot network, fabricated data, or plagiarism; bounded no-finding. | **Not rechecked in W3** — bounded no-finding retained. |
| E-09 | Low | **Minor** | Missing primary references material to novelty/no-go/experiment (Derrick, Hobart, Coleman, Madelung, Nelson, Wallstrom, Hestenes, Bell 1964/CHSH, loophole-free tests, Compton 1923, Dehmelt, Fan, Roussy, PDG). | **Validated** — audit 26 L-17. |
| E-10 | Low | **Minor** | “Sole ontology” and “10^500 string vacua → not ontic” arguments invalid; alternative ontologies ignored not eliminated. | **Validated** — audit 26 F-01 (overlaps B-01/F-01; W3 did not re-normalize E-10 separately). |

---

## 4. Part B — Second-wave new findings (207 rows), grouped by normalized severity

All qualified IDs from `FULL_ISSUE_REGISTER.md` Part 2. Raw labels are the source-report labels. `W3 status` uses the mapped Wave-3 report. Location details remain in the linked audits and the full raw register.

### B.1 Critical (4 rows)

| Qualified ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| 16-GAP-01 | Critical | **Critical** | Dimension-3/4 operator basis and “unique” Lagrangian proof use wrong field normalization: Eq. (37) gives ∫\lvertψ\rvert²d³x=1, so [ψ]=3/2; one-ψ monomials in (90)/(97) have dimension 7/2, not 3; p. 43 admits “the value 1 is taken for consistency.” | **Validated** — audit 25 `16-GAP-01`; Wave 4 audit 33 recheck; collapses claimed dim-4 uniqueness proof (Critical). |
| 18-ME-01 | Critical | **Critical** | WTC “towers vanished / 90,000 t steel pulverized” premise contradicted: NIST 200,000 short tons is a two-tower total (≈90,700 t/tower; the 90,000 t figure is approx right); large steel members recovered; CDC dust <1% below 2.5 µm, >90% 2.5–100 µm. | **Validated** — audit 28 `18-ME-01`; Wave 4 audit 31 wording correction (contradiction is “vanished/turned to dust,” not the tonnage). |
| 18-ME-03 | Critical | **Critical** | Corrected Kuznetsov result is 6 Mt minimum; mirror “150 kT real figure” is inconsistent with its own 80 µm input (150 kT corresponds to k50≈0.08 cm, not 0.008 cm). | **Validated** — audit 28 `18-ME-03`; Wave 4 audit 31: 150 kT is in the mirror; the X correction `1834595217082892431` is external, not in the mirror (overlaps `17-MP-04`). |
| 18-ME-09 | Critical | **Critical** | Pentagon penetration model uses geometry conflicting with ASCE/NIST (thread 70° to plane, 64/68 m vs ASCE ~42° to normal, 310 ft) and an area assumption that dominates the 279 MJ result. | **Validated** — audit 28 `18-ME-09` (high confidence geometry; medium effective-resistance model). |

### B.2 Major (34 rows)

| Qualified ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| 13-FT-01 | High | **Major** | §11.3 “Flux Closure” published unfinished (“to be completed … next year”) with unrelated, uncaptioned, unnumbered image (p. 66). | **Validated** — audit 27 `13-FT-01`. |
| 13-FT-03 | High | **Major** | Figure 3 vertical scale wrong by ~10¹⁸ (ratio 9.99×10¹⁷); plotted quantity inconsistent with text. | **Validated** — audit 27 `13-FT-03`. |
| 14-HIS-01 | High | **Major** | False priority claim: Planck did not derive the paper’s electron-soliton formula. | **Validated** — audit 27 `14-HIS-01`. |
| 16-GAP-02 | High | **Major** | No derivation of ψ or its stress tensor from the EM field; two unmatched/independent energy densities. | **Validated** — audit 25 `16-GAP-02` (wording corrected to “unmatched/independent”). |
| 16-GAP-03 | High | **Major** | No antiparticle/positron sector; negative-frequency KG modes discarded while pair creation/annihilation are required. | **Validated** — audit 25 `16-GAP-03` (scope note: separate antisoliton sector could in principle be added). |
| 16-GAP-04 | High | **Major** | Scalar EFT is bosonic; does not supply spin-1/2, Fermi–Dirac statistics, or the Finkelstein–Rubinstein topological sector. | **Duplicate** — audit 26 `GAP-04` merged into F-02/B-02 (Critical); own Major retained for traceability. |
| 16-GAP-06 | High | **Major** | Full nonlinear Lorentz covariance, causality/no-signaling, energy conditions are not established; the nonlocal sector has no action. | **Validated** — audit 25 `16-GAP-06` (terminology: unitarity applies if quantized; Major stands). |
| 17-MP-01 | High | **Major** | Pentagon “missile” energy comparison backwards: Flight 77 KE ~2.33 GJ (~8.4× the 279 MJ threshold); ASCE impact mass ~82.3 t. | **Validated** — audit 28 `17-MP-01` (mass/KE refined). |
| 17-MP-02 | High | **Major** | “Only P-700” conclusion is an artifact of an imposed Mach 1 cap contradicting the P-700’s supersonic speed; P-1000/Kh-22 excluded. | **Validated** — audit 28 `17-MP-02`; Wave 4 audit 31 recommends Critical promotion of the `18-ME-10`/`17-MP-02` cluster; audit 32 retains Major — conflict recorded, count unchanged. |
| 17-MP-03 | High | **Major** | P-700 payload/launch claims factually wrong (conventional and nuclear variants; supersonic); “must always be wet launched” is overbroad title. | **Partially validated** — audit 28 `17-MP-03` (flooded-tube wet launch supported; wrong payload/speed claims stand; remains Major partial). |
| 17-MP-04 | High | **Major** | WTC “150 kT acoustic dust” model arithmetically neat but physically unsupported; Kuznetsov rock correlation extrapolated to 80 µm steel. | **Validated** — audit 28 `17-MP-04` (overlaps `18-ME-03`). |
| 17-MP-05 | High | **Major** | U-235 fission energy not “~170 MeV in gamma rays”; prompt γ ≈6.6 MeV of ~202 MeV total; fusion/fission partitions conflated. | **Validated** — audit 28 `17-MP-05`. |
| 17-MP-06 | High | **Major** | Fordow depth overstated ~10× (800 m–1 km vs ~80–90 m); MOP “useless” conclusion rests on that error. | **Validated** — audit 28 `17-MP-06` (depth Major; 8 m penetration nuance vs ~7.9 m medium-strength rock = Medium). |
| 17-MP-07 | High | **Major** | B61-13 is ~360 kt and not a hardened earth-penetrator (B61-11 is); “~700 kt” is ~2× public maximum. | **Validated** — audit 28 `17-MP-07`. |
| 17-MP-08 | High | **Major** | Earth’s magnetic-field decline overstated ~5–10× (dipole ~1% over 2005–2025; annualized surface comparison ~7×); solar expansion unsupported. | **Validated** — audit 28 `17-MP-08` (annualized ~7×, not 13×). |
| 18-ME-02 | High | **Major** | 1.94 GJ and “24-floor” argument ignores mass accumulation and total gravitational energy of the tower (~589–920 GJ; 141–220 t TNT). | **Validated** — audit 28 `18-ME-02`. |
| 18-ME-04 | High | **Major** | Sound-wave pulverization mechanism unspecified, uses wrong wave speed, and treats observed collapse duration as an independent device signature. | **Validated** — audit 28 `18-ME-04`. |
| 18-ME-10 | High | **Major** | “Only the P-700” contradicted by the thread’s own numbers and by P-1000/Kh-22. | **Validated** — audit 28 `18-ME-10`; Wave 4 audit 31 recommends Critical promotion (canonical “only P-700” row), audit 32 retains Major; conflict recorded (overlaps `17-MP-02`). |
| 18-ME-11 | High | **Major** | P-700 factual basis wrong: conventional warheads exist, missile is supersonic, armor/terminal claims unsupported. | **Validated** — audit 28 `18-ME-11` (overlaps `17-MP-03`). |
| 18-ME-12 | High | **Major** | “No plane” arguments fail on aerodynamics, wreckage, engine geometry, and hardness. | **Validated** — audit 28 `18-ME-12` (overlaps `17-MP-01`). |
| 18-ME-13 | High | **Major** | Two-wall addendum misreads ASCE record and mislabels exit-wall energy (9.48 vs 39.49 MJ; total ~90.9 MJ vs 121 MJ). | **Validated** — audit 28 `18-ME-13`. |
| 18-ME-14 | High | **Major** | Blast/lethality scaling uses an r² law where blast scales as W^(1/3); Mk2/Mk84 comparison numerically wrong. | **Validated** — audit 28 `18-ME-14`. |
| 18-ME-15 | High | **Major** | MOP/Fordow/B61-13/MOAB factual errors (depth, penetration, yield, weight). | **Validated** — audit 28 `18-ME-15` (consolidates `17-MP-06/07`). |
| 18-ME-16 | High | **Major** | Nuclear-sound thread plasma, W80 expansion, and acoustic-inversion claims physically wrong. | **Validated** — audit 28 `18-ME-16`; Wave 4 audit 32 correction: ISO 9613-1 at 20 °C/50% RH ≈**8.9 dB** at 1 kHz, ≈**56 dB** at 4 kHz, ≈**621 dB** at 15 kHz over 1.9 km (overlaps `17-MP-10`). |
| 19-MA-01 | High | **Major** | LLMs mischaracterized as Markov chains, supervised classifiers, or Gaussian processes. | **Validated** — audit 29 `19-MA-01`. |
| 19-MA-02 | High | **Major** | “You can reliably tell AI-generated text by top-k tail thinning” is false/overstated; detection is statistical and evadable. | **Validated** — audit 29 `19-MA-02`. |
| 19-MA-04 | High | **Major** | “AI is not getting cheaper” reverses the measured inference-price trend and conflates training/capex/GPU costs. | **Validated** — audit 29 `19-MA-04` (Epoch 47%/quarter is frontier/fixed-score estimate; all-model 5–10%/quarter). |
| 19-MA-05 | High | **Major** | Semiconductor geography, Fab 28, EUV, and 14900K causal claim: main claims validated, several subclaims corrected. | **Validated (main)** — audit 29 `19-MA-05` (Fab 28 not only Intel 7 fab; EUV/DUV nuance; Qatar helium share; Fab 38 cause; headcounts). |
| 19-MA-07 | High | **Major** | Wiles’s proof was not “known true due to Lean”; Robbins/EQP history is misstated. | **Validated** — audit 29 `19-MA-07` (human peer review 1995; Lean FLT 2026-09-04; EQP 1996; McCune 1997). |
| 20-INV-02 | High | **Major** | Fine-structure claim chronology, third-party `[OUTDATED]` ambiguity, and missing retraction (extends 05 F8). | **Validated** — audit 30 `20-INV-02` (X root 17 Dec 17:00:36Z; walk-back 19 Dec; C-07 mapping unresolved; no retraction observed). |
| 20-INV-05 | High | **Major** | 7 Dec 2025 scientific claims: muon/proton-radius “con”, sonoluminescence nuclear claim, JWST. | **Partially validated** — audit 30 `20-INV-05` (muon g-2 127 ppb/WP25 ~0.6σ; proton radius ~0.84 fm; sonoluminescence bubble fusion not replicated; JWST vague/unverified). |
| 20-INV-06 | High | **Major** | 19 Dec 2025 AI-chat screenshots: unlabelled “trapdoor/weapons” narrative and conditional draft validation used as proof. | **Validated** — audit 30 `20-INV-06` (image text confirmed; “10 instances” not evidenced by mirror). |
| 23-EX-01 | High | **Major** | “Photons do not exist”; E=hf allegedly follows from Lorentz invariance/SO(3). | **Validated** — audit 29 `23-EX-01` (Lamb is terminology critique; Millikan confirmed h/slope; photon = field quantum). |
| 23-EX-02 | High | **Major** | RSA 2048→4096 and “OpenSSL → sntrup761” migration advice. | **Validated** — audit 29 `23-EX-02` (NIST IR 8547 context; sntrup761 is SSH KEM not OpenSSL TLS group). |

### B.3 Medium (90 rows)

| Qualified ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| 10-EQ-04 | Low | **Medium** | `g3` sign in the corrected compatibility relation flips; merged into the Noether/compatibility sign finding. | **Duplicate** — audit 25 §3.2/`02-F-07`/`21-SYM-03`; normalized Medium (one Noether/compatibility defect). |
| 12-EQ-01 | Medium | **Medium** | Eq. (213) and descendants (214, 216, 217) omit 1/c in the time component of S^μ. | **Validated** — audit 25 `12-EQ-01` (duplicates `16-GAP-14`/`21-SYM-15`). |
| 13-FT-02 | Medium | **Medium** | Third-party images have no credit, licence, or bibliographic source (Figs. 1, 4, 5, 7; p. 66 image). | **Validated** — audit 27 `13-FT-02`. |
| 13-FT-04 | Medium | **Medium** | Figure 4 low-resolution scan, unlabelled axes, Dutch decimal commas, no source citation. | **Validated** — audit 27 `13-FT-04`. |
| 13-FT-05 | Medium | **Medium** | Figure 5 has no wavelength axis, range, instrument label, or provenance. | **Validated** — audit 27 `13-FT-05`. |
| 13-FT-06 | Medium | **Medium** | Figure 6 tick axis is a disguised wavenumber scale; tick labels not Balmer lines; caption wording wrong. | **Validated** — audit 27 `13-FT-06` (line positions correct on 1/λ scale; “several transitions mislabeled” wording corrected; Medium stands). |
| 13-FT-11 | Medium | **Medium** | Table 1 presentation: mislabelled column, missing computed values/uncertainties, ω vs f. | **Validated** — audit 27 `13-FT-11`. |
| 13-FT-13 | Medium | **Medium** | TOC/PDF bookmarks omit appendices, epilogue, references, and Appendix C subheadings. | **Validated** — audit 27 `13-FT-13`. |
| 13-FT-14 | Medium | **Medium** | PDF metadata/structure defects: no Info/XMP/tagging; duplicate `/Group` object; Type 3 fonts lack Unicode maps. | **Validated** — audit 27 `13-FT-14`. |
| 13-FT-19 | Medium | **Medium** | Table 1 Tl-208 row is outside the single-scatter kinematic bound and has no uncertainty (θ=180° gives minimum 56.279 EHz; listed 55.13). | **Validated** — audit 27 `13-FT-19`; Wave 4 audit 35 qualification: “kinematic impossibility” requires fixed electron f0 (listed 55.13 implies cosθ=−1.0457); with free f0 the row returns 120.796 EHz. |
| 14-HIS-02 | Medium | **Medium** | Blackbody chronology/conceptual errors: Wien, Rayleigh, equipartition, Planck title. | **Validated** — audit 27 `14-HIS-02`. |
| 14-HIS-03 | Medium | **Medium** | Appendix C epigraph attributed to Paul Dirac is actually Feynman (*QED*, 1985, p. 129). | **Validated** — audit 27 `14-HIS-03` (duplicate `15-CIT2-06`). |
| 14-HIS-11 | Medium | **Medium** | “Only known formal derivation of Compton scattering from classical field-soliton interaction” is an unsupported priority claim. | **Validated** — audit 27 `14-HIS-11`. |
| 15-CIT2-06 | Medium | **Medium** | p. 93 epigraph: Feynman quote attributed to Dirac. | **Validated** — audit 27 `15-CIT2-06` (duplicate `14-HIS-03`). |
| 16-GAP-05 | High | **Medium** | Electric charge quantization/topology is not derived; q remains free continuous coupling; winding number unrelated to charge. | **Validated** — audit 26 `GAP-05`; explicit downgrade High→Medium (paper explicitly excepts charge quantization, §12 p. 88). |
| 16-GAP-07 | High | **Medium** | Compton section uses opposite phase convention from §8.2, reversing electron current sign (positron-like density). | **Validated** — audit 26 `GAP-07`; explicit downgrade High→Medium (final Compton frequency shift unaffected). |
| 16-GAP-08 | Medium | **Medium** | Born rule/measurement sign/normalization inconsistent; Bohmian hidden variables invoked and denied. | **Validated** — audit 25 `16-GAP-08`. |
| 16-GAP-09 | Medium | **Medium** | θ0 “gauge” is global U(1) charge, not time-translation/energy conservation; multi-soliton relative-phase tension. | **Validated** — audit 25 `16-GAP-09`. |
| 16-GAP-10 | Medium | **Medium** | Figure 2 identifies a constant-phase wavefront with the particle worldtube; constant-phase surfaces move superluminally. | **Validated** — audit 25 `16-GAP-10` (math; figure aspect excluded). |
| 16-GAP-11 | Medium | **Medium** | Nonrelativistic expansion fails in the nuclear region invoked for the Lamb shift and l=0 penetration. | **Validated** — audit 25 `16-GAP-11`. |
| 16-GAP-12 | Medium | **Medium** | Hydrogen treats proton as external point Coulomb potential, not two-soliton bound state; no quantitative Lamb shift; 2p statement false. | **Validated** — audit 25 `16-GAP-12`. |
| 16-GAP-13 | Medium | **Medium** | Compton mixing ansatz not normalized at mid-scatter; current formula omits ∂a_{1,2}. | **Partially validated** — audit 25 `16-GAP-13` (missing ∂a terms valid; normalization requires orthogonality/phase cancellation not proved). |
| 16-GAP-14 | Medium | **Medium** | Compton S^μ missing 1/c; Eq. (217) mixes frequency/wavenumber units; “halfway” grating wavevector conflicts with cosine. | **Duplicate** — audit 25 `GAP-14` of `12-EQ-01`/`12-EQ-04`; reconfirmed. |
| 16-GAP-15 | Low–Medium | **Medium** | Table 1 rows individually disagree with exact Compton prediction (−0.65%, +2.47%, −2.04%); reported scatter not sample SD (exact 3.9685). | **Validated** — audit 25 `16-GAP-15`. |
| 16-GAP-17 | Medium | **Medium** | Eq. (198) is one equation for two unknowns; fixing g1=2e/ℏ and true R_H gives χ=1.0005446ℏ. | **Validated** — audit 25 `16-GAP-17` (extends `11-EQ-06`). |
| 16-GAP-18 | Medium | **Medium** | Derived A²\lvertψ\rvert² coefficient makes the photon massive inside the soliton (Proca self-screening); no self-consistent solution attempted. | **Validated** — audit 25 `16-GAP-18` (order of magnitude; screening length ~3.30 λ̄C ≈1.28 pm). |
| 16-GAP-19 | Medium | **Medium** | Functional-analytic domain, boundary conditions, regularization missing: ψ nondifferentiable at ρ=0, θ multivalued, distributional action. | **Validated** — audit 25 `16-GAP-19`. |
| 16-GAP-20 | Medium | **Medium** | No renormalization/EFT matching; QED-renormalization critique applies to the paper’s own UV completion. | **Validated** — audit 25 `16-GAP-20`. |
| 17-MP-09 | Medium | **Medium** | Nuclear-weapons facts: MOAB ~11 t not 2 t; SADM is fission not thermonuclear; Möhne five bombs ~21 t. | **Validated (component)** — audit 28 §5 correction (SADM package weights ~27/70 kg; “100 pound variant” still wrong). |
| 17-MP-10 | Medium | **Medium** | Nuclear-sound thread: solar-temperature comparison, W80 dimensions, nanosecond fireball, and Dirac inference are wrong. | **Partially validated** — Wave 4 audit 34: original Dirac/negative-time inference unsupported; later boxcar/Sinc correction credited only qualitatively; smartphone “~50 dB/220 m” claim uncalibrated (`W4-MIR-04`); overlaps `18-ME-16`. |
| 17-MP-11 | Medium | **Medium** | Fusion/particle teaching errors: Rutherford voltage, Coulomb-barrier “minimum”, neutron radius, cross-sections. | **Not rechecked in W3** — overlap noted with `18-ME-17`. |
| 17-MP-12 | Medium | **Medium** | “Li-6/Li-7 fission” and “U-238 fissile” are terminology errors. | **Not rechecked in W3** — overlap noted with `18-ME-17`. |
| 17-MP-13 | Medium | **Medium** | Pure-fusion and MRR claims unsupported; MOAB/MRR thread mixes policy with physics. | **Not rechecked in W3** — overlap noted with `18-ME-20`. |
| 17-MP-14 | Medium | **Medium** | Toropets 11 kT nuclear attribution unsupported; TNT bound arithmetically right. | **Not rechecked in W3** — overlap noted with `18-ME-21`. |
| 17-MP-15 | Medium | **Medium** | March 2026 “nuclear strike” claims rely on non-specific signatures; crater scaling approximate. | **Not rechecked in W3** — overlap noted with `18-ME-21`. |
| 17-MP-16 | Medium | **Medium** | Solar/plasma “Electric Universe” claims unsupported; one coronal-heating point fair. | **Not rechecked in W3**. |
| 17-MP-17 | Medium | **Medium** | Green flash is standard atmospheric optics; plasma-flow alternative unsupported. | **Not rechecked in W3**. |
| 17-MP-18 | Medium | **Medium** | E=mc² history: Einstein’s 1905 derivation not circular/plagiarized; precursors real. | **Partially validated** — audit 30 `20-INV-03` (quotes/order confirmed; priority relies on secondary sources). |
| 17-MP-19 | Medium | **Medium** | Cosmology history/claims: Lemaitre/CMB and JWST/Big Bang misstated; EHT imaging not “made up”. | **Validated** — audit 29 `19-MA-21` (CLEAN/RML sparse-prior correction; canonical parent for MA-21 EHT part). |
| 17-MP-20 | Medium | **Medium** | QM history/claims: Solvay “closed subject”, proton-radius “con”, sonoluminescence, “QM fails multi-body” overstated. | **Partially validated** — audit 30 `20-INV-05` (muon/proton + sonoluminescence confirmed; JWST vague). |
| 17-MP-21 | Medium | **Medium** | Orbital stability/Titius–Bode claims: chaos is not “no orbits”; no EM/Saturn evidence given. | **Not rechecked in W3**. |
| 17-MP-22 | Medium | **Medium** | Mars xenon excess has mainstream radiogenic/loss explanation; “nuclear war only” non-mainstream. | **Not rechecked in W3**. |
| 17-MP-23 | Medium | **Medium** | Moon–Sun–Pyramid numerology: one factor-of-2 error plus several “exact” claims that are approximate or post-hoc. | **Not rechecked in W3**. |
| 17-MP-24 | Medium | **Medium** | PN-junction explanation confuses band gap with built-in potential and “one-way” flow. | **Validated** — audit 29 `19-MA-06` canonical (barrier formula, both carrier injections, fixed ionized dopants). |
| 17-MP-25 | Medium | **Medium** | DU claims misleading; DM63/Challenger 2 compatibility wrong. | **Not rechecked in W3**. |
| 17-MP-26 | Medium | **Medium** | “G neither constant nor independent” unsupported; experimental limits tight. | **Not rechecked in W3**. |
| 17-MP-27 | Medium | **Medium** | “Light is just sound on a medium” is a category error. | **Not rechecked in W3**. |
| 17-MP-28 | Medium | **Medium** | Green/CMY/tetrachromacy: CMY right; RYB “lie” and 12% functional tetrachromacy overstated. | **Not rechecked in W3**. |
| 18-ME-05 | Medium | **Medium** | “80 µm average” dust claim is an assumption, not a measurement; 1%/99% datum misused. | **Not rechecked in W3** (WTC cluster). |
| 18-ME-06 | Medium | **Medium** | 2022 Le & Bažant paper mischaracterized as “only attempt”, “purely kinematic”, and an “FEM model”. | **Not rechecked in W3**. |
| 18-ME-07 | Medium | **Medium** | Structural description and mass/height inputs inaccurate or overconfident. | **Not rechecked in W3**. |
| 18-ME-17 | Medium | **Medium** | PHYS003/PHYS004 nuclear-weapon numbers contain internal inconsistencies and conceptual errors. | **Not rechecked in W3** — overlap noted with `17-MP-05/11/12`. |
| 18-ME-18 | Medium | **Medium** | EMP mechanism, containment, and payload claims partly wrong/contradictory; line-of-sight horizon correction. | **Validated (component)** — audit 28 §5 correction (400 km horizon ~2,290 km, not ~2,260 km; containment conclusion unaffected). |
| 18-ME-19 | Medium | **Medium** | SADM/dam claims: W54 fission, Kakhovka not 5× deeper, “nuclear-proof” quoted external-blast claim. | **Validated (component)** — audit 28 §5 correction (SADM packages ~27/70 kg; thread “100 pound variant” wrong). |
| 18-ME-20 | Medium | **Medium** | “Pure fusion has TNT-like weight-to-yield” and MRR claims unsupported. | **Not rechecked in W3** — overlap noted with `17-MP-13`. |
| 18-ME-21 | Medium | **Medium** | Toropets/Al Dhafra yield estimates: arithmetic checks, but scaling/model uncertainty is not reported. | **Not rechecked in W3** — overlap noted with `17-MP-14/15`. |
| 19-MA-03 | High | **Medium** | “Jailbroke every major AI” and “got it to design MRRs” unverified; safety-card “contradiction” overstated. | **Partially validated** — audit 29 `19-MA-03`; explicit downgrade Major→Medium (unverified anecdote; aggregate cards are lower bounds). |
| 19-MA-06 | High | **Medium** | P–N junction: band gap vs built-in barrier, one-carrier flow, “every hole filled” wrong. | **Duplicate** — audit 29 `19-MA-06` = `17-MP-24`; explicit downgrade; canonical `17-MP-24` (Medium). |
| 19-MA-08 | Medium | **Medium** | “Avogadro’s number of FLOPs” as a capability threshold is unsupported numerology. | **Validated** — audit 29 `19-MA-08` (GPT-3 ≈3.1×10²³ FLOP; 33 models/12 developers ≥10²⁵ as of June 2025). |
| 19-MA-09 | Medium | **Medium** | Scaling explanations, emergent abilities, and double descent overstated and internally inconsistent. | **Validated** — audit 29 `19-MA-09`. |
| 19-MA-10 | Medium | **Medium** | Regularization misdefined; model-collapse claim directionally supported but oversimplified. | **Validated** — audit 29 `19-MA-10`. |
| 19-MA-11 | Medium | **Medium** | “Most companies have consumed all data they can find” overstates a projected, contested limit. | **Validated** — audit 29 `19-MA-11` (core Epoch projection; 2026 web-share citations marked unverified). |
| 19-MA-12 | Medium | **Medium** | “90% of software engineers’ time in meetings and reading code” contradicted by time-use data. | **Partially validated** — audit 29 `19-MA-12` (finding valid; Microsoft Time Warp figures corrected). |
| 19-MA-13 | Medium | **Medium** | Shannon 1948 did not predict a “language-based format”; 1960s/Twitter “AI effect” claim speculative. | **Validated** — audit 29 `19-MA-13` (1948/1951 distinction corrected). |
| 19-MA-14 | Medium | **Medium** | Perceptron/Mark I history and significance overstated or imprecise. | **Validated** — audit 29 `19-MA-14` (July 1958 demo was IBM 704 simulation; physical Mark I 1959/1960; 8 response units ≠ 8-bit byte). |
| 19-MA-15 | Medium | **Medium** | LISP/FORTRAN history and McCarthy’s “motive” overstated; several factual slips. | **Validated** — audit 29 `19-MA-15` (LISP second high-level language; LISP machines existed). |
| 19-MA-18 | Medium | **Medium** | AI-economics thread mixes verified market facts with date error, unverified anecdote, unsupported capability comparisons. | **Validated** — audit 29 `19-MA-18` (Perplexity 164% scope corrected to infrastructure+model access, 2024). |
| 19-MA-19 | Medium | **Medium** | “LLMs cannot synthesise/teach; machine teaching impossible; tool ultimately useless” contradicted by 2026 results. | **Validated** — audit 29 `19-MA-19` (Lean FLT 2026; RH+GRH certified 2026-11-21; no Clay action reported). |
| 19-MA-20 | Medium | **Medium** | “Two camps” scaling story and hardware-cost estimates overgeneralized. | **Validated** — audit 29 `19-MA-20` (Chinchilla trade-off; frontier capex hundreds of millions to billions). |
| 20-INV-01 | High | **Medium** | Mirror provenance/timestamp integrity: non-author rows and footer-date mismatches. | **Partially validated** — audit 30 `20-INV-01`; explicit High→Medium; recount 18 non-author, 199 rows/203 footer dates (not 198/202); recoverable from footers. |
| 20-INV-03 | Medium | **Medium** | 2025-11-18 E=mc²/aether thread overstates priority and aether derivation. | **Partially validated** — audit 30 `20-INV-03` (quotes/order confirmed; priority analysis relies on secondary sources). |
| 20-INV-04 | Medium | **Medium** | 7 Dec 2025 notebook historical claims (Solvay “closed subject”, von Neumann/Bell, Fock). | **Partially validated** — audit 30 `20-INV-04` (quotes exact; historical specifics not independently reopened). |
| 20-INV-08 | Medium | **Medium** | “Schwinger limit lock” is an algebraic identity; “ℏ not fundamental” overstates calibration. | **Validated** — audit 30 `20-INV-08`. |
| 20-INV-09 | Medium | **Medium** | Sutcliffe & Woolley (2005) misrepresented as “quantum formalism fails”. | **Validated** — audit 30 `20-INV-09`. |
| 20-INV-10 | Medium | **Medium** | Novelty tension: “Schrödinger equation is trivial… countless realised” vs paper “first to avoid circularity”. | **Validated** — audit 30 `20-INV-10`. |
| 20-INV-11 | Medium | **Medium** | Gravity: non-linear ≠ non-local ≠ non-causal. | **Validated** — audit 30 `20-INV-11`. |
| 20-INV-12 | Medium | **Medium** | SU(2)/double-cover/“Dirac’s scissor”/knot claim absent from paper and contradicted by its scope. | **Validated** — audit 30 `20-INV-12`. |
| 20-INV-13 | Medium | **Medium** | 3.6% electron mass via Hopf/4π², “wavelength we’ve detected”, and Bohr-ratio 137 are unsupported or standard. | **Validated** — audit 30 `20-INV-13`. |
| 20-INV-14 | Medium | **Medium** | 26 Feb 2026 “aether-like mesh model”/Poincaré “medium made of light” extends C-19. | **Validated** — audit 30 `20-INV-14` (original date 28 Nov 2025). |
| 20-INV-15 | Medium | **Medium** | 28 Sep 2026 “section 10” reply endorses “spoken word/sound = matter”, not supported by section 10. | **Validated** — audit 30 `20-INV-15`. |
| 23-EX-03 | Medium | **Medium** | “Public-key cryptography broken since inception / Stuxnet / CIRG set up by Anthropic” — PKI/Stuxnet conflation valid; CIRG existence and registration partly true; inference false. | **Partially validated** — audit 29 `23-EX-03`; CIRG real/independent 21-member group; RDAP registered 2022-06-06, transferred 2026-11-23; actual result quantum asymptotic module-lattice cryptanalysis; no practical RSA break. |
| 23-EX-04 | Medium | **Medium** | AI model-compression and benchmark claims (50,000×; 62 KB model) unsubstantiated/internally inconsistent. | **Validated** — audit 29 `23-EX-04` (60 MB/62 KB ≈970–990×; 50,000× requires ~3.1 GB baseline; no artifact). |
| 23-EX-05 | Medium | **Medium** | “Transformer is obsolete” / “LLG⇔Transformer” / Lagrangian derivation unsubstantiated/promissory. | **Validated** — audit 29 `23-EX-05` (no derivation/proof/code; LLG and Transformer* undefined). |
| 24-PROV-01 | High | **Medium** | Zenodo owner profile is “Deleted user”; no visible author maintenance path. | **Validated** — audit 30 `24-PROV-01`; explicit High→Medium (reason/date of deletion unobserved). |
| 24-PROV-02 | High | **Medium** | No evidence of peer review; “private peer reviewers” unnamed and untraceable. | **Validated** — audit 30 `24-PROV-02`; explicit High→Medium (absence of evidence bounded, not proof). |
| 24-PROV-03 | High | **Medium** | Downstream Zaiken 18129852 misstates both title and result (“exact analytic derivation of α from first principles”). | **Validated** — audit 30 `24-PROV-03`; explicit High→Medium. |
| 24-PROV-04 | High | **Medium** | Citation counts inconsistent: Zenodo broker 0; DataCite 4; OpenAlex 2; no peer-reviewed citation. | **Partially validated** — audit 30 `24-PROV-04`; explicit High→Medium; only `18005877` returns 410 (`18057637`→302→`18057638`); “index-dependent and version-pair-inflated”. |
| 24-PROV-05 | Medium | **Medium** | No license/rights metadata. | **Validated** — audit 30 `24-PROV-05` (`license: null` across Zenodo/DataCite/OpenAlex; no PDF license text). |
| 24-PROV-07 | Medium | **Medium** | No code, data, supplement, or soliton numerical solution deposited or referenced. | **Validated** — audit 30 `24-PROV-07`. |
| 24-PROV-11 | Medium | **Medium** | Public promotion/attention outpaces and contradicts artifact, with no correction attached to the record. | **Duplicate** — audit 30 `24-PROV-11` of `INV-02`/audit 05 F8; core contradiction remains Major under `INV-02`. |

### B.4 Minor (79 rows)

| Qualified ID | Raw | Norm. | Short finding | W3 status / correction |
|---|---|---|---|---|
| 09-EQ-01 | Low | **Minor** | Eq. (8) uses the nonrelativistic Lorentz-force form in a Lorentz-covariant paper. | **Validated** — audit 25 §4.6 residual check. |
| 09-EQ-02 | Low | **Minor** | Eq. (35) omits the arbitrary constant phase θ0 present in Eq. (34). | **Validated** — audit 25 `21-SYM-20`. |
| 09-EQ-03 | Low | **Minor** | Eq. (54) silently reuses ω after removing the rest frequency. | **Validated** — audit 25 §4.6 residual check. |
| 09-EQ-04 | Low | **Minor** | Eq. (57) is not the inverse Fourier transform of Eq. (56) (missing normalization). | **Validated** — audit 25 `21-SYM-07`. |
| 09-EQ-05 | Low | **Minor** | Eq. (60) introduces undefined parameters β and L. | **Validated** — audit 25 `21-SYM-20`. |
| 10-EQ-01 | Low | **Minor** | Eq. (84): free-index mismatch in the gauge-unfixed Maxwell equation. | **Validated** — audit 25 `21-SYM-19`. |
| 10-EQ-02 | Low | **Minor** | Eq. (90): mixed-index shorthand for F. | **Validated** — audit 25 §4.6 residual check. |
| 10-EQ-03 | Low | **Minor** | Eq. (120): unindexed λ and division by possibly zero fields. | **Validated** — audit 25 §4.6 residual check. |
| 10-EQ-05 | Low | **Minor** | Eq. (80) is a formal distributional action; the coincidence-point divergence is not regulated. | **Validated** — audit 25 `16-GAP-19` component. |
| 11-EQ-01 | Low | **Minor** | Eq. (139): spatial component sign inconsistent with Eq. (140) and derivative convention. | **Validated** — audit 25 `11-EQ-01`. |
| 11-EQ-02 | Low | **Minor** | Eq. (162): peak-frequency differentiation paired with a wavelength displacement formula. | **Partially validated** — audit 25 `11-EQ-02` (formula correct; justification wrong). |
| 12-EQ-02 | Low | **Minor** | Eq. (207)–(208): lowercase normalized j^μ called physical 4-current; missing qχ/m factor. | **Validated** — audit 25 `12-EQ-02`. |
| 12-EQ-03 | Low | **Minor** | Eq. (208)–(209): decomposition omits derivatives of mixing coefficients unless spacetime constants. | **Validated** — audit 25 `12-EQ-03` (overlaps `16-GAP-13`). |
| 12-EQ-04 | Low | **Minor** | Eq. (217) correct, but prose misidentifies amplitude four-vector as grating wavevector/frequency. | **Validated** — audit 25 `12-EQ-04`. |
| 12-EQ-05 | Low | **Minor** | Eq. (223) omits factor 1/2 and phase ζ from product-to-sum identity. | **Validated** — audit 25 `12-EQ-05`. |
| 12-EQ-06 | Low | **Minor** | Eq. (200)/(202): transition-rate terminology and ρ(ω) vs ρ(E_f) conversion conflated. | **Validated** — audit 25 `12-EQ-06`. |
| 12-EQ-07 | Low | **Minor** | Claimed pole of Eq. (235) at the electron frequency does not exist. | **Validated** — audit 25 `12-EQ-07`. |
| 12-EQ-08 | Low | **Minor** | Eq. (229) cites (223) vs (222); Eq. (226) calls vacuum speed c a medium speed. | **Validated** — audit 25 `12-EQ-08`. |
| 13-FT-07 | Low | **Minor** | Figure 7 caption overstates the centre panel and hides panel differences. | **Validated** — audit 27 `13-FT-07`. |
| 13-FT-08 | Low | **Minor** | Figure 1 caption misdescribes right panel and hides low-resolution schematic. | **Validated** — audit 27 `13-FT-08`. |
| 13-FT-09 | Low | **Minor** | Figure 2 diagram conventions and caption wording; clock row drawn below axis. | **Validated** — audit 27 `13-FT-09`. |
| 13-FT-10 | Low | **Minor** | Figure 8 schematic has unlabelled elements, ambiguous crystal drawing, terminology inconsistencies. | **Validated** — audit 27 `13-FT-10`. |
| 13-FT-12 | Low | **Minor** | Table 2 source not cited, formula/uncertainty missing, style inconsistencies, no callout. | **Validated** — audit 27 `13-FT-12`. |
| 13-FT-15 | Low | **Minor** | Reference-list formatting, spacing, capitalisation, completeness. | **Validated** — audit 27 `13-FT-15`. |
| 13-FT-16 | Low | **Minor** | Typographical, spelling, and grammar defects. | **Validated** — audit 27 `13-FT-16`. |
| 13-FT-17 | Low | **Minor** | Ambiguous or unresolved cross-reference wording. | **Validated** — audit 27 `13-FT-17`. |
| 13-FT-18 | Low | **Minor** | Footnote anchor/content mismatches. | **Validated** — audit 27 `13-FT-18`. |
| 13-FT-20 | Low | **Minor** | Float/blank-page layout defects. | **Validated** — audit 27 `13-FT-20`. |
| 13-FT-21 | Low | **Minor** | Boxed-display irregularities. | **Validated** — audit 27 `13-FT-21`. |
| 14-HIS-04 | Low | **Minor** | Ehrenfest quotation is an amalgam of two different 1913 letters. | **Validated** — audit 27 `14-HIS-04`. |
| 14-HIS-05 | Low | **Minor** | Haas–Bohr history: internal “first” contradiction, “surface waves”, Zeeman nuance. | **Validated** — audit 27 `14-HIS-05`. |
| 14-HIS-06 | Low | **Minor** | §2 contrast between Poincaré/Lorentz and Minkowski/Einstein historically inaccurate. | **Validated** — audit 27 `14-HIS-06`. |
| 14-HIS-07 | Low | **Minor** | Maxwell/Kelvin/Helmholtz: causal overstatement and internal contradiction. | **Validated** — audit 27 `14-HIS-07`. |
| 14-HIS-08 | Low | **Minor** | Compton’s 1923 experiment did not use “energies exceeding all predecessors”. | **Validated** — audit 27 `14-HIS-08`. |
| 14-HIS-09 | Low | **Minor** | Pre-Compton “softening” experiments overgeneralized as lead/aluminum absorption. | **Validated** — audit 27 `14-HIS-09`. |
| 14-HIS-10 | Low | **Minor** | Schrödinger’s 1927 Compton paper overstated as “solving the puzzle” and “largely ignored”. | **Partially validated** — audit 27 `14-HIS-10` (rephrase as specialist reinterpretation; reception not documented). |
| 14-HIS-12 | Low | **Minor** | Bohmian-mechanics s-state objection misstates the theory (positions distributed as \lvertψ\rvert²). | **Validated** — audit 27 `14-HIS-12`. |
| 14-HIS-13 | Low | **Minor** | Macroscopic “soliton” examples overextended. | **Validated** — audit 27 `14-HIS-13`. |
| 14-HIS-14 | Low | **Minor** | Epilogue’s “1700s and 1800s” claim factually false. | **Validated** — audit 27 `14-HIS-14`. |
| 15-CIT2-02 | Low–Medium | **Minor** | [38] Peacock (1991) footnote misapplies the thesis (no-signalling proofs, not collapse). | **Validated** — audit 27 `15-CIT2-02` (norm Minor override). |
| 15-CIT2-03 | Low | **Minor** | [7] Bohm: year wrong (1955 vs 1951); “circular” is interpretive. | **Validated** — audit 27 `15-CIT2-03`. |
| 15-CIT2-04 | Low | **Minor** | [71] Campion data reproduce; source is an undergraduate report. | **Validated** — audit 27 `15-CIT2-04`. |
| 15-CIT2-05 | Low | **Minor** | [76] content remains inaccessible (closed access). | **Not rechecked** — audit 27 `15-CIT2-05` remains `[UNVERIFIED]` content. |
| 15-CIT2-07 | Low | **Minor** | p. 70: secondhand Schrödinger anecdotes presented as direct quotation. | **Validated** — audit 27 `15-CIT2-07`. |
| 15-CIT2-08 | Low | **Minor** | p. 9: Stern–Gerlach used anachronistically for electron spin. | **Validated** — audit 27 `15-CIT2-08`. |
| 15-CIT2-09 | Low | **Minor** | p. 13: philosophy cluster’s specific criterion not in [18, 19]. | **Validated** — audit 27 `15-CIT2-09`. |
| 15-CIT2-10 | Low | **Minor** | New missing primary sources (Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan, Bohr). | **Validated** — audit 27 `15-CIT2-10`. |
| 16-GAP-16 | Low | **Minor** | The Compton transfer function Eq. (235) has no pole at ω0. | **Duplicate** — audit 25 `GAP-16` of `12-EQ-07`. |
| 16-GAP-21 | Low | **Minor** | §6.1 “the radius proves infinite” is vacuous: a point charge’s Coulomb field also extends to infinity. | **Validated** — audit 25 `16-GAP-21`. |
| 16-GAP-22 | Low | **Minor** | “A static electric field implies a static magnetic field” is false. | **Validated** — audit 25 `16-GAP-22`. |
| 16-GAP-23 | Low | **Minor** | London derivation assumes ∇×∇θ=0 while §11.3 flux-quantum promise relies on ∮∇θ·dl=2πn. | **Validated** — audit 25 `16-GAP-23`. |
| 16-GAP-24 | Low | **Minor** | Notation/unit collisions and index slips (κ, γ, δ, f/ω, D^μ, λ_C/λ̄_C, rest-motion claim). | **Validated** — audit 25 `16-GAP-24`. |
| 17-MP-29 | Low | **Minor** | Explosion scaling and thermodynamics oversimplifications (r² law; temperature = stored energy). | **Not rechecked in W3** — overlap noted; canonical quantitative finding `18-ME-14` (Major). |
| 17-MP-30 | Low | **Minor** | EMP claims: outline right, absolutes wrong. | **Not rechecked in W3** — overlap noted; canonical `18-ME-18`. |
| 17-MP-31 | Low | **Minor** | Nuclear explosion/atomic teaching oversimplifications. | **Not rechecked in W3**. |
| 17-MP-32 | Low | **Minor** | WTC mass, 1.94 GJ height, and “granite strongest” details. | **Not rechecked in W3** — overlap noted with `18-ME-02/07`. |
| 17-MP-33 | Low | **Minor** | Battery/PETN speculation, unfulfilled PHYS402, miscellaneous. | **Not rechecked in W3**. |
| 18-ME-08 | Low | **Minor** | Photographic/optical “impossibility” claims in the 2026-09-11 WTC thread not established. | **Not rechecked in W3**. |
| 18-ME-22 | Low | **Minor** | Miscellaneous unverified identifications and heuristics. | **Not rechecked in W3**. |
| 19-MA-16 | Low | **Minor** | Bat/Ohka historical details: wrong designation, “glider” imprecision. | **Validated** — audit 29 `19-MA-16`. |
| 19-MA-17 | Low | **Minor** | Wiener/Drebbel history mostly accurate; Drebbel mechanism correction; OODA framing opinion. | **Validated** — audit 29 `19-MA-17` (Drebbel thermal expansion/mercury mechanism corrected). |
| 19-MA-21 | Low | **Minor** | “Black-hole image is a machine-learning model” and “upload the brain” inaccurate; EHT part partial duplicate of `17-MP-19`. | **Partially validated / partial duplicate** — audit 29 `19-MA-21`; EHT part canonical `17-MP-19`; connectome point remains Minor. |
| 19-MA-22 | Low | **Minor** | “AI can never work,” “AI is a meme,” and “cannot embed in reality/form networks” are predictions/opinion. | **Validated** — audit 29 `19-MA-22`. |
| 19-MA-23 | Low | **Minor** | LLM-assisted physics/model-comparison claims; LLM agreement is not validation; partial duplicate of 05 F9/06 V-08. | **Partially validated / partial duplicate** — audit 29 `19-MA-23`; Fock/model-date details new, outputs `[UNVERIFIED]`. |
| 19-MA-24 | Low | **Minor** | “Sharding” is confused with replication; repetition-code example correct. | **Validated** — audit 29 `19-MA-24`. |
| 19-MA-25 | Low | **Minor** | Data-centre capacity and “coming computer part shortage” unverified/partially supported. | **Validated/partial** — audit 29 `19-MA-25`. |
| 20-INV-07 | Low | **Minor** | Consa 2021 QED preprint used as “paper that restarted it all”. | **Validated** — audit 30 `20-INV-07`. |
| 20-INV-16 | Low | **Minor** | Promised “How I derived QM” Parts A–G thread not present in captured mirror. | **Validated** — audit 30 `20-INV-16` (absence in mirror; X status `[UNVERIFIED]`). |
| 20-INV-17 | Low | **Minor** | Adjacent 21 Feb 2026 three-body/orbit thread contains technical errors/speculation. | **Validated** — audit 30 `20-INV-17`. |
| 20-INV-18 | Low | **Minor** | Adjacent 18 Dec 2025 geomagnetic-reversal claim unsupported. | **Validated** — audit 30 `20-INV-18`. |
| 21-SYM-08 | Low | **Minor** | Eq. (102) middle expression duplicates F^μν where F^νμ is required. | **Validated** — audit 25 `21-SYM-08` (corrects audit 10 row 102 “Correct”). |
| 21-SYM-17 | Low | **Minor** | Eq. (136) uses total E instead of E0 in the O(v²) term. | **Validated** — audit 25 `21-SYM-17`. |
| 23-EX-06 | Low–Medium | **Minor** | Sahara/crust/gravity geophysics thread speculative; arithmetic ratio correct. | **Validated** — audit 29 `23-EX-06` (downgraded Low–Medium→Minor). |
| 23-EX-07 | Low | **Minor** | Minor/unverified AI and neuroscience side claims (Orch-OR glia corrected). | **Partially validated** — audit 29 `23-EX-07` (glia claim wrong; WDDM plausible; rest opinion/unverified). |
| 24-PROV-06 | Medium | **Minor** | Single-name pseudonymous creator with no affiliation/ORCID/email. | **Validated** — audit 30 `24-PROV-06`; explicit norm Minor; not misconduct/not a technical defect. |
| 24-PROV-08 | Medium | **Minor** | No post-publication versioning, errata, or author correction. | **Validated** — audit 30 `24-PROV-08`; explicit norm Minor; overlaps `PROV-01`/`PROV-11`. |
| 24-PROV-09 | Low–Medium | **Minor** | Metadata hygiene and encoding defects (Substack/Conference field, Unicode double-escape, type mismatch, affiliation). | **Validated** — audit 30 `24-PROV-09`; explicit norm Minor. |
| 24-PROV-10 | Low–Medium | **Minor** | PDF is not self-identifying and lacks document-level archival metadata. | **Validated** — audit 30 `24-PROV-10`; explicit norm Minor. |
| 24-PROV-12 | Low | **Minor** | Public copy accounting is incomplete (forum 403; Wayback). | **Validated** — audit 30 `24-PROV-12` as audit limitation, not artifact finding; norm Minor/informational. |

---

## 5. Part C — New Wave-3 findings (26 rows)

All are **New/W3-derived**. Counts: 0 Critical, 1 Major, 10 Medium, 15 Minor.

| ID | Norm. severity | Short finding | Location | Confidence | Validation status |
|---|---|---|---|---|---|
| W3-MATH-01 | **Minor** | Index-height inconsistency in Eqs. (112)–(113): `j_N^μ` and `A^μ` carry upper μ while derivative is printed lower `∂_μ`; Eqs. (47)/(111) use `∂^μ`. Sign finding unaffected; replace `∂_μ` with `∂^μ`. | p. 50, Eqs. (112)–(113) | High | New/W3-derived |
| W3-MATH-02 | **Minor** | Missing free index on `A` in Eqs. (210)/(214): scalar left vs vector component right; defining prose also scalar. No numerical/sign error if read as `A^μ`. | p. 81, Eqs. (210), (214), prose | High | New/W3-derived |
| W3-MATH-03 | **Minor** | 1D-to-3D promotion already at Eq. (62): §9.2 derives a 1D flexural Fourier equation then replaces `k²→−∇²` without stating the 3D generalization (same gap as `01-F-15`/A-16, but earlier). | pp. 34–35, Eqs. (56)–(62) | High | New/W3-derived |
| W3-MATH-04 | **Minor** | Eq. (255) numerical truncation: exact evaluation is 98.7564586% → **98.76%** at two decimals; printed 98.75% is a truncation. No effect on rejection of toy ring or α root. | p. 97, Eq. (255) | High | New/W3-derived |
| W3-FND-01 | **Medium** | Higgs/electroweak sector and electron-mass mechanism omitted: Eq. (88) inserts `m` by hand; no Higgs/Yukawa/Anderson–Higgs potential; “no new physics”/“sole ontology of particles” overreach (p. 93 disclaimer partially mitigates). | §6.2 p. 21; §10.2 p. 42 Eq. (88); §11.2.2 pp. 64–66; App. C p. 93; abstract p. 1 | High on omission; Medium on severity | New/W3-derived |
| W3-FND-02 | **Medium** | Gravity, equivalence principle, and gravitational stress-energy of the nonlocal sector omitted: no gravitational coupling/total `T^{μν}`; §4 requires gravity while §5 excludes it; App. C requires explaining charge and gravitation. | §4 p. 15; §5 p. 15; App. C p. 93; §10.2 p. 40 Eq. (80); §12 p. 89 | High on omission; Medium on severity (Major if abstract read literally) | New/W3-derived |
| W3-FND-03 | **Medium** | No classical/quantum regime distinction or correspondence limit; `χ=ℏ` fixed with no dimensionless parameter/`ℏ→0` limit; no classical limit/eikonal/decoherence discussion; ontic→epistemic tension noted p. 31. | p. 4; p. 25; p. 87; pp. 89–90; full text | High on absence; Medium on interpretation | New/W3-derived |
| W3-FND-04 | **Medium** | Electron-only construction does not address observed particle spectrum (muon/tau, neutrinos, quarks, gauge bosons, generations); abstract “sole ontology of particles”; §7 one species; App. C says cannot classify masses/decays/symmetries. | Abstract p. 1; §4 p. 15; §7 p. 25; §12 p. 89; App. C pp. 93, 98 | High on scope; Medium on severity | New/W3-derived |
| W3-FND-05 | **Major** | Linearity/superposition assumed, not derived, and conflicts with the paper’s own nonlinear dynamics and p. 57 “bilinear property fails”: “superpositions of solutions … follow” vs nonlocal infinite search, bilinearity insufficient, multi-soliton interaction admitted. | §8.3 p. 31; §10.2 p. 39; §10.3.2 p. 43; §10.6 p. 57; §11.7.8 p. 86; §12 p. 89 | High on textual contradiction; Medium-High on interpretation | New/W3-derived; Wave 4 audit 32: residual synthesis of `B-15`/`A-39`/`E-01`, not an independent Major |
| W3-EC-01 | **Minor** | Superconductivity history lacks primary citations: London & London 1935, BCS 1957, Onnes 1911 absent; “London equations cannot be formally derived” supported only by a Wikipedia oldid; historical outline broadly accurate. | §11.2.2 pp. 62–64; fn 45–46; refs [1]–[82] | Medium | New/W3-derived |
| W3-EC-02 | **Minor** | Table 1 incident-energy calibration not disclosed: nominal 0.662 MeV (`160.07` EHz) differs from cited Campion fitted `658.67±6.23` keV (~159.46 EHz); no incident-energy uncertainty; 0.4% within Campion uncertainty. | Table 1 p. 85; §11.7.7; [71] | Medium-High | New/W3-derived |
| W3-EC-03 | **Minor** | Internal “two experiments” vs “three experiments” inconsistency in §11.7.7: three table rows but only two source documents ([71] twice, [72] textbook); subsumed by `03-F-04`. | pp. 84–85; Table 1 | High | New/W3-derived |
| W3-MIR-01 | **Medium** | Repeated “incontrovertible”/“confirms” nuclear-use claims for Baghdad airport and Engels airbase unsupported: no seismic, radionuclide, crater, radiation, or official evidence in feed; public Baghdad allegation traces to a single 2007 ex-commander; WIRED found no kiloton-scale footprint; Engels claim lacks independent evidence. | Mirror rkeys `3ll3ejyvuds2a`, `3mgg37cl3zc2x`, `3mh7lfmin7327`, `3mgvzhj6vns25` | High that feed lacks evidence; Medium on event-level alternative | New/W3-derived |
| W3-MIR-02 | **Medium** | “Proven beyond any reasonable doubt (down to radioactive soil samples)” Syria nuclear-strike claim lacks any cited primary data; no soil-sample lab/date/location/source; mixes claimed past event with predicted future strike. | Mirror rkey `3mxzk453fpi2h` (2026-10-16) | High that feed lacks evidence; Low/`[UNVERIFIED]` on event | New/W3-derived |
| W3-MIR-03 | **Minor** | MOAB/Azovstal comparison overstates 3 t FAB-3000 (~1.4 t fill) vs MOAB ~8.5 t H6 (~11 t TNT, ~8×); Azovstal was extensively damaged; “not even scratched” overstatement. | Mirror rkey `3mxzk3eg5ty2h` (2026-10-16) | High for yield; Medium for damage | New/W3-derived |
| W3-AI-01 | **Medium** | DNA “coding” thread: ribosome “transcribes” RNA into protein (should translate); triplet-of-triplets context model claimed as Hamming/“security code”; non-coding/junk-DNA and neuronal DNA-storage overclaims; some underlying biology real (Chevance & Hughes 2017; ENCODE activity vs ~8–10% constraint). | Mirror 2024-09-07 reposts of 2022-09-26 X thread; rkeys `3l3l7ll7eaa23`, `3l3l7mhgshj2n`, `3l3l7lzkndf2s`, `3l3l7m63glu2o`, `3l3l7m7y5aw2f`, `3l3l7mjy5vq23`; `cirnosad-dna.pdf` | High on ribosome/ENCODE; Medium on codon/Hamming/DNA-memory | New/W3-derived |
| W3-AI-02 | **Minor** | AI101 computer-vision example calls image moments “momentum”; says linear regression captures the “entire field”; train/validation split omits test set; “machine vision purely deterministic” overstatement. | rkeys `3n4jns5ez4w23`, `3n4jqtcaafe2d`, `3n4jqtcuji72d`, `3n4jns52v4h2u` (2026-12-13) | High on moments; Medium on evaluation | New/W3-derived |
| W3-AI-03 | **Minor** | Data-centre technical description claims equipment/refrigerants “HIGHLY flammable,” lithium-ion “extremely flammable,” diesel “particularly flammable”: standard refrigerants largely A1 or A2L mildly flammable; Li thermal-runaway risk real but imprecise; diesel combustible; operational targeting excluded. | rkeys `3mh5lrvgozy2z`, `3mh5lrvgn3i2z`, `3mh5lrvgl4x2z` (2026-03-16) | Medium-High on refrigerant/diesel/lithium; High on operational scope | New/W3-derived |
| W3-AI-04 | **Medium** | Radar/THAAD claims: clock precision and “twice the power” do not yield 2,000–3,000 km range (`R_max∝P^{1/4}`; doubling power → 1.19× range); “THAAD made from GaN / only 13” conflates 13th AN/TPY-2 GaN radar delivery with interceptor batteries/material; public AN/TPY-2 ranges ~870–3,000 km depending target/mode. | rkeys `3mgd764xxtf2z`, `3mgd76mccb52z`; `an-tpy2-radar-location-index.pdf`; `who-is-really-running-out-of-stuff-in-this-war.pdf` | High on radar equation/counts; Medium on ranges | New/W3-derived |
| W3-AI-05 | **Minor** | Perceptron architecture mapped wrongly: association units assigned “error measurement AND classification”; learning location imprecise. Rosenblatt Mark I: S units → fixed random plugboard → A units (feature combination) → R units with adjustable weights; learning adjusts A→R weights by error-correction; inference feed-forward. | rkeys `3n4jfwb3ooc2m`, `3n4jfwbanq22j`, `3n4jfwbfgpr2d`, `3n4jfwbkizx2t` (2026-12-13) | High | New/W3-derived |
| W3-PROV-01 | **Medium** | Claim-register date column/key timeline remain mirror-based and misstate original chronology: 21/22 C rows use mirror `createdAt`; C-17–C-19 are 28 Nov 2025 (predate paper deposit); C-13–C-16 11 Jan 2026; C-02–C-05 17 Dec; C-06 19 Dec; C-08 18 Dec; C-09/C-10/C-22 19 Dec; C-11 18 Dec; C-20 3 Dec/15 Dec; C-12 X 31 Dec 15:58Z. | `sources/cirnosad-claims.md`; audit 24 §7; mirror JSONL footers | High | New/W3-derived |
| W3-PROV-02 | **Minor** | Claims-register source/provenance row errors and one inference stated as fact: C-13 quote in `3mcgrtjyssg25` not thread root `3mcgrt7rl4l25`; C-16 missing `3mcgrtjyxot25`; C-02 “Root X version edited to UPDATE” (no edit history exposed); C-21 “solved numerically in 1970” vs ref [82] 1971. | `sources/cirnosad-claims.md`; audit 20 T-23/T-36/T-40 | High on rkeys; Medium on edit history | New/W3-derived |
| W3-PROV-03 | **Minor** | Mirror inventory counts/marker classification off: 361 footer rows, 368 footer lines; 199 rows/203 footer-date mismatches (not 198/202); 58 empty + 9 short bracketed labels (not 40 marker-only; 31 substantive bracket-wrapped prose); 19 Dec thread 15 text-empty image posts/17 with images (not 16 image-only). | audit 20 §1.1–1.2; full 4,199-row parse | High | New/W3-derived |
| W3-PROV-04 | **Minor** | Several X captures relied on by audit 24 are not archived in `sources/`: quotes/metrics for `2001231538495861127`, `2006394514479730765`, `2136129019859153292` cited but absent; live re-fetch matched quotes; metrics drifted (announcement 341,221→341,354 views; promo 136→137 likes, 9,712→9,846 views). | audit 24; `sources/` archive | High | New/W3-derived |
| W3-PROV-05 | **Minor** | “Full public author feed captured” overstates 4,199-row JSONL: 4,181 mirror rows + 18 context; ~1.3% of X profile 328,260 counter; mirror self-describes as selective; API labels bot; do not treat absence from mirror as absence from X. | audit 20; README/mirror caveat; `sources/cirnosad-bsky-posts.jsonl` | High | New/W3-derived |
| W3-PROV-06 | **Medium** | Claims-register statuses for fine-structure arithmetic remain stale (“check needed”/“8 from ring geometry”) despite refuting checks in audit 05 and recheck: C-02 root +1.549% vs α; C-03 range −1.048%/+11.480% vs −3%/+7%; C-09 0.03% = `8/e^7` −0.03148% validated. **Wave 4 correction (audit 35/37):** the log's “8” in `ln(8/(κα))` is the Kelvin/Neumann thin-ring constant and “8 from ring geometry” is supported; the prefactor `8π` is `2πγ²` at fitted γ=2 (p. 97 rejects γ=2); `2πγ² ≠ 8`. | `sources/cirnosad-claims.md` C-02/C-03/C-09/C-21/C-22 | High | New/W3-derived |

---

## 6. Part D — Duplicates, false positives, and withdrawn items

### D.1 Withdrawn / false-positive / non-finding items (excluded from severity counts)

| ID / item | Status | Disposition / canonical note | Source |
|---|---|---|---|
| `15-CIT2-01` | **Withdrawn** | Consa gyromagnetic-ratio formula on p. 15: rendered page prints `2√(1+α/π)`; earlier “formula error” was a `pdftotext` extraction artifact. **Do not resurrect; not counted.** | audit 27 §5; audit 15 |
| `21-SYM-12` (Eq. 166 part) | **False positive as Eq. (166) defect** | Eq. (166) is standard spectral energy density `u_ν`; “peak spectral radiance” is p. 58 prose; Figure 3 vertical scale is a real figure finding (`13-FT-03`), outside the equation tally. Only Minor prose terminology remains. | audit 25 §4.5, §6.8 |
| `F-06` / master `B-05` (`g=1` subclaim) | **Partial false positive (subclaim)** | Paper explicitly qualifies “assuming identical charge and mass distributions, the gyromagnetic ratio equals 1”; audit’s unqualified `g=1` criticism is partly FP. `F-06`/B-05 remains **Major partial** on rigid-body, radius, SU(2), and Poincaré-stress points. | audit 26 §8.1 |
| `15-CIT2-11` | Carried item (Low→Minor) | Malformed citation `[28, α29]` on p. 15; carried for completeness, not a new defect. | audit 27 §5 |
| `11-EQ-03` | Unassigned/absent | Numbering jumps from EQ-02 to EQ-04; not a finding; not counted. | FULL register notes |
| `22-RC-01`–`RC-15` | Audit-QA only | Corrections to audit reports themselves (counts, wording, scope), **not** artifact findings; not counted as findings. | audit 22; FULL register Part 3.2 |
| `SYM-13` (Figure 6) | Excluded from audit-25 math tally | Figure-only; handled under `13-FT-06`/`03-F-08`. | audit 25 §1/§4.5 |
| `23-EX-01` vs first-wave Appendix A | Related, not duplicate | Paper Appendix A uses Lamb & Scully; 30 Nov 2025 X thread adds Millikan, SO(3), and stronger “QM = classical mechanics” claim; distinct though overlapping. | audit 29 §6.1 |

### D.2 Duplicate / reconciliation map (canonical parent where known)

| Source IDs / cluster | Canonical parent / merge note | Source |
|---|---|---|
| `D-02` ↔ `20-INV-02` | **Wave 4 newly flagged full duplicate** (both Major); content validated; count once. | audit 32 §5.1; audit 37 §0 |
| `A-29` ↔ `13-FT-03` (and `13-FT-06`, `A-35`) | **Wave 4 bundle duplicate**: A-29's only Major component is Fig. 3 (`13-FT-03`); not an independent Major. | audit 32 §5.2 |
| `A-33` ↔ `B-14` ↔ `D-06` (and `E-06`) | Wave 4 confirmed cluster: same ω0-independence/selected-rows issue across table, paper, public claim; `E-06` duplicate of `B-14`. | audit 32 §5.2 |
| `B-17` ↔ `A-38` ↔ `D-01` | Same Appendix C ring model: `D-01` Critical public headline, `B-17` Major paper model, `A-38` Medium fit. | audit 32 §5.2 |
| `D-05` ↔ `A-04` | Public “zero new physics” vs paper “no postulates” — keep `A-04` Critical canonical; public overlay only. | audit 32 §5.2 |
| `D-03` ↔ `20-INV-14` | Same aether-mesh/Dirac public claim; `D-03` broad cluster, `20-INV-14` mirror post. | audit 32 §5.2 |
| `E-04` ↔ `B-07` | QFT/renormalization misrepresentation; cross-link, do not double count. | audit 32 §5.2 |
| `16-GAP-06` ↔ `A-01`/`B-03` | Shared “no explicit nonlocal action/dynamics” premise; distinct aspects. | audit 32 §5.2 |
| `W3-FND-05` ↔ `B-15`/`A-39`/`E-01` | Residual synthesis, not an independent Major; keep as residual caveat. | audit 32 §5.2 |
| `18-ME-10` ↔ `17-MP-02` | “Only P-700” cluster; audit 31 recommends Critical promotion, audit 32 retains Major; conflict recorded, count once. | audit 31 §5.2; audit 32 §1 |
| `17-MP-10` ↔ `W4-MIR-04` (and `17-P-33`) | Smartphone audio 50 dB/220 m claim uncalibrated; `17-MP-10` Partially validated. | audit 34 §3 |
| `W4-PUB-03` ↔ `D-01` / `05 F1` | “Two parameters”/factor-4 γ=2 fit strengthens existing Critical `D-01`; not a separate artifact defect. | audit 37 §6 |
| `W4-PUB-08/09/10/12/14` | Duplicates/cross-refs: `D-04`/`05-F9`, `20-INV-13`, `20-INV-12`, `20-INV-05`, `05-F3`/`19-MA-23`. | audit 37 §6 |
| `03 F-13` = `04 F-01` = `04 L-25` = `C-01` | **C-01** (Pippard/London); Critical. | audit 27 §2 |
| `04 F-02` = `04 L-29` = `C-02` | **C-02** (Soffer–Weinstein) | audit 27 §2 |
| `04 F-03` = `04 L-23` = `C-04` | **C-04** (Planck 1901) | audit 27 §2 |
| `04 F-04` = `04 L-37` (part of `C-03`) | **C-03** (Khrennikov/SEP) | audit 27 §2 |
| `04 F-05` = `04 L-11` | **C-03** part (SEP entry) | audit 27 §2 |
| `04 F-06` = `04 L-14` = `C-05` | **C-05** (Huntemann factor) | audit 27 §2 |
| `04 F-09` = `04 L-20` | **C-06** (Schwinger) | audit 27 §2 |
| `04 L-32` = `15-CIT2-04` | **15-CIT2-04** (Campion data) | audit 27 §2 |
| `04 L-41` = `15-CIT2-02` | **15-CIT2-02** (Peacock scope) | audit 27 §2 |
| `04 L-40` = `15-CIT2-03` | **15-CIT2-03** (Bohm year) | audit 27 §2 |
| `04 L-36` = `15-CIT2-05` | **15-CIT2-05** (Marshall–Santos closed) | audit 27 §2 |
| `14-HIS-03` = `15-CIT2-06` | **14-HIS-03** / `15-CIT2-06` (Feynman/Dirac epigraph) | audit 27 §2/§4 |
| `08 A-12` = `F-01` / `B-01` | **B-01/F-01** (Critical process-of-elimination); A-12 should not be Medium. | audit 26 §8.10 |
| `08 A-10` = `F-15` / `B-14` | **B-14/F-15** (Compton/Table 1) | audit 26 §9.2 |
| `08 A-14` = `F-19` / `B-17` | **B-17/F-19** (ring model) | audit 26 §9.2 |
| `16 GAP-04` = `F-02` / `B-02` | **B-02/F-02** (Critical); GAP-04 is duplicate with own Major. | audit 26 §5 |
| `07 L-07` = `F-04` / `B-03` | **B-03/F-04** (Critical Bell) | audit 26 §3 |
| `07 L-08` = `F-18` / `B-16` | **B-16/F-18** (Appendix A) | audit 26 §3 |
| `07 L-09` = `F-19` / `B-17` + `D-01` | **B-17** (paper) / **D-01** (Critical public) | audit 26 §3/§8.8 |
| `07 L-11` = `F-15` / `A-10` | **B-14/F-15** | audit 26 §3 |
| `07 L-12` = `F-16` / `A-02` | **A-02** (Critical) / F-16 (Major) | audit 26 §3 |
| `07 L-13` = `F-12` | **B-11/F-12** | audit 26 §3 |
| `07 L-14` = `F-11` | **B-10/F-11** | audit 26 §3 |
| `07 L-16` = `F-13` | **B-12/F-13** | audit 26 §3 |
| `19-MA-06` = `17-MP-24` | **17-MP-24** (exact duplicate; Medium); MA-06 High→Medium. | audit 29 §6.1 |
| `19-MA-21` (EHT part) = `17-MP-19` | Partial duplicate; canonical EHT finding **17-MP-19** (Minor); connectome point remains Minor. | audit 29 §6.1 |
| `19-MA-23` (LLM-agreement part) = `05-F9` / `06-V-08` | Partial duplicate; canonical **D-04** / 05 F9/06 V-08; Fock/date details new Minor. | audit 29 §6.1 |
| `24-PROV-11` = `20-INV-02` / `05-F8` | **20-INV-02** (Major public contradiction); PROV-11 Medium duplicate framing. | audit 30 §2 |
| `17-MP-18` ↔ `20-INV-03` | Same E=mc² thread; merge to **20-INV-03** (Medium partial). | audit 28 §3 |
| `17-MP-20` ↔ `20-INV-05` | Same 7 Dec thread; merge to **20-INV-05** (Major partial). | audit 28 §3 |
| `17-MP-24` ↔ `19-MA-06` | **17-MP-24** canonical. | audit 28/29 |
| Audit 25 A²-sign cluster: `02-F-02`, `11-EQ-05`, `21-SYM-03` (Maxwell part) | One **Major** (`02-F-02`); Eq. (169) inherits; spatial (179)/(191) correct. | audit 25 §3.2 |
| Eq. (147) chain: `02-F-03`, `11-EQ-04`, `21-SYM-01`, rows 147/148/150–156/159/195–197 | One **Major** (`02-F-03`); inherited rows duplicates. | audit 25 §3.2 |
| Noether/compatibility: `02-F-07`, `10-EQ-04`, `21-SYM-03` (Noether part), row 115 | One **Medium** (`02-F-07`); `10-EQ-04` normalized Medium duplicate. | audit 25 §3.2 |
| Eq. (234): `03-F-02`, audit 12 row 234, `21-SYM-02` | One **Major** (`A-31`); Eq. (238) confirms. | audit 25 §3.2 |
| Eq. (198): `03-F-08`, `11-EQ-06`, `21-SYM-11`, `16-GAP-17` | One **Medium** (`A-35`/`16-GAP-17`); R∞ vs R_H + two-unknown circularity. | audit 25 §3.2 |
| Eq. (213): `12-EQ-01`, `16-GAP-14`, `21-SYM-15` (part) | One **Medium** (`12-EQ-01`); 16-GAP-14 duplicate. | audit 25 §3.2 |
| Eq. (223): `12-EQ-05`, `21-SYM-15` (part) | One **Minor** (`12-EQ-05`). | audit 25 §3.2 |
| Eq. (235): `12-EQ-07`, `16-GAP-16` | One **Minor** (`12-EQ-07`); 16-GAP-16 duplicate. | audit 25 §3.2 |
| Eq. (139): `11-EQ-01`, `21-SYM-18` | One **Minor** (`11-EQ-01`). | audit 25 §3.2 |
| Eq. (185): `11-EQ-08`, `21-SYM-16` | One **Minor** (`11-EQ-08`). | audit 25 §3.2 |
| Eq. (57): `09-EQ-04`, `21-SYM-07` | One **Minor** (`09-EQ-04`). | audit 25 §3.2 |
| Eq. (9)/(247): `09`, `12`, `21-SYM-04` | One **Minor**; SYM-04 High→Minor. | audit 25 §3.2 |
| Eq. (102): audit 10 row 102, `21-SYM-08` | One **Minor** (`21-SYM-08`); corrects audit 10 “Correct”. | audit 25 §3.2 |
| Eq. (100): `02-F-12`, audit 10 row 100, `21-SYM-09` | One **Medium** normalization component, secondary to Major sign error. | audit 25 §3.2 |
| Eqs. (207)–(208): `12-EQ-02`, `16-GAP-13` (part) | One **Minor** (`12-EQ-02`). | audit 25 §3.2 |
| Eqs. (208)–(209): `12-EQ-03`, `16-GAP-13` | One **Minor** (algebra) / **Medium** (normalization-mixing claim). | audit 25 §3.2 |
| Eq. (188): `11-EQ-07`, `03-F-06`, `21-SYM-10` | One **Minor/Medium**; charge-vs-number density Medium. | audit 25 §3.2 |
| Eq. (23): `01-F-06`, `21-SYM-05`, Crosswalk row 23 | One **Medium** after correction (was High); local/aggregate conflation. | audit 25 §3.2 |
| Eq. (173): A-30; audit 11 row 173/crosswalk status | One **Major**; prior “OK/Correct” corrected; 174–175 conditional, 189 inherits. | audit 25 §6.1 |
| `21-SYM-05` / Eq. (23) | Duplicate `01-F-06`/A-08; High/Medium→Medium. | audit 25 §4.5 |

### D.3 17-MP / 18-ME / 20-INV overlap clusters (audit 28 §3)

| Theme | Audit 17 IDs | Audit 18/20 IDs | Canonical / merge note |
|---|---|---|---|
| WTC premise/dust/pulverization | `17-MP-04`, `17-MP-32` | `18-ME-01`, `02`, `03`, `04`, `05`, `07` | `18-ME-01` premise; `18-ME-03` 150 kT arithmetic; `18-ME-02` 24-floor/energy; `18-ME-04` mechanism; `MP-04`/`ME-03` and `MP-32`/`ME-02`/`ME-07` overlap. |
| Pentagon energy/hardness/no-plane | `17-MP-01` | `18-ME-09`, `12` | `17-MP-01` Flight 77 KE; `18-ME-09` ASCE geometry; `18-ME-12` aerodynamics/wreckage. |
| Mach 1 cap / “only P-700” | `17-MP-02` | `18-ME-10` | `17-MP-02` short finding; `18-ME-10` extended table; merge. |
| P-700 payload/launch/speed | `17-MP-03` | `18-ME-11` | `17-MP-03` payload/launch; `18-ME-11` speed/no-sonic-boom; merge; `17-MP-03` title overbroad on wet launch. |
| Fordow/MOP/B61-13/MOAB | `17-MP-06`, `07`, `09` | `18-ME-15` | `18-ME-15` consolidates factual cluster; `17-MP-06/07` detailed write-ups. |
| Nuclear-sound thread | `17-MP-10` | `18-ME-16` | `17-MP-10` core; `18-ME-16` wave-speed/absorption math; merge. |
| Fission partition / PHYS003–004 | `17-MP-05`, `11`, `12` | `18-ME-17` | `18-ME-17` broader; `17-MP-05` specific ENDF partition; no double count. |
| Pure fusion / MRR | `17-MP-13` | `18-ME-20` | Merge. |
| Toropets / Al Dhafra yields | `17-MP-14`, `15` | `18-ME-21` | Merge; `17-MP-15` March 2026 Iran/455 kg case. |
| Blast scaling | `17-MP-29` | `18-ME-14` | `18-ME-14` canonical quantitative finding. |
| EMP mechanism/containment | `17-MP-30` | `18-ME-18` | `18-ME-18` canonical geometry/mechanism finding. |
| SADM/dam | `17-MP-09` | `18-ME-19` | `18-ME-19` canonical SADM/dam finding. |
| WTC mass/floor height | `17-MP-32` | `18-ME-02`, `07` | Merge into `18-ME-02`/`ME-07`. |
| E=mc² priority | `17-MP-18` | `20-INV-03` | Same thread; merge. |
| Proton radius/sonoluminescence/JWST | `17-MP-20` | `20-INV-05` | Same 7 Dec thread; merge. |
| Geomagnetic/planetary | `17-MP-08`, `21`, `22` | `20-INV-18` | Related but distinct (field decline vs reversal vs Mars xenon); no exact duplicate. |
| Fine-structure chronology | — | `20-INV-02` (extends 05 F8) | No MP/ME duplicate. |
| 19 Dec AI screenshots | — | `20-INV-06` (extends 05 F9) | No MP/ME duplicate. |

**Audit 28 dedupe conclusion:** no High/Critical finding is a pure duplicate; all overlaps are supersets or complementary parts of the same thread; `17-MP-03` is the only title overbroad relative to its own body; no prior finding withdrawn.

---

## 7. Part E — Summary counts (programmatically counted from the tables)

### E.1 Normalized severity counts by dataset

| Dataset | **Critical** | **Major** | **Medium** | **Minor** | **Total rows** |
|---|---:|---:|---:|---:|---:|
| Canonical first-wave (Part A; 90 rows) | 12 | 42 | 27 | 9 | **90** |
| Second-wave new (Part B; 207 rows) | 4 | 34 | 90 | 79 | **207** |
| W3 new (Part C; 26 rows) | 0 | 1 | 10 | 15 | **26** |
| Wave-4 new (Part G; 24 rows) | 0 | 1 | 7 | 16 | **24** |
| Wave-5 new (Part I; 3 rows) | 0 | 0 | 1 | 2 | **3** |
| Wave-6 new (Part K; 4 rows) | 0 | 0 | 3 | 1 | **4** |
| Wave-7 new (Part M; 1 row) | 0 | 0 | 0 | 1 | **1** |
| **Total active rows** | **16** | **78** | **138** | **123** | **355** |

### E.2 Raw source labels (for traceability)

| Dataset | Raw source labels |
|---|---|
| Canonical first-wave (90) | Critical 12; High 43; Medium 21; Low 10; Medium–High 3 (`C-04`, `C-05`, `D-07`); Medium/Low 1 (`B-20`) |
| Second-wave new (207) | Critical 4; High 43; Medium 81; Low 74; Low–Medium 5 (`15-CIT2-02`, `16-GAP-15`, `23-EX-06`, `24-PROV-09`, `24-PROV-10`) |
| W3 new (26) | Report-normalized: 0 Critical, 1 Major (`W3-FND-05`), 10 Medium, 15 Minor |

- **Wave-4 override applied:** `D-07` Medium–High→**Medium** (audit 32; posture/credibility, not load-bearing); first-wave counts adjusted 43→42 Major, 26→27 Medium. Wave-4 new rows carry report-normalized severity (0 Critical, 1 Major, 7 Medium, 16 Minor).

**Explicit overrides applied to raw labels (in addition to High→Major, Medium→Medium, Low→Minor, Low–Medium→Medium):**
- First-wave: `A-08` High→Medium; `A-29` Low→Major (split; Fig. 3 component); `A-38` Low→Medium; `B-19` High→Medium; `B-20` Medium/Low→Minor; `C-04` Medium–High→Medium; `C-05` Medium–High→Major; `D-07` Medium–High→Major in W3, **Wave-4 re-normalized Medium**; `D-08` High→Medium (duplicate/`24-PROV-03`).
- Second-wave: `16-GAP-05` High→Medium; `16-GAP-07` High→Medium; `19-MA-03` High→Medium; `19-MA-06` High→Medium; `20-INV-01` High→Medium; `24-PROV-01`–`04` High→Medium; `10-EQ-04` Low→Medium (Noether/compatibility cluster); `24-PROV-06`, `24-PROV-08` Medium→Minor; `24-PROV-09`, `24-PROV-10` Low–Medium→Minor; `15-CIT2-02`, `23-EX-06` Low–Medium→Minor; `17-MP-06` split (counted Major; depth Major, penetration Medium); `21-SYM-04` High→Minor (Part 3 row; not in 207); `21-SYM-05` High/Medium→Medium (Part 3; duplicate/`01-F-06`); `21-SYM-12` false positive as Eq. (166) defect (Part 3; excluded); `21-SYM-21` Medium (Part 3).
- W3 new: report-normalized as above (26 rows; all New/W3-derived).

### E.3 Validation status counts

| Dataset | **Validated** | **Partially validated** | **Duplicate** | **Not rechecked in W3** | **False positive / withdrawn** | **New/W3-derived** | **New/W4-derived** | **New/W5-derived** | **New/W6-derived** | **New/W7-derived** | **Total** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Canonical first-wave (90) | 72 | 8 | 4 | 6 | 0 | — | — | — | — | — | **90** |
| Second-wave new (207) | 155 | 18 | 6 | 28 | 0 | — | — | — | — | — | **207** |
| W3 new (26) | — | — | — | — | — | 26 | — | — | — | — | **26** |
| Wave-4 new (24) | — | — | — | — | — | — | 24 | — | — | — | **24** |
| Wave-5 new (3) | — | — | — | — | — | — | — | 3 | — | — | **3** |
| Wave-6 new (4) | — | — | — | — | — | — | — | — | 4 | — | **4** |
| Wave-7 new (1) | — | — | — | — | — | — | — | — | — | 1 | **1** |
| **Total** | **227** | **26** | **10** | **34** | **0** | **26** | **24** | **3** | **4** | **1** | **355** |

- First-wave status lists (post-Wave 4): **Partially validated** = `A-08`, `A-18`, `A-29`, `A-35`, `B-05`, `B-17`, `C-06`, `C-08`; **Duplicate** = `D-02`, `E-05`, `E-06`, `E-07`; **Not rechecked in W3** = `A-10`, `A-13`, `A-15`, `A-17`, `D-09`, `D-10`. `D-07` moved to **Validated** (Wave 4 audit 32; severity Medium).
- Second-wave status lists (post-Wave 4): **Partially validated** = `11-EQ-02`, `14-HIS-10`, `16-GAP-13`, `17-MP-03`, `17-MP-10`, `17-MP-18`, `17-MP-20`, `19-MA-03`, `19-MA-12`, `19-MA-21`, `19-MA-23`, `20-INV-01`, `20-INV-03`, `20-INV-04`, `20-INV-05`, `23-EX-03`, `23-EX-07`, `24-PROV-04`; **Duplicate** = `10-EQ-04`, `16-GAP-04`, `16-GAP-14`, `16-GAP-16`, `19-MA-06`, `24-PROV-11`; **Not rechecked in W3** = `15-CIT2-05` (content unverified), `17-MP-11`, `17-MP-12`, `17-MP-13`, `17-MP-14`, `17-MP-15`, `17-MP-16`, `17-MP-17`, `17-MP-21`, `17-MP-22`, `17-MP-23`, `17-MP-25`, `17-MP-26`, `17-MP-27`, `17-MP-28`, `17-MP-29`, `17-MP-30`, `17-MP-31`, `17-MP-32`, `17-MP-33`, `18-ME-05`, `18-ME-06`, `18-ME-07`, `18-ME-08`, `18-ME-17`, `18-ME-20`, `18-ME-21`, `18-ME-22`.
- Note: `15-CIT2-06` is counted Validated in the status column because audit 27 validates it and `14-HIS-03` independently; it is an exact duplicate of `14-HIS-03` in substance (see D.2).
- Note: `17-MP-01`–`08` and `18-ME-01`–`16` are revalidated in audit 28 only for Critical/High rows; Medium/Low rows not in that table are marked Not rechecked even where they belong to an overlap cluster. `20-INV-01`–`18` are quote/status-checked in audit 30; rows recategorized Partial/Major are as listed above.

**Deduplicated / overlap caveat.** The counts above are **raw row counts**, not unique independent defects. Known exact/merged duplicate rows include first-wave `D-02`, `E-05`, `E-06`, `E-07` (marked Duplicate), second-wave `10-EQ-04`, `16-GAP-04`, `16-GAP-14`, `16-GAP-16`, `19-MA-06`, `24-PROV-11` (marked Duplicate), `15-CIT2-06` (validated duplicate of `14-HIS-03`), and thread merges `17-MP-18`→`20-INV-03`, `17-MP-20`→`20-INV-05`; the MP/ME clusters in Part D.3 are supersets/complementary parts of the same threads (audit 28: no High/Critical pure duplicate). Wave 4 adds `D-02` = `20-INV-02`, `A-29` bundle = `13-FT-03`, the `A-33`/`B-14`/`D-06` cluster, and `W3-FND-05` as a residual synthesis. Removing all full duplicates and choosing one canonical ID per cluster would lower the total well below 347; the severity totals should therefore be read as normalized **row** counts, not a claim of 347 independent issues. The 16 Critical rows correspond to 13 minimal / 11 broad distinct clusters (audit 31 §5.3).

---

## 8. Part F — Key Wave-3 corrections and errata

All entries are from audits 25–30; prior wording is quoted or summarized for traceability.

| # | Topic | Prior / raw statement | Wave-3 correction / errata | Source |
|---:|---|---|---|---|
| 1 | Citation metadata tally | “68 OK, 10 minor, 2 mismatches, 2 not found” (audit 15 §4.3; RED_TEAM C-08) | **67 OK, 11 minor, 2 material mismatches, 2 no matching record** (82 refs; `[7]` Bohm year 1951, not 1955). | audit 27 §8–9 |
| 2 | Mirror footer counts | “198 rows / 202 footer dates differ” (audit 20) | **199 rows / 203 footer-date occurrences differ**; 361 main rows with `[UTC …]` footers, 368 footer lines; total 4,199 = 4,181 main + 18 context; 9 `[OUTDATED]`. | audit 30 `W3-PROV-03` |
| 3 | Mirror marker/image counts | “58 empty + 40 marker-only = 98”; “16 image-only posts” | 40 regex matches include **31 substantive bracket-wrapped prose** posts; only **9** are short labels → **58 empty + 9 labels = 67** text-empty/label rows; 19 Dec thread has **15 text-empty image posts / 17 posts with images**. | audit 30 `W3-PROV-03` |
| 4 | Claim-register chronology | 21/22 C rows print mirror `createdAt`; timeline 17 Dec → 18 Dec → 19 Dec and dates 15 Jan / 26 Feb | Original dates: C-02–C-05 **17 Dec 2025**; C-06 **19 Dec 04:33**; C-07/C-21 **18 Dec 02:59 and/or 19 Dec 17:14–17:43** (unresolved window); C-08 **18 Dec**; C-09/C-10/C-22 **19 Dec**; C-11 **18 Dec**; C-13–C-16 **11 Jan 2026**; C-17–C-19 **28 Nov 2025** (predate paper deposit); C-20 **3 Dec and 15 Dec**; C-12 X announcement **31 Dec 2025 15:58Z**; X root **17 Dec 2025 17:00:36Z**. | audit 30 §4, `W3-PROV-01` |
| 5 | C-07 timeline | “17 Dec headline → 18 Dec errors → 19 Dec walk-back” | Not established: C-07/C-21 cluster footers span **18–19 Dec**; post-level mapping unavailable (truncated footer links). | audit 30 §6.1 |
| 6 | Figure 6 | “Several transitions mislabeled” (03 F-08 / 13 FT-06) | Line positions are **correct** on a hidden `1/λ`-linear scale; tick labels 428/484/557 nm are quarter-point fractional values (427.9/484.0/557.1 nm), not Balmer labels; caption “single-electron elements” wrong; **Medium** remains for misleading hidden axis. | audit 27 §3, §8.4 |
| 7 | Eq. (173) | Audit 11/crosswalk status “OK/Correct” | **Major defect** (A-30): second equality drops positive `Nκμ0(g1²/2)φE[\lvertψ\rvert²]`; random phases do not null `\lvertψ\rvert²`; Eqs. (174)–(175) conditional, (189) inherits. | audit 25 §6.1 |
| 8 | Eq. (102) | Audit 10 row 102 “Correct; intermediate display schematic but valid” | **Minor typo**: middle expression duplicates `F^{μν}` where `F^{νμ}` required; final zero correct (`21-SYM-08`). | audit 25 §6.2 |
| 9 | Audit 10 Eq. (104) | “Omits the `1/μ0` normalization implied by (95)” | **False positive/imprecise**: Eq. (104) defines `J_M^μ=κ(…)`; with `∂_μF^{μν}=μ0J^ν` a current correctly carries no `1/μ0`; missing overall `μ0κ` is in Eq. (100). Inherited `g2` sign defect remains. | audit 25 §6.3 |
| 10 | `15-CIT2-01` | Claimed Consa formula error on p. 15 | **Withdrawn**: rendered p. 15 prints `2√(1+α/π)`; earlier finding was a `pdftotext` artifact; not resurrected. | audit 27 §5 |
| 11 | CIRG / `23-EX-03` | Audit 23: “CIRG not confirmed by primary source; set up by Anthropic; RSA factoring break” | CIRG is a real, independent **21-member** group (launched 29 Nov 2026; statement 30 Nov); `cirg.org` registered 2022-06-06, transferred 2026-11-23 (“4 years ago” literally true but cherry-picked); **not** set up by Anthropic; actual result is asymptotic **quantum** cryptanalysis of structured module lattices (ML-KEM/ML-DSA), **no classical improvement, no practical break**; not RSA factoring and not an sntrup761 attack. | audit 29 §3, R-13 |
| 12 | `21-SYM-04` | High | **High→Minor**: Eqs. (9)/(247) literal `(√mc)²=mc` is a dimensional typo in motivational/toy expressions; intended `(√m c)²`; not load-bearing. | audit 25 §4.5, §6.6 |
| 13 | `21-SYM-05` / Eq. (23) | High / “Contradicted High” | **High/Medium→Medium**: local phase gradient need not satisfy free mass-shell; real defect is unproved local-to-aggregate identification and silently dropping `k_y,k_z`. | audit 25 §4.5, §6.7 |
| 14 | `21-SYM-12` / Eq. (166) | Medium Eq. (166) spectral-radiance defect | **False positive as Eq. (166) defect**: Eq. (166) is standard spectral energy density `u_ν`, introduced on p. 59 as “spectral energy density”; “peak spectral radiance” is p. 58 prose. Figure 3 scale is a real separate figure finding (`13-FT-03`). | audit 25 §4.5, §6.8 |
| 15 | `16-GAP-05` | High | **High→Medium**: paper explicitly excepts charge quantization from “no quantum assumption” (§12 p. 88); gap is missing topological/winding derivation of `q` and unsupported vorticity explanation. | audit 26 §8.12 |
| 16 | `16-GAP-07` | High | **High→Medium**: phase-convention flip gives positron-like current sign, but final Compton frequency-shift formula is independent of sign; fixable convention/sign error. | audit 26 §8.13 |
| 17 | `08 A-04`; `08 A-12`; `08 A-11` | A-04 Critical; A-12 Medium; A-11 Medium–High | A-04 “unfalsifiable” → **Major** (incomplete/unspecified, not logically unfalsifiable; author calls work “just a restructuring”); A-12 **duplicate of F-01/B-01** (should be Critical, not Medium); A-11 normalized **Medium**. | audit 26 §8.9–8.11 |
| 18 | `F-06` / `B-05` `g=1` | Unqualified “g=1 claim” | **Partial false-positive subclaim**: paper explicitly says “assuming identical charge and mass distributions, the gyromagnetic ratio equals 1”; valid criticisms remain (Born rigidity, hidden radius, SU(2), Poincaré stress). B-05 remains Major partial. | audit 26 §8.1 |
| 19 | `F-07` / `B-06` Poincaré source | Exact quote attributed to 1906 *La fin de la matière* | Exact sentence is from **1908 *Science and Method*** (ref. [10]), not 1906 essay; both texts conditional and record Kaufmann; “positive electrons” = positive charge carriers, not positrons. | audit 26 §8.2 |
| 20 | `F-19` / `B-17` “circular geometry” | “Appendix C ring-model rejection circular” | **“Circular” overstated**: `a=καR` with β=κ=1 is a self-consistent/tuned ansatz importing `r_e`; valid criticisms are over-parameterization, no zero-parameter prediction, false “minute” sensitivity, overbroad rejection of toroidal models. | audit 26 §8.3 |
| 21 | `F-03` / `A-04` assumptions wording | “≥15 hidden assumptions” | Not all fifteen are “hidden”: Lorentz invariance, conservation, U(1) setup are openly assumed; illustrative count is not exact parameter count. Critical stands. | audit 26 §8.4 |
| 22 | `F-20` / muonic hydrogen | “Numerous anomalies” in muonic hydrogen | Proton-radius puzzle largely resolved by later measurements (~0.84 fm); muonic hydrogen tests bound-state QED/lepton universality with universal `ℏ,α`, not species-dependent `ℏ`. Finding stands with tightened wording. | audit 26 §8.5 |
| 23 | `07 L-03/L-05/L-16` precision | Dehmelt direct radius; generic `Λ(eeee)>8.3 TeV`; `E_rms/E_crit≈0.25` | Dehmelt `R_g<10⁻²² m` is inferred/model-dependent; PDG contact limit `Λ_LL^+ (eeee)>8.3 TeV` (and `Λ_LL^−>10.3 TeV`); SLAC E-144 reached **electron quantum parameter `χ_e≈0.25`**, not clean `E_rms/E_crit`. Conclusions stand. | audit 26 §8.6 |
| 24 | `07 L-06` Landau pole | `~10²⁷⁸ GeV` estimate | Cited by Gies & Ziebell (2020) to Gies & Jaeckel (2004); Gies & Ziebell themselves study asymptotically safe QED fixed points; attribute precisely. | audit 26 §8.7 |
| 25 | `07 L-09` vs `D-01` / `B-17` | L-09 High, D-01 Critical, B-17 High | Treat **D-01 Critical** (public “solved” headline), L-09 as literature/numerical support (Major), B-17 ring model **Major**; do not count L-09 as independent Critical. | audit 26 §8.8 |
| 26 | Audit 26 secondary rows | Included in same tables/prose | F-22 Medium, F-23 Minor; L-11–L-17; A-11 Medium, A-12 duplicate/Critical, A-14 duplicate/Major are **excluded from the 56 required-tier counts**; documented for traceability. | audit 26 §9.1 |
| 27 | `03 F-12` severity | Low (bundled) | Figure 3 component re-normalized **Major** (off by ~10¹⁸; ratio 9.99×10¹⁷); Low applies only to Eq. (185) `z/x` and Eq. (247) sqrt slips. | audit 27 §8.7 |
| 28 | `04 F-08` `[35]/[36]` dispute | “Zitter dispute misread” wording | `[35]` author-list defect (duplicate Catillon, missing Spighel) solid; `[36]` (Bauer) is an alternative Dirac-consistent analysis, not a rebuttal; narrow “dispute” wording. Medium remains. | audit 27 §8.5 |
| 29 | `14 HIS-10` Schrödinger 1927 | “Largely ignored” | Not established by citation record (~90 citations); keep Minor but rephrase as specialist wave-mechanical reinterpretation whose reception is not documented. | audit 27 §8.6 |
| 30 | `11-EQ-02` Eq. (162) | Formula error framing | **Partially validated Minor**: Eq. (162) `λ_peak=b/T` is itself standard; defect is preceding sentence differentiating `B(ν,T)` instead of `B_λ`. | audit 25 §6.11 |
| 31 | `11-EQ-07` carrier convention | Factor-2 contradiction | Ambiguity real, but exact factor depends on whether `q,m,n_s` denote electrons or Cooper pairs; state convention before claiming contradiction. Partially validated Minor/Medium. | audit 25 §6.12 |
| 32 | `17-MP-01` | Impact mass 84–90 t; KE 2.36–2.53 GJ; ~8.5–9× | ASCE gives **181,520 lb (~82.3 t)** and 780 ft/s; KE **~2.33 GJ**, **~8.4×** the 279 MJ threshold. | audit 28 §5 |
| 33 | `17-MP-06` | Fordow depth and MOP penetration | “8 m reinforced concrete” is not simply a feet/metres error: NPR/National Academies gives ~**7.9 m in medium-strength rock**; solid error is 800 m–1 km Fordow depth; “MOP useless” contested, not established. Depth **Major**; penetration **Medium**. | audit 28 §5 |
| 34 | `17-MP-07` | “~50 planned” B61-13s | Analyst estimate (FAS), not official production quantity. | audit 28 §5 |
| 35 | `17-MP-08` | “~13× the mean surface-field rate” | Only if 0.38% treated as 20-year figure; Swarm figure is 2014–2025 (11 yr), so annualized comparison **~7×**, not 13×. | audit 28 §5 |
| 36 | `18-ME-01` | “181,000 metric tons” | NIST NCSTAR 1 says “Roughly 200,000 tons” (two towers); 181,000 t is the conversion; NCSTAR 1-1 not directly re-read. | audit 28 §5 |
| 37 | `18-ME-16` acoustic absorption | ~9 dB at 1 kHz over 1.9 km | ISO 9613-1 at 20 °C/50% RH: ~**3–4 dB** at 1 kHz, ~**50 dB** at 4 kHz, ~**614 dB** at 15 kHz; 34 dB drop still inconsistent with absorption. | audit 28 §5 |
| 38 | `18-ME-18` horizon | ~2,260 km at 400 km | Line-of-sight horizon ~**2,290 km** (R=6,371 km); containment-within-Iran conclusion unaffected. | audit 28 §5 |
| 39 | `20-INV-02` dates | “18–19 Dec” original dates for `3makdpjbtrk2w`/`3makfbtv2ns2c` | Original dates not present as footers in mirror; mirror capture 21–22 Dec; treat “18–19 Dec” as X-derived/`[UNVERIFIED]` from JSONL alone. | audit 28 §5 |
| 40 | `17-MP-04` / `18-ME-03` origin | “Pre-correction unit-error” value | Origin from an X correction thread not present in mirror; independent arithmetic confirms 150 kT corresponds to `k50≈0.08 cm` (6 Mt at 0.008 cm). | audit 28 §5 |
| 41 | `19-MA-03` | High; “contradicted by safety evaluations” | **Downgraded Major→Medium**; safety cards are aggregate, unclassified, lower-bound evaluations; specific jailbreak/MRR claim remains `[UNVERIFIED]` anecdote. | audit 29 R-02 |
| 42 | `19-MA-05` | Fab 28 “only Intel 7 fab”; “Intel 7 no EUV”; 36% Qatar helium export; 14900K caused Fab 38 cancellation | Fab 28 is one of several Intel 7 fabs (also Fab 42 Arizona, D1X Oregon); Intel 7 DUV-dominant with limited/uncertain early EUV; Qatar ~30–33% global supply (36% export unsupported); Fab 38 halted June 2024/frozen 2025 amid financial/foundry troubles; Intel Israel ~9,350, Kiryat Gat ~4,000; ASML 2025: 279 DUV vs 48 EUV. | audit 29 R-03 |
| 43 | `19-MA-12` | “More than a third on communication/meetings/collaboration”; “10.9 h/week meetings” | Microsoft Research “Time Warp” (484 developers): Coding ~11% prose/~14% table, Debugging ~9%/~11%, Communication & Meetings ~12%/~13%; study does not report “more than a third”; 10.9 h/week unverified. 90% claim remains false. | audit 29 R-04 |
| 44 | `19-MA-04` | “47% per quarter” as general AI price trend | Epoch’s 47%/quarter is a **frontier, fixed-score, model-free** estimate; all-model average 5.3–10.2%/quarter; frontier envelopment 27.2–38.1%; total task bills can rise; RTX 5090 down ~23% from Oct 2026 peak. | audit 29 R-05 |
| 45 | `19-MA-14` Mark I timeline | “8-bit digital classification”; “first perceptron analogue” | July 1958 public demo was an **IBM 704 simulation**; physical Mark I built **1959**, demonstrated **June 1960**; 8 response units ≠ 8-bit byte; FORTRAN claim `[UNVERIFIED]`; perceptron is an ancestor, not basis of all AI. | audit 29 R-06 |
| 46 | `19-MA-17` Drebbel | Mercury “highly conductive” | Feedback used thermal expansion of trapped air/alcohol moving mercury → cork/float → lever → damper; conductivity not the mechanism; “most important theory” framing opinion. | audit 29 R-07 |
| 47 | `19-MA-18` Perplexity / OpenAI | “164% pure compute”; net loss conflation | Perplexity spent **164% of 2024 revenue** on AWS + Anthropic + OpenAI infrastructure/model access (not pure compute); OpenAI 2025 **operating loss $20.92B** vs net loss ~$38.5B including ~$41.55B non-cash charge. | audit 29 R-08 |
| 48 | `19-MA-19` Clay / Lean | “Clay update” / RH claim | No Clay action reported in sources consulted; Riemann-hypothesis proof is RH plus GRH for Dirichlet L-functions; Lean FRO/Mathlib certified **2026-11-21** with multiple independent kernels; Clay rules require journal publication + two years; human digestion ongoing. | audit 29 R-09 |
| 49 | `19-MA-08` FLOP threshold | GPT-3 3.14×10²³; “>30 models” | GPT-3 ≈**3.1×10²³ FLOP**; **33 public models from 12 developers** at ≥10²⁵ FLOP as of June 2025; no universal threshold at 6.02×10²³. | audit 29 R-10 |
| 50 | `19-MA-11` data supply | 2026 AI-generated web-share figures | Mark 2026 web-share citations (arXiv:2604.26965, 2610.36631, Graphite ~50%) `[UNVERIFIED]` in this pass; core Epoch projection remains (≈300T quality-adjusted tokens; exhaustion 2026–2032, median ~2028). | audit 29 R-11 |
| 51 | `19-MA-07` / “Mc” | Wiles “true due to Lean”; Robbins “Robin”, 1970 | Wiles 1995 proof human peer-reviewed; complete Lean formalization announced 2026-09-04 (after Aug post); Robbins problem solved by **EQP** 1996-10-10; **McCune** published simpler proofs 1997; name Robbins not “Robin”; interval ~63 years. | audit 29 `19-MA-07` |
| 52 | `23-EX-02` NIST/crypto context | RSA 2048→4096; “OpenSSL→sntrup761” | NIST IR 8547 (Oct 2026): RSA-2048 deprecated after 2030, disallowed after 2035; high-impact PQC key establishment by 2030-12-31, signatures 2031-12-31; Nov 2026 incident targeted module lattices (ML-KEM/ML-DSA), not sntrup761/RSA; OpenSSL 3.5 groups verified. | audit 29 R-12 |
| 53 | `23-EX-04` compression ratio | “50,000× smaller” | 60 MB/62 KB ≈**970–990×** (decimal ~968×); 50,000× would require ~3.1 GB baseline; Egaroucid has no official per-level Elo; no weights/code/eval harness released. | audit 29 R-14 |
| 54 | `23-EX-07` glia | “Orch-OR completely ignores glial cells” | Hameroff 1998 explicitly extended microtubule quantum states to glia via gap junctions; later reviews include glia; critics dispute anatomy/decoherence (Georgiev 2007; McKemmish 2009); Hameroff 2014 says glia–neuron gap junctions had not been found/untested. | audit 29 R-15 |
| 55 | `19-MA-21` / `19-MA-23` | Independent findings | Partial duplicates: MA-21 EHT part → `17-MP-19`; MA-23 LLM-agreement part → `05-F9`/`06-V-08`; only Fock/model-date details new (`[UNVERIFIED]` outputs). | audit 29 R-01/R-17 |
| 56 | `24-PROV-01`–`04` severity | High | **High→Medium** (provenance/citation-quality, not Major threats to technical claims); `PROV-06/08/09/10/12` → **Minor**; `PROV-11` = duplicate of `INV-02`/05-F8; `PROV-12` audit limitation not artifact finding. | audit 30 §6.2 |
| 57 | `24-PROV-04` HTTP 410 / “inflate uptake” | “Two record IDs return HTTP 410”; “misleadingly inflate uptake” | Only `18005877` returns **410**; `18057637` returns **302 → `18057638`**; both DOI chains resolve to latest versions. Prefer “index-dependent and version-pair-inflated” (Zenodo broker 0; DataCite 4 = two Zaiken version pairs; OpenAlex 2 = Zaiken + DihedralFractal; no peer-reviewed citation); no intent inferred. | audit 30 §2 |
| 58 | `20-INV-01` severity/counts | High; 198 rows/202 dates | **High→Medium**; recount **199 rows / 203 footer dates**; mirror data hygiene recoverable from footers; 18 non-author rows; 9 `[OUTDATED]`. | audit 30 §3 |
| 59 | `20-INV-05` components | Bundled “scientific claims” | Muon g-2 final 127 ppb agrees with WP25 lattice-HVP at ~0.6σ; proton radius puzzle largely resolved near ~0.84 fm; sonoluminescence light established but bubble-fusion nuclear claims not replicated (PRL 89, 104302; PRL 98, 064301); JWST vague/`[UNVERIFIED]`; keep separated. | audit 30 §3.1 |
| 60 | `20-INV-06` image posts | “16 image-only posts” | 19 Dec thread has **15 text-empty image posts**; 17 posts contain images; “10 different instances” not evidenced by mirror; image text confirmed. | audit 30 §3 |
| 61 | Fine-structure arithmetic | Root “within 1.2%”; sensitivity −3%/+7%; “chapter 11”; “8 from ring geometry” | Root `α=0.007410396` (`1/134.94555`) = **+1.549%** vs α; sensitivity `α_core 1.5–2.0` → **−1.048% to +11.480%**; `8/e^7=0.0072950557` = **−0.03148%**; Eq. (254) γ=2 ratio 0.98756 vs γ=1.615 0.64395 vs γ=1/(2π) 0.006254; Eq. (256) no real root for geometric γ=1/(2π); `8=2πγ²` with fitted γ=2 rejected p. 97. | audit 30 §4.1; audit 25 §5.6 |
| 62 | `11-EQ-02` / Eq. 162; `11-EQ-07` | See §F entries 30–31 | Formula/justification and carrier-convention corrections as above. | audit 25 |
| 63 | `Eq. (255)` numeric | Audit 21 row 115 “printed 98.75% correct” | Exact 98.7564586% → **98.76%**, printed 98.75% is truncation (`W3-MATH-04`); no effect on rejection/root. | audit 25 `W3-MATH-04` |
| 64 | Audit 21 dangling `SYM-22` | Bottom line cites “SYM-21/22” | Only `SYM-21` exists; `SYM-22` is a dangling reference (report QA). | audit 25 §4.5 |
| 65 | Audit 15 map rows 28–29 | Still “Formula not supported” | Contradicts withdrawal `15-CIT2-01`; change to “No defect: formula `2√(1+α/π)` correct; only terminology loose.” | audit 27 §8.2 |
| 66 | Audit 15 reference count consistency | “67 in audit 04 + 15 here” vs “68 + 14 new” | Use consistent **68 + 14 = 82** (or count `[7]` separately). | audit 27 §8.3 |
| 67 | `15-CIT2-05` / `04 L-36` content | `[76]` closed access | Remains `[UNVERIFIED]`; only content-unverified reference affecting a load-bearing citation; metadata correct. | audit 27 §5, §10 |
| 68 | `19-MA-06` canonical | Audit 19 High | Duplicate of `17-MP-24` (same posts/rkeys); canonical **Medium** under `17-MP-24`; remove from unique High tally. | audit 29 §6.1 |
| 69 | `17-MP-03` wet launch | Finding title “must always be wet launched” | Actually **supported** (flooded tubes); wrong parts are “only nuclear payload”, “no conventional load”, “sea floor”, “merchant submarine”; title overbroad; remains **Major partial**. | audit 28 §1, §2 |
| 70 | `18-ME-19` / `17-MP-09` SADM | “100 pound variant” | No correction to B54 Mod 1/2 weights; SADM packages ~27 kg (M129) and ~70 kg (M159); “100 pound variant” still wrong. | audit 28 §5 |
| 71 | `20-INV-01` 19 Dec thread count; `19-MA-05` helium/TSMC date | See above | TSMC $100B/2nm-below announcement dated 16 Jul 2026 (some secondary reports 16 Jun 2026); Qatar 36% export unverified; 19 Dec thread 15 image-only. | audit 29 R-03; audit 30 |
| 72 | Audit 25 prior status snapshots | `EQUATION_CROSSWALK` row 102 “Correct”, row 136 “Correct”, row 173 “OK/Correct”, row 23 “Contradicted High” | Row 102 → **Minor typo** (`21-SYM-08`); row 136 → **Minor** (`21-SYM-17`, E vs E0); row 173 → **Major error** (A-30; 174–175 conditional, 189 inherited); row 23 → **Medium** (local/aggregate conflation: `21-SYM-05`). Crosswalk tallies unchanged in that report; overrides recorded for downstream consistency. | audit 25 §8.3 |

---

## 9. Part G — Wave-4 final validation findings (24 rows)

All are **New/W4-derived**. Counts: **0 Critical, 1 Major, 7 Medium, 16 Minor**. Source reports: audits 33, 34, 35, 37. No audit 36 exists.

| ID | Norm. severity | Short finding | Location | Confidence | Validation status |
|---|---|---|---|---|---|
| W4-PAPER-01 | **Minor** | Rydberg 1888/1889 credited with analyzing H, He⁺, Li²⁺ “all having only one orbiting electron”; He⁺ Pickering series was 1896, identified 1913. | §11.4.1 pp. 67–68 | High | New/W4-derived; corrects `HC-14`/`HC-54`. |
| W4-PAPER-02 | **Minor** | 3D cube invoked but Eq. (164) is the 1D string formula `ν_n=nc/(2L)`, not 3D `ν=(c/2L)√(n_x²+n_y²+n_z²)`. | §11.1 p. 59 Eq. (164) | High | New/W4-derived; extends `A-32`/`03-F-01`. |
| W4-PAPER-03 | **Minor** | “That very same experiment” >m_ec² robustness misattributed to Compton 1923 (~17.5 keV); >511 keV rows are modern Cs-137/Tl-208 data. | §5.5 p. 19; §11.7.7 p. 85; §12 p. 89 | High | New/W4-derived; extends `B-14`/`14-HIS-08`. |
| W4-PAPER-04 | **Minor** | “Arbitrary volume V” criticism invalid: V cancels between `\lvert M\rvert²∝V⁻¹` and `ρ(E)∝V`; continuum limit standard. | §11.4.8 p. 75 | High | New/W4-derived; distinct from `12-EQ-06`. |
| W4-PAPER-05 | **Minor** | Footnote 56 Dirac quotation has no reference, page, lecture, or bibliography entry. | p. 76 n. 56 | High (uncited); Medium (source identity) | New/W4-derived; extends `15-CIT2-07`/`C-09`. |
| W4-PAPER-06 | **Minor** | Primary sources for Balmer, Rydberg, Haas, Kramers, Sommerfeld, Pauli discussed but absent from [1]–[82]. | pp. 6, 67–70; refs pp. 100–104 | High | New/W4-derived; extends `15-CIT2-10`. |
| W4-PAPER-07 | **Minor** | “Linearly independent” operators do not force `g3=0`/`g2=g1²/4`; extra steady-state/compact-support/gauge assumptions needed. | §10.3.3 pp. 50–51 Eq. (115) | Medium–High | New/W4-derived; extends `02-F-06`/`10-EQ-04`. |
| W4-MIR-01 | **Medium** | COVID-19 vaccine thread: 19-nt sequence not proof of engineering; cited patent is oncology, not vaccine; LNP/sperm identity false; integration misstated (in vitro Huh7). | Mirror `3m5x22yqivs2d` etc.; X `1990924809023451454` | High (patent/sequence/LNP); Medium–High (integration) | New/W4-derived. |
| W4-MIR-02 | **Medium** | A1/A2 β-casein/BCM7: polymorphism and opioid peptide real; “severe long-term illness”/“addictive” unsupported; β-casein (~30%) conflated with total casein (~80%). | Mirror `3lkfo3gwl3222` etc. | High | New/W4-derived. |
| W4-MIR-03 | **Medium** | Retrocausality/precognition “confirmed by the DIA and CIA” unsupported; 1995 AIR evaluation found remote viewing unreliable; Bem 2011 failed replication. | Mirror `3lrcav26u6c2w` etc.; X `1932478652752802000` | High | New/W4-derived. |
| W4-MIR-04 | **Minor** | Smartphone audio “~50 dB drop over 220 m” uncalibrated/implausible (spreading ≈6.9 dB); boxcar/Sinc correction credited qualitatively only. | Mirror `3l53woymhzu2g` etc. | Medium–High | New/W4-derived; narrows `17-MP-10`/`P-33`. |
| W4-MIR-05 | **Minor** | Mars/Swift two-moon prediction real coincidence; stated 10/21.5 h are +30.7%/−29.0% from actual 7.65/30.3 h. | Mirror `3mfraji6x6m2i` etc.; X `2026960399934091319` | High | New/W4-derived; corrects `17-P-73`. |
| W4-MIR-06 | **Minor** | “Darwin abandoned evolution,” “random mutation invalid,” “Lamarckism valid via epigenetics” false/overstated. | Mirror `3lkhma3mb3d24` etc.; X `1728745204860252585` | High | New/W4-derived. |
| W4-MIR-07 | **Minor** | “Male DNA from sex ends up in the brain”/“share all DNA” misstates microchimerism (Chan 2012; pregnancy-associated, no sexual transmission). | Mirror `3lckokkkvmk2i`, `3lckokn7drc2i` | High | New/W4-derived. |
| W4-NUM-01 | **Minor** | Coulomb-law precision printed as 10¹⁶ (positive), not 10⁻¹⁶ or “one part in 10¹⁶”; literal sentence off by 32 orders. | p. 61 §11.2.1 | High | New/W4-derived. |
| W4-PUB-01 | **Medium** | 17 Dec morning fine-structure thread and 10:02:34 pre-commitment omitted from C-register timeline; morning X statuses live; `[OUTDATED]` third-party. | X `2001231538495861127`, etc.; mirror `3mahzkpsjnc2e`–`3mahzlklu7k2e` | High quotes/dates; Medium semantics | New/W4-derived. |
| W4-PUB-02 | **Medium** | “Scale free… as I had proven in the superconduction part” unsupported; no proof in paper; BEC δ=1.615 transfer unproved. | X root/B `3mai4ryeqkj2o` | High (no proof) | New/W4-derived. |
| W4-PUB-03 | **Major** | “Two parameters” hides Eq. (254)'s four parameters (β, γ, κ, δ) and fitted γ=2; γ=1 gives 24.69%, γ=2 gives 98.76% (factor-4 fit), then p. 97 rejects the model. | X root/B `3mai4ryepl62o` etc.; Eq. (254) | High | New/W4-derived; supports Critical `D-01`. |
| W4-PUB-04 | **Medium** | 19 Dec 6:26 post inverts α radius ratio (says α=outer/inner); actually α=r_e/λ̄_C=inner/outer; 3/4 speculation unsupported. | Mirror `3makfowjrxt2c`, `3makfowjrxu2c` | High | New/W4-derived. |
| W4-PUB-05 | **Minor** | “Analysis from 1970” on NLSE is ref [82] Roberts & Grant (1971). | X root/B `3mai4ryeqkj2o`; refs p. 104 | High | New/W4-derived; C-21 already noted 1971. |
| W4-PUB-06 | **Medium** | “Without making ansatz or postulates” contradicted by R=βλ̄_C, a=καR, β=κ=1, γ=2 fit, δ=1.615 import, admitted free variable/2π. | X root/B `3mai4ryerjt2o`; Eq. (253)–(254) | High | New/W4-derived. |
| W4-PUB-07 | **Minor** | Superfluid-vortex analogy imprecise: quantized circulation (Γ=h/m), not a “Noether charge”; “mass from vorticity”/“any speed” overbroad. | X root; paper p. 95 fn. 69, p. 9, p. 27 | Medium–High | New/W4-derived. |
| W4-PUB-11 | **Minor** | “All physics textbooks censor 1890s–1930” unsupported generalization; no text/omission identified. | Mirror `3mahxmbn7l22u` | High (vague) | New/W4-derived. |
| W4-PUB-16 | **Minor** | Removed-image “function is almost LINEAR… proof will be in paper” unverified: image unavailable, no proof in paper, Eq. (254) logarithmic, δ sensitivity ~12.5%. | Mirror `3makdpjbzn22w` | High (absence); Low (function) | New/W4-derived. |

Not new rows: `W4-PUB-08/09/10/12/14` duplicates/cross-refs; `W4-PUB-13/15` validated qualifications. There are no `W4-CRIT` or `W4-MAJ` IDs.

---

## 10. Part H — Wave-4 corrections and errata

Full consolidated list with sources is in [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md) §4. The material register changes applied in this file:

| # | Topic | Correction / errata | Source |
|---:|---|---|---|
| 1 | `D-07` | Major → **Medium** (Wave 4 recheck; posture/credibility, not load-bearing). | audit 32 §1 |
| 2 | `D-02` ↔ `20-INV-02` | Marked **Duplicate**; count once. | audit 32 §5.1; audit 37 |
| 3 | `A-29` bundle | Major component is `13-FT-03`; not an independent Major. | audit 32 §5.2 |
| 4 | `A-09` mapping | Corrected: p. 25 direct recheck; crosswalk row 31 was `E=χω`/A-02, not A-09. | audit 32 §9 |
| 5 | `18-ME-16` ISO 9613-1 | ≈**8.9 dB** at 1 kHz, ≈**56 dB** at 4 kHz, ≈**621 dB** at 15 kHz over 1.9 km. | audit 32 §9 |
| 6 | `18-ME-01` | 90,000 t/tower is approx correct against NIST's two-tower 200,000 short tons; contradiction is “vanished/turned to dust.” | audit 31 §4.14 |
| 7 | `18-ME-03` | 150 kT claim is in the mirror; X correction `1834595217082892431` is external. | audit 31 §4.15 |
| 8 | `17-MP-10` | **Partially validated**: smartphone 50 dB/220 m uncalibrated; boxcar correction qualitative only. | audit 34 §3 |
| 9 | `17-P-73` | Mars/Swift periods 10/21.5 h are ~30% off actual 7.65/30.3 h; partial coincidence. | audit 34 §3 |
| 10 | `W3-PROV-06` / Eq. (254) “8” | Log 8 is Kelvin/Neumann ring constant (supported); prefactor 8π = 2πγ² at fitted γ=2 (p. 97 rejects); `2πγ² ≠ 8`. | audit 35 §8; audit 37 §7 |
| 11 | `13-FT-19` / Table 1 row 3 | “Kinematic impossibility” requires fixed electron f0; with free f0 row returns 120.796 EHz. | audit 35 §8 |
| 12 | `D-01` “1.2%” | +1.549% is α-root error; 1.2435% is forward Eq. (255) mass shortfall at γ=2 (printed 98.75% vs exact 98.7565%). | audit 31 §4.10; audit 37 §4 |
| 13 | `E-01` | PCSFT cited but dismissed; omitted prior art is Madelung/Nelson/Wallstrom/Drezet/Gomila. | audit 31 §4.11 |
| 14 | `A-02` / `A-04` / `B-03` / `C-01` / `16-GAP-01` wording | Open concession on χ fit; “excludes openly assumed/fitted inputs”; [79,80] are Bell not Bohm; Pippard nonlocal kernel; p. 43 `[ψ]=1` admission. | audit 31 §7 |
| 15 | Public chronology / quotes | Original dates (not mirror capture), C-14 antecedent corrected, 199/203 footer counts, per-post C-07/C-21 cluster unresolved; 9 W4-COR fixes. | audit 37 §7 |
| 16 | Paper-history / crosswalk errata | Rydberg He⁺/Li²⁺ anachronism; Compton >511 keV modern data; missing primary refs; V cancels; Eq. (115) linear-independence gap. | audit 33 §4 |

---

## 11. Part I — Wave-5 residual audit findings (3 rows)

All are **New/W5-derived**. Counts: **0 Critical, 0 Major, 1 Medium, 2 Minor**. Source reports: audits 38–40.

| ID | Norm. severity | Short finding | Location | Confidence | Validation status |
|---|---|---|---|---|---|
| W5-MIR-01 | **Medium** | 2024 vaccine thread: mRNA “entered the nucleus of many cells”; “deadly spike proteins” in neurons; IgG4-RD/“cytokinopathy”/organ-rejection leap; “30% saline” unsupported. | Mirror `3l37ihpojxz2q`, `3l37ihqrxjm2x`, `3l37ihquoi327`, `3l37ihqxfx22o` (2024-09-02) | High on nucleus/cytoplasm; medium-high on IgG4/clinical | New/W5-derived; extends `W4-MIR-01` to earlier thread. |
| W5-MIR-02 | **Minor** | Lactation anatomy: “mammary glands consist of 20 alveolus” conflates lobes and alveoli; human breast has 15–20 lobes, each with many alveoli. | Mirror `3l5d5dfifzb2l` (2024-09-29) | High | New/W5-derived. |
| W5-MIR-03 | **Minor** | “US had no more nuclear bombs after Nagasaki” false; a third bomb was forthcoming/being prepared. | Mirror `3l37jxj72ab2i` (2024-09-03) | High | New/W5-derived. |

---

## 12. Part J — Wave-5 corrections and audit-QA notes

| # | Topic | Correction | Source |
|---:|---|---|---|
| 1 | `sources/cirnosad-claims.md` | Stale caveats corrected: 199 rows/203 footer dates; mirror selectivity; original footer/X dates; C-07 follow-up; C-08 chronology; C-09 `8/e^7`; C-14 photon wording; C-21 numeric disproof; C-22 “8” explanation. | audit 38 §4 |
| 2 | `audits/33-final-paper-gap-hunt.md` | Escaped raw pipe characters in two W4-PAPER table cells for Markdown table consistency. | Wave-5 QA |
| 3 | Audit 32 `†` list | ASCE and NIST NCSTAR 1-3B reopened directly; other source identities search-confirmed; paywalled items remain marked. | audit 38 §3 |
| 4 | `W3-PROV-04` missing X captures | Eight captures added to `sources/` (statuses listed in audit 38 §2). | audit 38 §2 |
| 5 | `W4-PAPER-05` / `W4-PAPER-01` / `W4-PAPER-03` | Dirac 1975/1978 quote context; Rydberg/Pickering and Compton Mo Kα facts confirmed. | audit 38 §3 |
| 6 | Wave-5 equation checks | `checks/verify_wave5_deep.py` added; no new equation/model finding. | audit 39 |

---

## 13. Part K — Wave-6 residual audit findings (4 rows)

All are **New/W6-derived**. Counts: **0 Critical, 0 Major, 3 Medium, 1 Minor**. Source reports: audits 41–42.

| ID | Norm. severity | Short finding | Location | Confidence | Validation status |
|---|---|---|---|---|---|
| W6-MIR-01 | **Medium** | SIDS caused by vaccines: ecological correlation cannot prove causation; on the thread's linked Miller–Goldman paper and clinical claims conflict with CDC/AAP evidence. | Mirror `3mts6w3njbs2q` etc. (footer Aug 20, 2026) | High | New/W6-derived. |
| W6-MIR-02 | **Medium** | Haplogroup X distribution used to infer Bronze Age Phoenician settlement in Britain/North America; conflates X2a/X2b and ancient migration timing. | Mirror `3l5dkqhcg2v2x`, `3l5dkqiuqjy2l` (footer Jul 13, 2024) | High on subclade/time-depth error | New/W6-derived. |
| W6-MIR-03 | **Medium** | “Survive a nuclear bombing unscathed” and “don't worry about radiation” are unsafe, false advice; no posture guarantees survival, and radiation/thermal hazards remain. | Mirror `3l6by7i5kwy2n`, `3l6byb3a7uo2n` (footer Oct 10, 2024) | High | New/W6-derived. |
| W6-MIR-04 | **Minor** | “Science cannot explain how planes work” repeats the common lift myth; lift is quantitatively predicted by fluid mechanics, while 3D Navier–Stokes regularity is a separate open problem. | Mirror `3lyqergwrqc2m`, `3lyqewisugk2m` (footer Sep 13, 2025) | High | New/W6-derived. |

---

## 14. Part L — Wave-6 media and citation reconciliation

| # | Topic | Correction | Source |
|---:|---|---|---|
| 1 | Paper-adjacent media | 66 images from all 41 paper-adjacent clusters retrieved and OCRed; all produced text or identifiable images; no new finding. | audit 42 §2 |
| 2 | `[21]` | Real SEP entry is *Philosophical Issues in Quantum Theory* by Wayne Myrvold (rev. 2022), not a Wüthrich entry; confirms existing `C-03`/`04-F-05`. | audit 42 §3.1 |
| 3 | `[77]` | Real closest record is Khrennikov, *Found. Phys. Lett.* **19**(4):299–319 (2006), DOI `10.1007/s10702-006-0796-9`, not *Found. Phys.* 40:532–563 (2010); confirms existing `C-03`/`04-F-04`. | audit 42 §3.2 |
| 4 | Cluster coverage | All 242 technical-topic clusters screened; 135 without prior exact post-rkey coverage triaged; 4 yielded new findings. | audit 41 §2–4 |

---

## 15. Part M — Wave-7 residual audit finding (1 row)

All are **New/W7-derived**. Counts: **0 Critical, 0 Major, 0 Medium, 1 Minor**. Source: audit 43.

| ID | Norm. severity | Short finding | Location | Confidence | Validation status |
|---|---|---|---|---|---|
| W7-OP-01 | **Minor** | Under the paper's own [A]=[ψ]=1 dimension convention, \((A_\mu A^\mu)^2\psi^*\psi\) is a mixed Lorentz-scalar, θ-neutral dimension-6 term with no gradient, contradicting the claim that every surviving dimension-6 term contains a gradient. No operator list/code is supplied, so the “7 monomials / 4 terms / 3 parameters” count is unreproducible. | pp. 51–52, §10.3.4 | High on the counterexample; exact intended 7 unverifiable | New/W7-derived; supports existing Major `A-23`. |

---

## 16. Part N — Wave-8 source-closure note (no new rows)

Wave 8 (audit 44) resolves two residual source gaps and adds **no new finding row**:

- Figure 5 (p. 68) matches the **NOIRLab/NSO Kitt Peak FTS** solar spectrum (`noao-sun.jpg`), credited on the source page to **N.A.Sharp, NOAO/NSO/Kitt Peak FTS/AURA/NSF**; the paper gives no credit. This confirms existing `13-FT-05`.
- The 958-second X root video is a third-party **Arvin Ash** fine-structure explainer, not author narration or derivation; it is background context. This resolves `G-05`.
- Numeric cross-reference scan of the paper text finds no citation above `[82]` and no equation reference above Eq. (236). No new defect.

See [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md), [`audit 44`](audits/44-wave8-source-closure-and-inner-consistency.md), and [`OPEN_GAPS.md`](OPEN_GAPS.md).

---

## 17. Part O — Wave-9 source-closure and claim-completeness note (no new rows)

Wave 9 (audit 45) closes the remaining reachable source items and adds **no new finding row**:

- **Figure 4 (p. 63)** is a direct reproduction of the graph on p. 820 of H. Kamerlingh Onnes, *Comm. Phys. Lab. Leiden* No. **124c** (1911), *KNAW Proc.* **14 II**, 818–821. Confirms existing `13-FT-04`; closes `G-03`.
- **3.6% formula image** (mirror `3makfbzvzhk2c` thread) is the classical thin-core vortex-ring energy \(E \simeq \frac12\rho\Gamma^2R[\ln(8R/a)-C]\); no parameter definitions or substitution producing 3.6% are supplied. The result remains covered by existing `20-INV-13` / `W4-PUB-09` (Medium); closes `G-06` as a source-recovery item.
- **Peacock `[38]`** thesis body verified: it argues no-signalling proofs are circular/question-begging, not that collapse/causality necessarily leads to circular definitions; confirms existing `15-CIT2-02` (Minor). **Bohm `[7]`** is Prentice-Hall 1951 (1955 later printing); no defect.
- **Completeness matrix:** all 8 abstract claims map to existing findings; 256/256 equations, 76/76 sections, and C-01–C-22 public claims have audit coverage; no out-of-range citation or equation reference.

See [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md), [`audit 45`](audits/45-wave9-source-closure-and-claim-completeness.md), and [`OPEN_GAPS.md`](OPEN_GAPS.md).

---

*End of validated issue register. Counts in Part E were verified programmatically against the Part A/B/C/G/I/K/M tables. Overall verdict: **NO-GO** unchanged; see [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md), [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md), [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md), [`OPEN_GAPS.md`](OPEN_GAPS.md), [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md), [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md), [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md), [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md), and [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md).*
