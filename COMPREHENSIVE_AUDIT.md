# Comprehensive Audit — *Relativistic Soliton Mechanics* and @cirnosad public claims

**Audit ID:** `audit-korobochka-2026-12-24`
**Audit date:** 2026-12-24. **Classification:** defensive, artifact-level audit; no person-level intent, identity, or protected-trait inference.
**Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104-page PDF. Companion public claims: X `@cirnosad` root status and its permissioned Bluesky mirror `@cirnosad.bsky.social` (third-party republication, not independent corroboration).
**Registers:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) · [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md) · [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md) · [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md) · [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md) · [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md) · [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md) · [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md) · [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) · [`OPEN_GAPS.md`](OPEN_GAPS.md) · [`EQUATION_CROSSWALK.md`](EQUATION_CROSSWALK.md) · [`SECTION_CROSSWALK.md`](SECTION_CROSSWALK.md) · [`RED_TEAM_AUDIT.md`](RED_TEAM_AUDIT.md) · [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md)

**Third-wave validation (audits 25–30):** all six red-team validation slices completed. Normalized active rows in [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md): **16 Critical / 78 Major / 126 Medium / 103 Minor** across 323 rows (raw row counts with overlap caveat). The third wave found no new Critical/Major equation defect, one new Major foundations finding (`W3-FND-05`: linearity/superposition assumed, not derived), 26 new W3 findings total (0 Critical, 1 Major, 10 Medium, 15 Minor), and corrected several inflated severities/counts. NO-GO unchanged.

**Fourth-wave final validation (audits 31–35, 37; no audit 36):** all **16 Critical rows** revalidated (**16 Validated**, 0 false positives, 0 unverified); all **78 Major rows** revalidated (**70 Validated, 5 Partially validated, 3 Duplicate**); **24 new Wave-4 findings** recorded (**0 Critical, 1 Major, 7 Medium, 16 Minor**). `D-07` normalized Major→**Medium**; `D-02` marked duplicate of `20-INV-02`; `A-29` is a bundle of `13-FT-03`. Updated normalized register: **16 Critical / 78 Major / 134 Medium / 119 Minor** across **347 active rows** (raw row counts with overlap caveat). NO-GO unchanged; full details in [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md).

**Fifth-wave deep audit (audits 38–40):** provenance/source completion, deep equation/model recheck, and residual mirror review. Eight missing X captures archived; ASCE/NIST primary documents reopened; `checks/verify_wave5_deep.py` added and run; **3 new findings** recorded (**0 Critical, 0 Major, 1 Medium, 2 Minor**: `W5-MIR-01`–`03`). No new equation/model defect; NO-GO unchanged. Updated normalized register: **16 Critical / 78 Major / 135 Medium / 121 Minor** across **350 active rows**; see [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md).

**Sixth-wave exhaustive residual audit (audits 41–42):** all 4,199 mirror rows and 242 technical-topic clusters screened; 135 previously uncited clusters triaged; 66 paper-adjacent images OCRed; two unresolved reference records resolved. **4 new findings** recorded (**0 Critical, 0 Major, 3 Medium, 1 Minor**: `W6-MIR-01`–`04`). No new Critical/Major finding; NO-GO unchanged. Updated normalized register: **16 Critical / 78 Major / 138 Medium / 122 Minor** across **354 active rows**; see [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md).

**Seventh-wave residual-gap audit (audit 43):** independent dimension-6 operator examples, Wheeler–Feynman prefactor check, and residual-gap closure attempt. **1 new Minor finding** (`W7-OP-01`); no new Critical/Major finding; remaining access-limited items listed in [`OPEN_GAPS.md`](OPEN_GAPS.md). Updated normalized register: **16 Critical / 78 Major / 138 Medium / 123 Minor** across **355 active rows**; see [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md).

**Eighth-wave source-closure audit (audit 44):** Figure 5 identified as the NOIRLab/NSO Kitt Peak FTS solar spectrum by N.A. Sharp; X root video identified as a third-party Arvin Ash explainer; inner citation/equation cross-reference scan found no out-of-range references. **No new findings.** Register remains **16 Critical / 78 Major / 138 Medium / 123 Minor** across **355 active rows**; see [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md).

**Ninth-wave source-closure and claim-completeness audit (audit 45):** Figure 4 exact source identified as Onnes Comm. Leiden 124c (1911), KNAW Proc. 14 II, 818–821, graph at p. 820; missing 3.6% formula image recovered as a classical thin-core vortex-ring energy formula with no parameter definitions/substitution; Peacock `[38]` thesis and Bohm `[7]` printing verified; abstract-claim/equation/section completeness matrix added. **No new findings.** Register remains **16 Critical / 78 Major / 138 Medium / 123 Minor** across **355 active rows**; see [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md).

---

## 1. Bottom-line verdict — **NO-GO**

| Question | Verdict | Basis |
|---|---|---|
| Is the paper an established derivation of QM, Planck/de Broglie, Klein–Gordon, or the electron soliton from classical nonlinear EM? | **NO-GO** | No soliton constructed; nonlocal kernel unspecified; `χ` calibrated; KG reverse-engineered; dimension-3/4 uniqueness basis misnormalized; core sign errors; no Born rule/spin/statistics/antiparticles/charge quantization. |
| Does it derive the fine-structure constant or validate the ring model? | **NO-GO** | Appendix C rejects the toy ring as “physically impossible on geometric grounds” (p. 97); the public implicit-equation root is `+1.549%` vs CODATA, not 1.2%; sensitivity range `−1.048%` to `+11.480%`, not −3% to +7%; `8/e^7` is an unexplained coincidence. |
| Is it a reliable guide to cited literature? | **NO-GO without line-by-line re-verification** | Citation integrity LOW–MODERATE (D): 82 refs all cited; 67 bibliographically sound, 11 minor defects (including `[7]` Bohm year), 2 material mismatches, 2 no-matching-record entries; several load-bearing sources contradict or fail to support the claim (Pippard 1953; Soffer–Weinstein; Planck 1901; Huntemann factor; Khrennikov record). |
| Does it meet its own ontology/experiment program? | **NO** | Spin/gravity used to eliminate rivals then omitted; process of elimination non-exhaustive; Bell/nonlocality asserted not formalized; Appendix A antibunching escape wrong; electron-soliton/no-go/experimental bounds unaddressed. |
| Is any part usable? | **Conditional** | A conditional spinless wave-kinematics reconstruction; some standard algebra and self-energy/Table arithmetic reproduce. Do not present it as validated derivation, new physics, or α derivation. |
| Share for critical study? | **GO-WITH-CONDITIONS** | Only with pinned caveats: unrefereed preprint; no soliton; χ fitted; spin/gravity/Dirac/Born rule omitted; Appendix C rejects the ring; public α claim contradicted/withdrawn. |
| Confidence | **High** on document contradictions, arithmetic, sign errors, citation contradictions, public-claim mismatches and provenance; **Medium** on a future nonlocal completion; **Low** on intent (not assessed). | Independent equation checks, SymPy/numerical reproduction, primary-source captures. |

**Nothing in the second wave overturns the NO-GO.** It adds one Critical derivation defect (`16-GAP-01`: wrong field normalization invalidates the claimed dimension-3/4 uniqueness proof), three Critical mirror-engineering findings (`18-ME-01/03/09`), and 203 additional new lower/medium/high findings while independently confirming the first-wave core signs and numerical claims.

---

## 2. Scope, coverage, and limits

### 2.1 What was audited
- **Full 104-page draft PDF**, §§1–12, Appendices A–C, Epilogue, References (pp. 100–104). **82 references**, **256 numbered equations**, **8 numbered figures**, **2 tables**, and **one uncaptioned meme image** in §11.3 (p. 66). Page numbers equal PDF pages.
- **Public claims:** claim register `C-01`–`C-22`; direct X capture of root status `2001336739877830780` (17 Dec 2025, fine-structure claim), public profile capture, and the 4,199-post Bluesky mirror feed (spanning 2024-09-01 to 2026-12-13). Mirror entries sometimes carry `[OUTDATED]`.
- **Provenance:** Zenodo API/metadata, PDF hashes (MD5 `83816c73a6d4a33c58db719926e247f1`; SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`), citing records, Zenodo/DataCite/OpenAlex counts, Wayback comparison, publisher/source lookups.
- **Independent work:** rendered-page checks, layout cross-checks, algebra/dimensional analysis, SymPy 1.14 checks, Python numerical reproduction, primary-literature checks, and public-claim chronology. Reproduction script: [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py).

### 2.2 Coverage map
- **Equations:** 256/256 parsed and checked; see [`EQUATION_CROSSWALK.md`](EQUATION_CROSSWALK.md). Audits: 09 (1–67), 10 (68–135), 11 (136–198), 12 (199–256); 21 independently rechecks.
- **Sections:** 76/76 section/subsection/appendix rows; see [`SECTION_CROSSWALK.md`](SECTION_CROSSWALK.md).
- **Figures/tables/typography:** audit 13 (FT-01–FT-21); 21 numerically checks Figs. 3 and 6 and Tables 1–2.
- **History/citations:** audits 14 (HIS-01–HIS-14), 15 (CIT2-01–CIT2-11; CIT2-01 withdrawn), 04, 07.
- **Second-pass gaps:** audit 16 (GAP-01–GAP-24).
- **Mirror claims:** audit 17 (MP-01–MP-33), 18 (ME-01–ME-22), 19 (MA-01–MA-25), 20 (INV-01–INV-18); claim register C-01–C-22 and audit 05/06.
- **External X claims not in mirror:** audit 23 (EX-01–EX-07).
- **Provenance/metadata:** audit 24 (PROV-01–PROV-12).
- **Report consistency:** audit 22 (RC-01–RC-15; audit-QA corrections).

### 2.3 Explicit limits and non-claims
- **The full X timeline was NOT read.** X is login-walled; only the root status, profile, public mirrors, FxTwitter captures, and search-indexed snippets were available. X edit history, deleted replies, and the removed equation image were unavailable. No claim in this audit asserts a complete X-timeline review.
- **The Bluesky mirror is a third-party republication** (profile says reposted with permission), not independent corroboration. Audit 20/30 documents 18 non-author rows and 203 footer-date occurrences across 199 rows differing from `createdAt`; mirror `createdAt` is not always original X time. `[OUTDATED]` labels are third-party annotations.
- No peer review, independent replication, author code/data, soliton numerical solution, or peer-reviewed citing work was located. Zenodo download/view counts are reach, not validation.
- No inference is made about private identity, protected traits, location, or mental state. “Korobochka” is a pseudonym; the paper footnote attributes the work to `@cirnosad`.

---

## 3. Methodology and evidence hierarchy

**Evidence labels.** `[OBSERVED]` directly seen or quoted in the PDF/capture; `[DERIVED]` independent algebra, calculation, or logic; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` inaccessible/not confirmed.

**Hierarchy used.**
1. **Rendered PDF pages** for equations, signs, captions, figures (layout text alone drops radicals, Greek letters, and parentheses; e.g., CIT2-01 was a layout-extraction false positive, withdrawn after rendered-page verification).
2. **Direct captures with hashes/URLs** for Zenodo and X root; then the mirror with provenance caveats and footer-date checks.
3. **Independent algebra/numerical computation** (SymPy/mpmath/Python; CODATA 2022) over auditor restatement.
4. **Primary literature/records** over secondary summaries; source-reliability grading is separate from specific-claim credibility.
5. **Audit-QA corrections** (audit 22) applied to report-level counts/wording; these are not artifact findings.

**Classification conventions.** Equation statuses/severities in the crosswalk are the initial classifications from audits 09–12, normalized to a shared key; later confirmations are cross-referenced. Second-wave severities are retained as stated; for the dashboard, ranged labels are conservatively assigned to their higher band (Low–Medium → Medium; High/Medium → High).

---

## 4. Severity dashboard

### 4.1 Equations (256)
| Status | Equations |
|---|---|
| Correct | 170 |
| Qualified | 16 |
| Duplicate | 2 |
| Conditional | 18 |
| Typo | 5 |
| Error | 16 |
| Inherited | 15 |
| Undefined | 3 |
| Contradicted | 10 |
| Fit | 1 |
| **Total** | **256** |

| Equation severity | Rows |
|---|---|
| High | 26 |
| Medium | 20 |
| Low | 37 |
| — | 173 |

**Headline:** 173 equations have no severity assigned; **83 rows carry an issue** (High 26, Medium 20, Low 37), including inherited defects. The consequential algebraic errors are concentrated in Eqs. (100)/(112)/(114)/(168)/(169)/(190), (147) with its chain, (198), (213), and (234); see §6.

### 4.2 Findings — third-wave normalized dashboard
| Band | First-wave (90) | Second-wave new (207) | W3 new (26) | W4 new (24) | W5 new (3) | W6 new (4) | W7 new (1) | Total (355) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Critical | 12 | 4 | 0 | 0 | 0 | 0 | 0 | **16** |
| Major | 42 | 34 | 1 | 1 | 0 | 0 | 0 | **78** |
| Medium | 27 | 90 | 10 | 7 | 1 | 3 | 0 | **138** |
| Minor | 9 | 79 | 15 | 16 | 2 | 1 | 1 | **123** |
| **Total** | **90** | **207** | **26** | **24** | **3** | **4** | **1** | **355** |

**Normalization:** prior `High`→**Major**, prior `Medium`→**Medium**, prior `Low`→**Minor**, `Low–Medium`→**Medium** (unless a Wave-3 report explicitly lowers it), `Medium–High`→**Major** unless explicitly overridden. Full overrides and validation status are in [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) Parts E–F.

**Raw pre-W3 register:** `FULL_ISSUE_REGISTER.md` retains the 90 canonical first-wave rows, 207 second-wave new rows, 26 confirmations/duplicates, and 15 audit-QA RC items. The second-wave pre-W3 conservative severity was 4 Critical / 43 Major / 86 Medium / 74 Minor; W3 corrections lowered several High/Medium findings. Counts are **row counts, not independent unique issues**; overlaps/duplicates are outlined in `REDTEAM_WAVE3_SYNTHESIS.md` §4 and `VALIDATED_ISSUE_REGISTER.md` Part D. The 4 new Critical rows are `16-GAP-01` and `18-ME-01/03/09`; the canonical 12 Critical rows are A-01–A-04, A-39, B-01–B-03, C-01, D-01, E-01, E-02. **No new Critical/Major equation defect was found in W3.** Wave 4 adds **0 Critical**, **1 Major** (`W4-PUB-03`, which supports existing Critical `D-01`), **7 Medium**, and **16 Minor**; `D-07` moved to Medium, giving the 347-row total. Wave 5 adds **0 Critical, 0 Major, 1 Medium, 2 Minor** (`W5-MIR-01`–`03`), giving the 350-row total. The full finding tables are in [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md) §2 and [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) Parts G/I.

---

## 5. Top Critical and High findings

### 5.1 Critical findings
| Finding IDs | Severity | Finding | Location / evidence |
|---|---|---|---|
| A-01 | Critical | No soliton solution; nonlocal nonlinear force unspecified; existence asserted from “realism” (related structural gaps: 16-GAP-02, 16-GAP-06). | p. 89; p. 43; p. 86 n.64; p. 29 n.17 |
| A-02 | Critical | χ≡E0/ω0 defined, not derived; E=χω and p=χk are kinematic ratios; χ=ℏ fitted; one species only. | p. 23 Eq.14; pp. 24–25; p. 26; p. 53; p. 60; p. 71 |
| A-03 / 16-GAP-01 | Critical / Critical | “Most general/unique Lagrangian” fails; dimension-3/4 basis uses wrong field normalization ([ψ]=3/2; single-ψ monomials dimension 7/2); heuristic cutoff; dim-6 params omitted. | pp. 41–52; Eq. (37), (90), (97), (98); 16-GAP-01 |
| A-04 | Critical | “No postulates/no new physics” false; ≥15 assumptions/fitted inputs; p. 89 “just a restructuring”. | pp. 13, 23, 52–53, 60, 65, 71, 88–90 |
| A-39 | Critical | QM not delivered beyond spinless wave equation: no Born rule/measurement, spin-1/2 statistics, multiparticle entanglement; local Lagrangian vs asserted nonlocal Bell correlations. | pp. 4, 15, 56–57, 86, 89–90, 92; 08 A-03 |
| B-01, B-02, B-03 | Critical | Process of elimination non-exhaustive/question-begging; spin used then omitted; Bell/nonlocality evasion. | pp. 9–17, 88–90, 92; 00 F-01/F-02/F-04 |
| C-01 | Critical | Pippard 1953 explicitly doubts London theory; p. 65 cites Pippard as confirming London. | p. 65; DOI 10.1098/rspa.1953.0040; 04 F-01 |
| D-01 | Critical | Public “fine-structure mystery solved” claim contradicted by Appendix C rejection; formula root +1.549% not 1.2%; −3%/+7% range false; 8/e^7 coincidence; no α derivation. | X root 2001336739877830780; p. 97; 05 F1–F3 |
| E-01, E-02 | Critical | “First derivation” contradicted by prior art; electron soliton unconstructed and constrained by no-go/experimental bounds. | pp. 7, 29, 89; 07 L-01/L-03/L-05 |
| 16-GAP-01 | Critical | Operator basis/normalization invalidates the dimension-3/4 uniqueness proof. | Eqs. (33), (37), (88), (90), (97), (98); §10.2–10.3 |
| 18-ME-01, 18-ME-03, 18-ME-09 | Critical | Mirror engineering: WTC “towers vanished / 90,000 t steel pulverized” contradicted; Kuznetsov correction misreported as 150 kt; Pentagon penetration geometry/model assumptions dominate result. | WTC thread 3l43obder3j2f; Pentagon threads 3mvuxz54tr322; 18 ME-01/03/09 |

### 5.2 High / key high-priority findings
| Finding IDs | Severity | Finding | Location / evidence |
|---|---|---|---|
| 16-GAP-02 – 16-GAP-07 | High | No EM derivation of ψ/stress tensor; no positron/antiparticle sector; scalar EFT has no spin-1/2/Fermi–Dirac/Finkelstein–Rubinstein sector; charge quantization not derived; Lorentz covariance/causality/unitarity/energy conditions unproved; Compton phase convention reverses electron current sign. | 16-GAP-02–07; §§4, 8.2, 10.2–10.5, 11.7 |
| 16-GAP-15, 16-GAP-17 | Low–Medium / Medium | Table 1 rows individually disagree with exact Compton prediction (−0.65%, +2.47%, −2.04%); reported scatter is not sample SD (exact 3.9685); Eq. (198) one equation for two unknowns; “fixing g1” circular and yields χ=1.0005446ħ if true R_H used. | p. 85 Table 1; p. 71 Eq. (198); 16-GAP-15/17 |
| 13-FT-01, 13-FT-03, 13-FT-19 | High / High / Medium | §11.3 published unfinished with uncaptioned uncredited meme image; Fig. 3 vertical scale wrong by ~10¹⁸/9.26×10¹⁷ and quantity inconsistent; Table 1 Tl-208 row outside θ=180° single-scatter bound and has no uncertainty. | p. 66; p. 58 Fig. 3; p. 85 Table 1 row 3 |
| 14-HIS-01 | High | False priority claim: Planck did not derive the paper’s electron-soliton formula. | §11.1 p. 60; 14-HIS-01 |
| 14-HIS-03 / 15-CIT2-06 | Medium | Appendix C epigraph attributed to Paul Dirac is actually Richard Feynman (*QED*, 1985, p. 129). | p. 93; sources in 14-HIS-03 and 15-CIT2-06 |
| 17-MP-01 – 17-MP-08 | Major | Mirror physics: Pentagon energy comparison backwards (~8.4×; 2.33 GJ vs 279 MJ); P-700 Mach-1 cap artifact; P-700 payload/launch errors; WTC 150 kt acoustic-dust model unsupported; U-235 gamma partition wrong; Fordow depth ~10× overstated; B61-13 ~360 kt not hardened penetrator; geomagnetic decline annualized ~7× (dipole ~5×). | 17-MP-01–08; audit 28 |
| 18-ME-02, 04, 10–16 | Major | Mirror engineering: WTC gravitational-energy/24-floor argument; sound-wave pulverization mechanism; P-700 exclusion; P-700 facts; no-plane arguments; two-wall addendum; blast scaling r² error; MOP/Fordow/B61-13/MOAB facts; nuclear-sound physics. | 18-ME-02/04/10–16; audit 28 |
| 19-MA-01 – 19-MA-07 | Major / Medium after W3 | Mirror AI/CS: MA-01, 02, 04, 05, 07 **Major**; MA-03 **Medium partial** (unverified interaction; safety cards do not disprove isolated jailbreaks); MA-06 **Medium duplicate** of `17-MP-24`. LLM architecture/detection, AI-cost trend, semiconductor/EUV, P–N junction, and Wiles/Lean history claims corrected. | 19-MA-01–07; audit 29 |
| 20-INV-01, 02, 05, 06 | Major (INV-02/05/06); Medium (INV-01 after W3) | Mirror provenance/timeline: 18 non-author rows and 203 footer-date occurrences across 199 rows; fine-structure chronology/[OUTDATED] ambiguity and missing retraction; Dec 2025 scientific claims (muon/proton radius, sonoluminescence, JWST); AI-chat screenshots used as proof. | 20-INV-01/02/05/06 |
| 23-EX-01, 23-EX-02 | Major | External X claims: “photons do not exist”/E=hf from Lorentz invariance; RSA 2048→4096 and OpenSSL→sntrup761 migration advice. | 23-EX-01/02; audit 29 |
| 24-PROV-01 – 24-PROV-04 | Medium after W3 | Zenodo owner “Deleted user”/no observable maintenance path; no evidence of peer review; downstream Zaiken 18129852 misstates title and result; citation counts index-dependent and version-pair-inflated (Zenodo broker 0; DataCite 4 = two Zaiken version pairs; OpenAlex 2; no peer-reviewed citation). | 24-PROV-01–04; audit 30 |

### 5.3 Key results of mirror, external, and provenance audits
- **17 (mirror physics/science):** 33 findings (8 Major after W3) across nuclear/ordnance physics, WTC/Pentagon energetics, geomagnetism, plasma/cosmology, history of physics, and miscellaneous technical claims. The strongest are direct arithmetic/factual contradictions (`MP-01` Pentagon energy backwards ~8.4×; `MP-02` imposed Mach-1 cap; `MP-04` WTC 150 kt acoustic-dust model; `MP-06` Fordow depth ~10×; `MP-08` geomagnetic decline annualized ~7×).
- **18 (mirror engineering):** 22 findings (3 Critical, 9 Major after W3) on WTC, Pentagon, missiles, and nuclear ordnance. The mirror’s own numbers/sources contradict the conclusions (`ME-01/03/09`); corrected Kuznetsov result 6 Mt was not propagated while “150 kt” remains; Pentagon area/geometry assumption dominates the 279 MJ result.
- **19 (mirror AI/CS):** 25 findings (5 Major after W3, plus 1 Medium partial and 1 Medium duplicate) on LLMs, scaling, semiconductors, P–N junctions, software/AI history. Major items are `MA-01`, `02`, `04`, `05`, `07`; `MA-03` is Medium partial and `MA-06` is a duplicate of `17-MP-24`.
- **20 (mirror inventory/timeline):** 18 findings (W3-normalized: 3 Major + 11 Medium + 4 Minor). `INV-01` documents 18 non-author rows and 203 footer-date occurrences across 199 rows (Medium after W3); `INV-02` documents fine-structure chronology/`[OUTDATED]` ambiguity; `INV-05/06` document Dec 2025 scientific claims and AI-chat screenshots used as proof.
- **23 (external X claims not in mirror):** 7 findings (2 Major, 3 Medium, 2 Minor after W3). `EX-01` (“photons do not exist”; E=hf from Lorentz invariance) and `EX-02` (RSA 2048→4096 / OpenSSL→sntrup761 migration advice) are the material Major items; `EX-03` is partial Medium (CIRG real/independent; post’s inference wrong). Coverage is limited to public captures/indexes; **no full X-timeline read**.
- **24 (provenance/metadata):** W3-normalized: no Critical/Major; 7 Medium + 5 Minor. `PROV-01` owner account “Deleted user”/no observable maintenance path; `PROV-02` no evidence of peer review; `PROV-03` downstream Zaiken 18129852 misstates title and result; `PROV-04` citation counts index-dependent/version-pair-inflated (Zenodo broker 0; DataCite 4 = two Zaiken version pairs; OpenAlex 2; no peer-reviewed citation). Medium: no license, no code/data, peer-review absence; Minor: metadata/encoding; `PROV-11` duplicate of `INV-02`/05-F8; `PROV-12` audit limitation. `PROV-11`/stats: 20,545 views / 15,091 downloads are reach, not validation.

---

### 5.4 Wave-4 final validation findings (24 new IDs)

| Finding IDs | Severity | Finding | Location / evidence |
|---|---|---|---|
| `W4-PUB-03` | **Major** | “Two parameters” hides Eq. (254)'s four parameters (β, γ, κ, δ) and the fitted γ=2; γ=1 gives 24.69%, γ=2 gives 98.76% (factor-4 fit), then p. 97 rejects the model. Strengthens Critical `D-01`; not a separate artifact defect. | X root `2001336739877830780`; mirror `3mai4ryepl62o`; Eq. (254) pp. 96–97 |
| `W4-MIR-01`, `-02`, `-03` | **Medium** | Vaccine 19-nt/patent/LNP-sperm claims; A1/A2 β-casein/BCM7 health claims; “confirmed by DIA and CIA” retrocausality/precognition. | Mirror `3m5x22yqivs2d`, `3lkfo3gwl3222`, `3lrcav26u6c2w`; audits 34 |
| `W4-PUB-01`, `-02`, `-04`, `-06` | **Medium** | 17 Dec morning thread/pre-commitment omitted; “scale free… proven” unsupported; 19 Dec radius-ratio inversion; “without ansatz or postulates” contradicted. | Audits 37 §6 |
| `W4-PAPER-01`–`-07` | **Minor** | Rydberg anachronism; 1D mode formula for 3D cube; Compton 1923 misattribution for >511 keV; V-cancellation error; unsourced Dirac quote; missing primary refs; linear-independence gap. | Audits 33 §2 |
| `W4-MIR-04`–`-07` | **Minor** | Smartphone 50 dB/220 m uncalibrated; Mars periods ~30% off; Darwin/mutation/epigenetics errors; microchimerism misstated. | Audits 34 §2 |
| `W4-NUM-01` | **Minor** | Coulomb-law precision printed as 10¹⁶ instead of 10⁻¹⁶. | Audit 35 §6 (p. 61) |
| `W4-PUB-05`, `-07`, `-11`, `-16` | **Minor** | 1970 vs 1971 ref [82]; superfluid circulation imprecision; textbook-censorship generalization; removed-image linearity claim unverified. | Audits 37 §6 |

---

### 5.5 Wave-5 deep audit findings

| Finding IDs | Severity | Finding | Location / evidence |
|---|---|---|---|
| `W5-MIR-01` | **Medium** | 2024 vaccine thread: mRNA “entered the nucleus,” “deadly spike proteins” in neurons, IgG4-RD/“cytokinopathy”/organ rejection, and “30% saline” unsupported. | Mirror `3l37ihpojxz2q`–`3l37ihqxfx22o` (2024-09-02); audit 40 |
| `W5-MIR-02` | **Minor** | Lactation anatomy: “20 alveolus” conflates 15–20 lobes with alveoli. | Mirror `3l5d5dfifzb2l` (2024-09-29); audit 40 |
| `W5-MIR-03` | **Minor** | “US had no more nuclear bombs after Nagasaki” false; a third bomb was being prepared. | Mirror `3l37jxj72ab2i` (2024-09-03); audit 40 |

Deep equation checks (`checks/verify_wave5_deep.py`) confirmed the existing sign/dimension/coupling findings and found no new equation/model defect; X captures and primary-document checks are in audit 38.

### 5.6 Wave-6 exhaustive residual audit findings

| Finding IDs | Severity | Finding | Location / evidence |
|---|---|---|---|
| `W6-MIR-01` | **Medium** | SIDS attributed to vaccines using an ecological correlation and unsupported clinical claims. | Mirror `3mts6w3njbs2q` etc.; audit 41 |
| `W6-MIR-02` | **Medium** | Haplogroup X distribution used to infer Bronze Age Phoenician settlement in Britain/North America; conflates X2a/X2b and ancient migration timing. | Mirror `3l5dkqhcg2v2x`, `3l5dkqiuqjy2l`; audit 41 |
| `W6-MIR-03` | **Medium** | “Survive a nuclear bombing unscathed” and “don't worry about radiation” are unsafe, false advice. | Mirror `3l6by7i5kwy2n`, `3l6byb3a7uo2n`; audit 41 |
| `W6-MIR-04` | **Minor** | “Science cannot explain how planes work” repeats the common lift myth. | Mirror `3lyqergwrqc2m`, `3lyqewisugk2m`; audit 41 |

Media OCR and citation identities are in audit 42; no new equation/model defect was found.

### 5.7 Wave-7 residual-gap finding

| Finding ID | Severity | Finding | Location / evidence |
|---|---|---|---|
| `W7-OP-01` | **Minor** | Under the paper's own [A]=[ψ]=1 convention, \((A_\mu A^\mu)^2\psi^*\psi\) is a mixed Lorentz-scalar, θ-neutral dimension-6 term with no gradient, contradicting the claim that every surviving dimension-6 term contains a gradient. The “7 monomials / 4 terms / 3 parameters” count is unreproducible without an operator list/selection rules. | p. 51; audit 43 §2 |

Residual access-limited items are listed in [`OPEN_GAPS.md`](OPEN_GAPS.md). Eq. (80)'s Wheeler–Feynman prefactor was checked and found consistent with the standard symmetric direct-action normalization; distributional caveats remain.

---

## 6. Equation synthesis

**Coverage:** 256/256 equations present exactly once; W3-normalized status tally — Correct 170, Qualified 16, Duplicate 2, Conditional 18, Typo 5, Error 16, Inherited 15, Undefined 3, Contradicted 10, Fit 1; severity tally — High 26, Medium 20, Low 37, — 173. See [`EQUATION_CROSSWALK.md`](EQUATION_CROSSWALK.md) and audits 25/21 for all rows. Eq. (173) is a Major defect (dropped positive term; A-30), Eq. (102) is a Minor typo, and the audit-10 claim that Eq. (104) omits \(1/\mu_0\) is a W3 false positive.

**Load-bearing defects (all independently rechecked):**
1. **Eq. (147)** prints `−(ω0 − g1φ/2)²`; correct expansion is `−(ω0 + g1φ/2)²`. The sign error propagates through (148), (150)–(156), (159), (195)–(197), flipping the potential relative to the paper’s own KG/charge convention. Confirmed by `02 F-03`, `11-EQ-04`, `21-SYM-01`.
2. **Eq. (234)** drops `2π`: printed `χ/(mc)` is the reduced Compton wavelength; correct is `2πχ/(mc) = h/(mc)`. Eq. (233) and Eq. (238) use the correct relation. Confirmed by `03 F-02`, `21-SYM-02`.
3. **Eqs. (100)/(112)/(114)/(168)/(169)/(190):** wrong sign of the covariant `A²` term and compensating Noether-current sign; the two errors cancel in the `g2 = g1²/4` condition of (115) but the `g3` term changes sign and the derivation is not sign-consistent. Confirmed by `02 F-02/F-07`, `11-EQ-05`, `21-SYM-03`.
4. **Eq. (198):** evaluates to `R∞ = 1.097373…×10⁷ m⁻¹`, not `R_H`; reduced mass omitted. It is one equation for two unknowns; fixing `g1=2e/ħ` yields `χ=1.0005446ħ` if the true `R_H` is used (`03 F-08`, `11-EQ-06`, `16-GAP-17`, `21-SYM-11`).
5. **Eqs. (213)/(214)/(216)/(217):** `S^μ` lacks `1/c` in its time component; `12-EQ-01`, `16-GAP-14`, `21-SYM-15`.
6. **Eq. (9)/(247):** `E=(√mc)·(√mc)` gives `mc`, not `mc²` as typeset; intended `(√m c)²`. `21-SYM-04`, `03 F-12`.
7. **Eq. (10)/(13):** uses linear Maxwell stress/Poynting formulas although the theory requires nonlinear/nonlocal EM; Poynting source term dropped. `A-07`, `01 F-05`.
8. **Eq. (23) vs (51):** local rest-frame `k^μ=(ω0/c,0,ky,kz)` is incompatible with `ω²=c²k²+ω0²` unless transverse components vanish; local and aggregate wavevectors conflated. `A-08`, `01 F-06`, `21-SYM-05`.
9. **Eq. (33)/(37):** charge density proportional to `T00` conflicts with exact Coulomb flux at `λ̄C`; wavefunction/phase are ansatz rather than derived. `A-05/A-06`, `01 F-02/F-04`.
10. **Eqs. (162), (185), (223), (235):** frequency/wavelength Wien-peak conflation (`11-EQ-02`); `z/x` boundary typo (`11-EQ-08`, `21-SYM-16`); product-to-sum missing `1/2` and `ζ` (`12-EQ-05`, `21-SYM-15`); nonexistent pole at `ω0` (`12-EQ-07`, `16-GAP-16`). Minor: Eq. (102) duplicate `F` (`21-SYM-08`), Eq. (136) `E` vs `E0` (`21-SYM-17`), Eq. (139) `+∇` (`11-EQ-01`, `21-SYM-18`), Eq. (229) pointer (`12-EQ-08`).
11. **Appendix C Eqs. (239)–(256):** thin-shell/loop algebra is standard and conditional; toy ring (254)–(256) is a fit (`γ=2`) the paper itself rejects on p. 97; for physical `γ=1/(2π)`, Eq. (256) has no real solution. `A-38`, `B-17`, `03 F-10`, `05 F1–F3`, `16-GAP-17`, `21-SYM-21`.

**Confirmations:** 11-EQ-04–08 and 19 of 21 SYM findings confirm first-wave defects or duplicate other second-wave IDs; they are listed in FULL register Part 3. Two unique minor 21-SYM findings: Eq. (102) (`21-SYM-08`) and Eq. (136) (`21-SYM-17`). Eq. (102) row in audit 10 was marked “Correct”; the 21-SYM-08 typo qualifies that initial classification.

---

## 7. Table and figure synthesis

**Inventory:** 8 numbered figures (pp. 19, 28, 58, 63, 68, 68, 73, 79), 2 tables (both p. 85), plus an unnumbered/uncaptioned meme image in §11.3 (p. 66). Third-party images lack credit/licence (`13-FT-02`). PDF is 104 pages; TOC/bookmarks omit appendices, epilogue, references, and Appendix C subheadings (`13-FT-13`); PDF metadata/archival defects (`13-FT-14`; `24 PROV-10`).

| Item | Key defect / evidence | Finding IDs |
|---|---|---|
| §11.3 image and placeholder | Published unfinished: “[To be completed … next year]”; meme image with speech balloon; no caption/number/credit. | 13-FT-01; A-36; 03 F-07 |
| Figure 3 (p. 58) | Vertical scale/units wrong by ~10¹⁸ (`21-SYM-12`: ~9.26×10¹⁷); plotted quantity inconsistent with “spectral radiance” text; curve shapes/T⁵ peak ratios qualitatively Planckian. | 13-FT-03; 03 F-12; 21-SYM-12 |
| Figure 6 (p. 68) | Tick “wavelengths” are a disguised wavenumber scale: 384, 428, 484, 557, 656 nm; 428 and 557 nm are not Balmer lines; 484 nm misplaced; caption wording wrong. | 13-FT-06; 03 F-08; 21-SYM-13 |
| Figure 4 / Figure 5 | Fig. 4 low-res Dutch scan with unlabelled axes/no source; Fig. 5 no wavelength axis/range/provenance (likely NOAO/Kitt Peak, unverified). | 13-FT-04; 13-FT-05 |
| Figure 1 / 7 | Uncredited third-party images; Fig. 7 caption overstates centre panel; caption/credit issues. | 13-FT-02; 13-FT-07; 13-FT-08 |
| Figure 2 / 8 | Diagram conventions/worldtube identification; unlabelled elements/terminology. | 13-FT-09; 13-FT-10; 16-GAP-10 |
| Table 1 (p. 85) | Three selected rows (two Cs-137 from student lab report [71], one Tl-208 from Knoll textbook [72]). Derived f0: 122.146, 128.245, 120.796 EHz; mean 123.729; sample SD 3.9685 (paper 3.9); rows miss exact Compton prediction by −0.65%, +2.47%, −2.04%; angle errors ±10.7/±6.5 EHz not propagated; **Tl-208 row θ=180° violates single-scatter bound** and has no uncertainty. | 13-FT-11; 13-FT-19; 03 F-04; 08 A-10; 16-GAP-15; 21-SYM-14 |
| Table 2 (p. 85) | f0=123.559 EHz is m_e c²/h; computed from m_e and ħ, contradicting “independent of ℏ/mass”; no formula/source reference; no callout. | 13-FT-12; 03 F-03; 21-SYM-14 |
| Typography/cross-refs/notes | Spelling/grammar, ambiguous cross-references, footnote anchor mismatches, float/blank pages, boxed-display defects; reference formatting. | 13-FT-15–18; 13-FT-20/21 |

**Verdict:** figures/tables do not add independent validation. The most serious are FT-01 (published unfinished section), FT-03 (factor 10¹⁸ axis), FT-19 (kinematic-bound violation), and the Table 1/2 provenance and uncertainty failures.

---

## 8. Citation and literature synthesis

**Reference audit.** All **82** references are cited in the body; no orphan entries. Classification (rechecked in `audits/27`): **67 bibliographically sound**, **11 minor defects** (including `[7]` Bohm, real but year corrected 1955→1951), **2 material mismatches**, **2 no-matching-record entries**. Claim-level coverage is **82/82** after audit 15 adds 14 references.

**Load-bearing citation contradictions/overstatements:**
- `[52]` Pippard 1953 explicitly “throws doubt on the phenomenological theory of F. and H. London,” while p. 65 cites `[49–52]` as confirming London (`04 F-01`, `C-01`). Pippard 1950 is field-dependent; `[49]` Shoenberg has the wrong title.
- `[64]` Soffer–Weinstein is a nonlinear KG resonance/radiation-damping/metastability paper, not “indefinite Rabi oscillations” (`C-02`, `04 F-02`).
- `[47]` Planck 1901 already uses `Energieelemente` and `h`; “quanta came later because of Einstein” distorts the actual step (light/field quantization) (`C-04`, `04 F-03`).
- `[33]` Huntemann gives ~`1.6×10⁻¹⁶/yr` on `m_p/m_e`, not `10⁻¹⁸` electron-mass stability; Borexino `[32]` is channel-specific (`C-05`).
- `[77]` Khrennikov *Found. Phys.* 40:532–563 has no matching record; `[21]` Wüthrich SEP entry does not exist (actual: Myrvold) (`C-03`).
- `[38]` Peacock thesis misapplied: it argues no-signalling proofs are circular, not that collapse discussions inevitably contradict (`15-CIT2-02`).
- `[71]` Campion data reproduce (Cs-137 90°/120°) but it is an undergraduate lab report; 120° datum ≈3.7σ from Klein–Nishina (`15-CIT2-04`).
- `[76]` Marshall & Santos content remains inaccessible/unverified (`15-CIT2-05`).
- `[7]` Bohm year wrong (1955 vs 1951); “circular” is interpretive (`15-CIT2-03`).
- p. 93 epigraph attributed to **Dirac** is actually **Feynman** (*QED*, 1985, p. 129) (`14-HIS-03`, `15-CIT2-06`).
- p. 70 Schrödinger anecdotes are secondhand and uncited (`15-CIT2-07`); p. 9 Stern–Gerlach is used anachronistically for electron spin (`15-CIT2-08`); missing primary sources include Parson, Ehrenfest, Bloch, Rechenberg, Casimir, Millikan, Bohr (`15-CIT2-10`).

**Withdrawn/qualified.** `15-CIT2-01` is **withdrawn**: rendered p. 15 prints `2√(1+α/π)≈2.00232` (conventional `g`); the claimed formula error was a `pdftotext` artifact. `15-CIT2-11` is a carried malformed citation `[28, α29]`.

**Prior art/no-go (`07`).** Madelung (1927), Bohm (1952), Nelson (1966), Wallstrom (1994), de Broglie’s double solution, Drezet (2022/2023), Gomila (2025), Khrennikov PCSFT; Derrick/Hobart/Coleman no-go results for simple local static solitons; experimental electron-size/precision-QED bounds; QED renormalization is a successful EFT. The paper itself says “just a restructuring” (p. 89) and its ref. [37] already derives de Broglie.

---

## 9. Public-claim synthesis (X / Bluesky mirror / external X)

**Fine-structure claim chain.** 17 Dec 2025 X root: “History is made: Fine structure mystery solved? … −3% to 7%”; mirror C-02 (21 Dec): implicit equation `1 = 8π α(ln(8/α) − 1.615)` “within 1.2%”; C-03: sensitivity “−3% to +7%” for `α_core 1.5–2`; C-06: “may have to revise … 2π factor”; C-07: “two really stupid errors”; C-09: `8/e^7` “accurate to 0.03%” / “admit defeat”; C-21/C-22 admit `R/a=1/α` insertion and unexplained 7. The paper's Appendix C p. 97 **rejects the toy ring model as physically impossible**; X root remains live/edited with an `UPDATE:` but no pinned erratum.

**Numerical verification.**
- Root of `1 = 8π α(ln(8/α) − 1.615)`: `α = 0.007410396143875`, `1/α = 134.945552246` → **+1.5491% vs CODATA α**, not 1.2%.
- `α_core 1.5→2.0`: root errors **−1.048% to +11.480%**, not −3%/+7%.
- Eq. (254) at CODATA α: mass ratio **98.7565%** (paper 98.75%); paper rejects `γ=2`.
- `8/e^7 = 0.0072950557244`: **−0.031475%** vs α (2.30 ppm absolute), not in paper; 7 unexplained.
- Eq. (256) with geometric `γ=1/(2π)`: Lambert-W argument ≈−3.95 outside `[-1/e,0)`, **no real α solution**.
- Table 1 mean 123.729 EHz; sample SD 3.9685; paper 123.7±3.9; “independent of ℏ” contradicted because Table 1 MeV→EHz uses `h` and Table 2 uses `m_e,ħ`.

**Wave-4 public-claim additions.** The 17 Dec morning `[OUTDATED]` thread and 10:02:34 pre-commitment are part of the fine-structure record (X `2001235361352327336`, `2001235567531766130`); the 19 Dec 6:10/6:26 threads yield `8/e^7` and invert the α radius ratio; the root's “two parameters” hides Eq. (254)'s four parameters and fitted γ=2 (γ=1 → 24.69%, γ=2 → 98.76%, factor 4). Public claim register recheck: C-01–C-22 → 17 Validated, 5 Partially validated; 9 new uncovered-claim findings (`W4-PUB-01`–`16`: 1 Major, 4 Medium, 4 Minor). `W4-PUB-08/09/10/12/14` are duplicates; `-13/15` are validated qualifications.

**Other public claims.** “All QM falls out” / “derived KG/Dirac from aether-like mesh” / “proven pedagogy” contradict the paper's own scope (spin, Dirac, gravity, measurement omitted; pp. 5, 15, 86, 89–90). “Zero new physics” is false as stated. “LLM agreement” (“10 different instances,” “all LLMs agree”) is not validation; later posts admit errors and pre-label disagreement as “QED bias.” “Photon non-existence” is asserted against the empirical record (Appendix A error; `23-EX-01`).

**Retraction/chronology.** `20-INV-01/02` show mirror provenance and date mismatches (18 non-author rows; 203 footer-date occurrences across 199 rows); `C-01`/mirror dates require footer checks (original dates now recorded in `sources/cirnosad-claims.md`). `23-EX-01/02` document technical X claims absent from the mirror. **The full X timeline was not read**; external coverage is limited to captures/search indexes.

**Mirror claim caveat.** `17`, `18`, `19`, `20` audit **third-party mirrored public claims**, not independent corroboration of the paper. The mirror `[OUTDATED]` labels are third-party; attribution and original dates require the footer/DID checks in `20-INV-01`.

---

## 10. Provenance and metadata synthesis

- **Record:** Zenodo 18109461, working paper, 31 Dec 2025; one version; no updates/errata; record requests disabled. Owner profile is “Deleted user” (`24-PROV-01`); no author maintenance path; pseudonymous creator, no affiliation/ORCID/email (`PROV-06`).
- **Peer review:** none located; workshop type “Working paper”; “private peer reviewers” unnamed/untraceable; Zenodo broker citations 0 (`PROV-02`).
- **Downstream citation:** Zaiken, Zenodo 18129852 (2 Jan 2026) misstates both title and result, calling it an exact analytic derivation of α from first principles; target p. 97 rejects the ring model (`PROV-03`; `D-08`; `sources/zenodo-18129852-citation.md`).
- **Citation metrics:** Zenodo broker 0; DataCite 4 (all Zaiken Hopfion version/parent DOIs); two record IDs return 410; OpenAlex 2; no peer-reviewed citation (`PROV-04`).
- **Metadata/licensing:** no license/rights (`PROV-05`); only `draft.pdf`; no code/data/supplement (`PROV-07`); no post-publication versioning/errata (`PROV-08`); metadata encoding/type/affiliation issues (`PROV-09`); PDF not self-identifying, no Info/XMP, generic filename, `qpdf` duplicate `/Group` warning (`PROV-10`).
- **Promotion:** X root 17 Dec 2025 (48,285 views at capture); 31 Dec announcement (341,221 views); record stats 20,545 views / 15,091 downloads at capture — reach is not validation (`PROV-11`). Pakistan Defence Forum attachment unverifiable (Cloudflare 403; no Wayback capture) (`PROV-12`).
- **Second-wave confirmations/qualifications:** citation counts and report QA corrections in `22-RC-01–15`; `RC-01` fixes the audit-08 guardrail on Eq. (234); claim range is C-01–C-22; `RC-15` corresponds to canonical rows A-39/A-40 now present.

---

## 11. Deduplicated note — mirror physics (MP) vs mirror engineering (ME)

Audit 17 (`MP-01`–`MP-33`) is a broad physics/science fact-check of the mirror; audit 18 (`ME-01`–`ME-22`) is a deeper engineering/ordnance/WTC/Pentagon audit. Several topics overlap. **Both ID sets are retained** in the register for traceability, but they should not be summed as independent discoveries of the same issue. Overlap map:

| Topic | 17-MP IDs | 18-ME IDs | Relationship |
|---|---|---|---|
| WTC dust/pulverization | MP-04 (150 kt acoustic dust model) | ME-01–ME-07 (premise, gravitational energy, Kuznetsov 6 Mt, sound wave, 80 µm, Le–Bažant, mass inputs) | MP-04 checks the energy/dust model; ME-01–07 are the deeper engineering audit. |
| Pentagon / P-700 | MP-01, MP-02, MP-03 | ME-09–ME-13 | MP checks kinetic energy/payload/launch facts; ME checks penetration geometry, ASCE/NIST, P-700 exclusion, no-plane, two-wall addendum. |
| MOP / Fordow / B61-13 / MOAB | MP-06, MP-07, MP-09 | ME-15 | MP broad physics/factual checks; ME consolidated ordnance audit. |
| Nuclear weapons / blast | MP-05, MP-09, MP-12, MP-13, MP-14, MP-15 | ME-14, ME-17, ME-19, ME-20, ME-21 | Overlapping ordnance facts/yields/scaling; different report scopes. |
| Nuclear-sound thread | MP-10 | ME-16 | Same thread; MP high-level checks, ME detailed physics. |
| EMP / DU / misc | MP-25, MP-30 | ME-18, ME-22 | Overlapping claims. |
| P–N junction | MP-24 | (19-MA-06) | Cross-report overlap with AI/CS audit. |

For the combined dashboard, the canonical first-wave and new second-wave counts are **ID counts**, not deduplicated unique-issue counts. The analytic conclusions that matter most (WTC/Pentagon/nuclear claims are contradicted by the mirror’s own numbers and primary sources) are consistent between 17 and 18.

---

## 12. Residual uncertainty and unverified items

- **X access:** full X timeline is login-walled; only root/profile captures, mirrors, and indexed snippets were available. X edit history, deleted replies, and the removed equation image were not retrieved. **No full X timeline read.**
- **Mirror dates/attribution:** 4,199 rows contain 18 non-author rows and 203 footer-date occurrences across 199 rows differing from `createdAt`; original times for footerless bulk posts are `[UNVERIFIED]`. Some mirror claims may have been edited/removed on X; `[OUTDATED]` markers are third-party.
- **Citations:** `[76]` Marshall & Santos content remains inaccessible; `[71]` Campion data rows remain unverified after a direct-fetch timeout; some historical/philosophical sources are secondhand; Figure 4 is now identified as Onnes Comm. Leiden 124c (1911) and Figure 5 as the NOIRLab/NSO Kitt Peak FTS image. Tracked in [`OPEN_GAPS.md`](OPEN_GAPS.md).
- **Paper inputs:** no soliton solution, no nonlocal kernel action/prescription, no author code/data/raw Figure 3 or Table 1 data; dimension-6 enumeration remains unpublished and its claimed 7/4/3 count is unreproducible (`W7-OP-01`); the future viability of a nonlocal completion is uncertain (the Buoninfante et al. nonlocal loophole is an open literature question). See [`OPEN_GAPS.md`](OPEN_GAPS.md).
- **Audit-QA:** `22-RC-01–15` are audit report corrections; the master register now carries A-39/A-40 and C-01–C-22, but line-number references in older reports may shift.
- **No intent/person-level findings:** pseudonymity alone is not misconduct; no bot-network/plagiarism finding was established within reviewed scope (`D-10` is a bounded no-finding).

---

## 13. Correction priorities (if the author revisits the work)

1. **Retract/correct the public fine-structure claim and pin it to the X root.** State that Appendix C rejects the toy ring model; the public root is +1.549% off CODATA, not 1.2%; the −3%/+7% range is false; `8/e^7` is a coincidence. Attach an erratum to Zenodo 18109461 and clearly mark the mirror `[OUTDATED]` posts.
2. **Withdraw “derived QM/Planck/χ=ℏ/no postulates/unique Lagrangian” claims.** Restate the work as a conditional spinless reconstruction with an explicit list of assumptions and fitted inputs (≥15 identified in `A-04`/`00 F-03`).
3. **Fix the algebra before any further claim:** Eq. (147) sign; Eq. (234) `2π`; Eqs. (100)/(112)/(114)/(168)/(169)/(190) signs and Noether current; Eq. (198) `R_H`/reduced mass; Eq. (213) `1/c`; Eq. (223) `1/2`/`ζ`; Eq. (10)/(13) nonlinear stress/Poynting; Eq. (23)/(51) local vs aggregate `k^μ`; Eq. (33)/(37) charge-density/wavefunction derivation; Eq. (162) Wien peak; Eq. (235) pole claim; Eq. (9)/(247) typo.
4. **Redo §10.3 in a canonical field normalization** (`φ=√κ ψ`, `[φ]=1`) and publish the complete operator list through dimension 6; otherwise withdraw the uniqueness/“most general” claim (`16-GAP-01`).
5. **Address the conceptual gaps or drop the corresponding claims:** derive ψ/stress tensor from EM (`GAP-02`); add antiparticle/positron sector (`GAP-03`); supply spin-1/2/Fermi–Dirac/Finkelstein–Rubinstein (`GAP-04`); derive charge quantization (`GAP-05`); prove Lorentz covariance/causality/unitarity/energy conditions (`GAP-06`); fix the Compton phase convention (`GAP-07`); supply Born-rule/measurement or drop “QM emerges” (`GAP-08`, `A-39`).
6. **Correct the citation/history record:** Pippard vs London; Soffer–Weinstein; Planck 1901; Huntemann factor; Khrennikov/Myrvold records; Feynman/Dirac epigraph; Bohm 1951; Peacock scope; Campion caveat; add missing primary sources; fix the “Planck derived the soliton formula” claim (`14-HIS-01`).
7. **Fix the artifact:** complete or remove §11.3 and the meme image (`13-FT-01`); correct Figure 3 scale/quantity (`13-FT-03`), Figure 6 labels (`13-FT-06`), Table 1 Tl-208 row and uncertainty (`13-FT-19`, `16-GAP-15`), Table 2 `ℏ`/mass dependence (`03 F-03`); credit/licence third-party figures; correct TOC/bookmarks and PDF metadata (`13-FT-13/14`, `24-PROV-10`).
8. **Open the evidence:** deposit code/data/raw Figure 3 and Table 1 values, provide an author maintenance/contact path and license, version/errata the record, and submit to independent peer review. Correct the downstream Zaiken record misstatement (`24-PROV-03`).

---

## 14. Document map (all reports, registers, and sources)

**Registers and synthesis**
- [`README.md`](README.md)
- [`RED_TEAM_AUDIT.md`](RED_TEAM_AUDIT.md) — canonical first-wave register
- [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md)
- [`EQUATION_CROSSWALK.md`](EQUATION_CROSSWALK.md)
- [`SECTION_CROSSWALK.md`](SECTION_CROSSWALK.md)
- [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md)
- [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md) — C-01–C-22
- [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py)
- [`checks/verify_wave5_deep.py`](checks/verify_wave5_deep.py)
- [`checks/verify_wave7_gaps.py`](checks/verify_wave7_gaps.py)
- [`checks/verify_wave9_sources.py`](checks/verify_wave9_sources.py)

**Detailed reports (first wave 00–08; second wave 09–24)**
- [00](audits/00-foundations-ontology.md)
- [01](audits/01-kinematics-wavefunction.md)
- [02](audits/02-lagrangian-qm.md)
- [03](audits/03-experimental-claims.md)
- [04](audits/04-citation-integrity.md)
- [05](audits/05-cirnosad-technical-claims.md)
- [06](audits/06-red-team-cogsec.md)
- [07](audits/07-literature-replication.md)
- [08](audits/08-adversarial-narrative.md)
- [09](audits/09-equations-001-067.md)
- [10](audits/10-equations-068-135.md)
- [11](audits/11-equations-136-198.md)
- [12](audits/12-equations-199-299.md)
- [13](audits/13-figures-tables-typography.md)
- [14](audits/14-history-factual-claims.md)
- [15](audits/15-citation-gap-audit.md)
- [16](audits/16-second-pass-gap-hunter.md)
- [17](audits/17-mirror-physics-claims.md)
- [18](audits/18-mirror-engineering-claims.md)
- [19](audits/19-mirror-ai-cs-claims.md)
- [20](audits/20-mirror-inventory-timeline.md)
- [21](audits/21-symbolic-numerical-verification.md)
- [22](audits/22-report-consistency-audit.md)
- [23](audits/23-external-x-claims.md)
- [24](audits/24-provenance-metadata.md)

**Third-wave validation reports (25–30)**
- [25](audits/25-redteam-math-validation.md) · [26](audits/26-redteam-foundations-validation.md) · [27](audits/27-redteam-experimental-citation-validation.md) · [28](audits/28-redteam-mirror-validation.md) · [29](audits/29-redteam-aics-external-validation.md) · [30](audits/30-redteam-provenance-validation.md)

**Fourth-wave final validation reports (31–35, 37; no audit 36)**
- [31](audits/31-final-critical-validation.md) · [32](audits/32-final-major-validation.md) · [33](audits/33-final-paper-gap-hunt.md) · [34](audits/34-final-mirror-gap-hunt.md) · [35](audits/35-final-numeric-validation.md) · [37](audits/37-final-public-claim-audit.md)

**Fifth-wave deep audit reports (38–40)**
- [38](audits/38-wave5-provenance-and-primary-source-audit.md) · [39](audits/39-wave5-deep-equation-and-model-audit.md) · [40](audits/40-wave5-residual-mirror-and-history-audit.md)

**Sixth-wave exhaustive residual audit reports (41–42)**
- [41](audits/41-wave6-exhaustive-mirror-review.md) · [42](audits/42-wave6-media-and-citation-crosscheck.md)

**Seventh-wave residual-gap audit report (43)**
- [43](audits/43-wave7-residual-gaps-and-operator-basis.md)

**Eighth-wave source-closure report (44)**
- [44](audits/44-wave8-source-closure-and-inner-consistency.md)

**Ninth-wave source-closure and claim-completeness report (45)**
- [45](audits/45-wave9-source-closure-and-claim-completeness.md)

**Key source captures**
- [`sources/zenodo-18109461-draft.pdf`](sources/zenodo-18109461-draft.pdf)
- [`sources/zenodo-18109461-layout.txt`](sources/zenodo-18109461-layout.txt)
- [`sources/zenodo-18109461-metadata.json`](sources/zenodo-18109461-metadata.json)
- [`sources/x-2001336739877830780-fxtwitter.json`](sources/x-2001336739877830780-fxtwitter.json)
- [`sources/x-cirnosad-profile-fxtwitter.json`](sources/x-cirnosad-profile-fxtwitter.json)
- [`sources/cirnosad-bsky-posts.jsonl`](sources/cirnosad-bsky-posts.jsonl)
- [`sources/zenodo-18129852-citation.md`](sources/zenodo-18129852-citation.md)
- [`sources/x-root-video-note.md`](sources/x-root-video-note.md)
- [`sources/wave9-source-notes.md`](sources/wave9-source-notes.md)

---

*End of comprehensive audit. Overall verdict: **NO-GO** for established derivation, electron-soliton, or fine-structure claims; **GO-WITH-CONDITIONS** only for critical study with the caveats pinned above.*
