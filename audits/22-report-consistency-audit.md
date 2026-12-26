# 22 — Second-Wave Report Consistency Audit

**Artifact audited:** first-wave audit outputs for Korobochka, *Relativistic Soliton Mechanics* (Zenodo record 18109461; DOI `10.5281/zenodo.18109461`; 104 pp., 31 Dec 2025): `audits/00`–`08`, `RED_TEAM_AUDIT.md`, `README.md`, and `sources/cirnosad-claims.md`.

**Audit date:** 2026-12-24.
**Scope:** Factual accuracy, cross-report consistency, quotation/page/equation fidelity, arithmetic, citation integrity of the audits, link/table integrity, and completeness of the master `RED_TEAM_AUDIT.md` register. No changes were made outside this file.

**Snapshot note:** `audits/06-red-team-cogsec.md` changed during this audit pass (18:20 local). Early-snapshot defects (`open licence`; `150 references` inside the adversarial-narrative quotation) are no longer present in the current file and are not counted below; the remaining `150+ references` in its P-R1 row is. Findings below refer to the current files unless a line is explicitly historic.

**Evidence labels:** `[OBSERVED]` directly checked against the PDF, layout text, public captures, or an external record; `[DERIVED]` independent calculation; `[INFERENCE]` judgment; `[UNVERIFIED]` not independently accessible.

---

## 1. Bottom line

The first-wave audit is **substantively sound and did not need a verdict reversal**. Every high-severity or critical finding sampled or re-read was anchored in real document text, a public capture, or a reproducible calculation. Confirmed load-bearing checks include:

- No soliton solution is constructed; the nonlocal force is “described but not prescribed” (p. 89). See `00` F-03/F-17, `01` F-02, `02` F-01, `07` L-03.
- `χ` is defined (`χ ≡ E0/ω0`) and only later matched to `ℏ` (p. 26; p. 53); Appendix C rejects the ring model (p. 97).
- Eq. (147) has the exact `ω0 − g1φ/2` sign error; Eq. (234) is short by one `2π`.
- Public equation at `alpha_core = 1.615` gives `α = 0.007410396` (`1/α = 134.946`), i.e. **+1.549% vs CODATA**, not “within 1.2%”; `δ ∈ [1.5, 2.0]` gives **−1.048% to +11.480%** in `α`, not −3%/+7%.
- `8/e^7 = 0.0072950557` (−0.0315%) is a coincidence; Table 1 row arithmetic reproduces; `f0 = 123.559 EHz`; Pippard 1953 genuinely “throws doubt on the phenomenological theory of F. and H. London”; the paper has **82** references.
- Public claim capture and X self-description verifications: 139,735 followers, “10 different instances,” “Opus 4.5,” “private peer reviewers” (p. 99), and the created timestamp 17 Dec 2025 17:00:36 UTC all match the captured sources.

There are **15 report-level corrections/consistency items** (1 High, 2 Medium, 12 Low). None changes the overall NO-GO verdict. The one material error is a **guardrail in 08 that repeats a wrong statement about Eq. (234)** (RC-01). The two Medium items are a Critical finding in 08 not represented by a dedicated master-register row (RC-15) and a claim-ID scope mismatch between the claim register and report 05 (RC-06). The residual defects are stale numbers, one-page mis-citations, and bookkeeping.

---

## 2. Corrections table

| ID | Severity | File / line or section | Current claim | Evidence | Verdict | Suggested exact correction |
|---|---|---|---|---|---|---|
| RC-01 | **High** | `audits/08-adversarial-narrative.md:386` (§5 guardrail 9) | “The Compton frequency-shift algebra Eqs. (230)–(234) is correct given its assumptions.” | PDF p. 84: Eq. (233) is `λ′γ − λγ = 2πc/ω0 (1−cosθ)`; Eq. (234) is `λ′γ − λγ = χ/(mc)(1−cosθ)`. With `E0 = mc² = χω0`, Eq. (234) must carry `2π`: `2πχ/(mc)`. This is exactly `03` F-02 and `RED_TEAM` A-31. | **Needs correction** | “The Compton frequency-shift algebra in Eqs. (230)–(233) and (235)–(238) is correct given its assumptions. **Eq. (234) drops a factor of 2π** and should read `λ′γ − λγ = 2πχ/(mc)(1−cosθ) = h/(mc)(1−cosθ)`. Do not attack the other algebra; attack the derivation/cross-section claim.” |
| RC-02 | Low | `audits/06-red-team-cogsec.md:109` (P-R1) | “104-page PDF with 150+ references and an epilogue…” | Reference list pp. 100–104 runs `[1]`–`[82]`; `04` audited exactly 82; grep of the layout finds no `[83]`. | **Needs correction** | “104-page PDF with 82 references and an epilogue…” |
| RC-03 | Low | `audits/06-red-team-cogsec.md:100` (P-T2), `:134` (V-12) | “sample SD of three values (computed 3.95)”; “sample SD 3.95 reported as 3.9.” | Unrounded row values `122.14616, 128.24470, 120.79617` give sample SD **3.9685** (population SD 3.2403); 3.95 is obtained only from the already-rounded terminal values `122.1, 128.2, 120.8`. `03` F-04 and `05` §5.3 use 3.97. | **Needs correction for consistency** | “sample SD **3.97** computed from the unrounded `f0` values (3.95 if computed from the paper’s rounded 122.1/128.2/120.8).” |
| RC-04 | Low | `audits/00-foundations-ontology.md:404`, `:647` | “sample standard deviation 3.91”; “sample std 3.91.” | Same three unrounded rows give **3.9685** (see RC-03). `03` F-04: “computed 3.97.” | **Needs correction** | “sample standard deviation **3.97**.” |
| RC-05 | Low | `audits/06-red-team-cogsec.md:107` (P-I5), `:224` (§5.2) | “PDF lines 59–61”; “line 59–61 and ref. [6].” | `sources/zenodo-18129852-citation.md`: “lines 66–67” for the quotation; ref. [6] at lines 139–140. `RED_TEAM` D-08 already says “lines 66–67.” | **Needs correction** | “PDF lines **66–67** and ref. [6] (lines 139–140).” |
| RC-06 | **Medium** | `README.md:14`; `audits/00:7,44,548,630,673`; `audits/06:5`; `audits/05:95–96`; `RED_TEAM:411` | Register is called “C-01–C-20”; `05` adds and discusses **C-21** and **C-22**, and `RED_TEAM` §9 describes 05 as “claims C-01–C-22.” | `sources/cirnosad-claims.md` has only C-01–C-20. `05` lines 95–96 contain C-21 (the “Plug gamma = 1.615” post) and C-22 (R/a = 1/alpha post). | **Needs correction** | Either append C-21 and C-22 to `sources/cirnosad-claims.md` (preferred) and change all “C-01–C-20” references to “C-01–C-22,” or explicitly label C-21/C-22 as supplementary IDs in 05. |
| RC-07 | Low | `audits/00-foundations-ontology.md:551` | Attributes to “App. C p. 97”: `"there isn't really any theory out there that explains the origin of χ"`. | Layout geometry: the quote is in the Appendix C opening, immediately before page marker `93`; the printed page is **93**. `07` §6 correctly says “p. 93 says no theory explains origin of χ/α.” | **Needs correction** | Change that one page citation to “p. 93.” |
| RC-08 | Low | `audits/00-foundations-ontology.md:406` | “a student lab report [71] and a nuclear engineer’s measurement [72].” | `03` F-04 establishes `[72]` is Knoll’s *Radiation Detection and Measurement* textbook, not a primary experiment; the paper’s phrase “professional nuclear engineer” is itself the inaccuracy being audited. | **Needs correction** | “a student lab report [71] and a textbook example [72] (the paper describes the latter as a ‘professional nuclear engineer’ measurement, but ref. [72] is a textbook).” |
| RC-09 | Low | `audits/06-red-team-cogsec.md:197` (C-02 row) | “Not in paper; stated inputs do not reproduce 1.2%.” | The algebraic form is in paper Eq. (254) with `β=κ=1, γ=2, δ=1.615, m_pred/m=1`; what is absent/unsupported is the 1.2% precision and the “chapter 11” derivation. `05` C-02 rates it “partially supported (formula is in Appendix C…).” | **Needs correction** | “The implicit equation is equivalent to Appendix C Eq. (254) with its stated toy parameters; the 1.2% precision is not reproduced and the paper rejects the toy model (p. 97).” |
| RC-10 | Low | `audits/04-citation-integrity.md:184` | “14 accurate/supportive; 17 partial/weak; 6 distorted/contrary; 2 fabricated; 3 unverified (42 checks).” | Classifying the 42 table rows by their own Verdict column (taking combined labels by their dominant qualifier) gives **15** accurate/supportive, 17 partial/weak, **5** distorted/contrary, 2 fabricated, 3 unverified (15+17+5+2+3 = 42). | **Needs correction** | “15 accurate/supportive; 17 partial/weak; 5 distorted/contrary; 2 fabricated bibliographic records; 3 unverified (42 checks).” |
| RC-11 | Low | `sources/cirnosad-claims.md:9` | “4,199 posts; through 2024-09-01; latest 2026-12-13.” | First/last `createdAt` in the JSONL are `2024-09-01T03:11:57Z` and `2026-12-13T06:25:01Z`. “through 2024-09-01; latest 2026-12-13” reads as if the capture ended in 2024. | **Needs correction** | “4,199 posts spanning 2024-09-01 to 2026-12-13.” |
| RC-12 | Low | `audits/08-adversarial-narrative.md:258` | “θ=120±5° gives ±6.7 EHz for row 2.” | With the paper’s row values (`f=160.07`, `f′ = 55.73`), the local derivative gives ≈6.46 EHz; evaluating at 115°/125° gives +6.62/−6.29. `03`/`05` use ≈6.46–6.5. | **Needs correction for consistency** | “±6.5 EHz” (or “±6.5 EHz local; ±6.6/−6.3 at the endpoints”). |
| RC-13 | Low | `RED_TEAM_AUDIT.md:100` (§2.7 severity line) | “Severity: Critical (B-01/B-02/B-04), High (others).” | `RED_TEAM` B-03 (Bell/nonlocality) is itself marked **Critical** in §3.2 line 172. | **Needs correction** | “Critical (B-01–B-04), High (others).” |
| RC-14 | Low | `RED_TEAM_AUDIT.md:19`, `:102` (§2.8 title) | “several load-bearing sources say the opposite of the claim (Pippard 1953 on London; Soffer–Weinstein on Fermi golden rule; Planck on ‘quanta came later’).” | Pippard 1953 does contradict the London-confirmation use. Soffer–Weinstein is a different mechanism (nonlinear KG resonance/radiation damping, metastable states), not the opposite; Planck 1901 already uses “Energieelement” and `h`, but corrects the historical phrasing rather than giving the opposite result. | **Needs correction (overstatement)** | “several load-bearing sources contradict or materially fail to support the claim (Pippard 1953 directly contradicts the London match; Soffer–Weinstein is about nonlinear KG resonance, not Rabi oscillations; Planck 1901 already contains energy elements and h).” |
| RC-15 | **Medium** | `RED_TEAM_AUDIT.md` §3 master register (after E-10) / §2.7 | No dedicated master-register rows for `08` A-03 (Critical) and `08` A-09 (High). | `08` A-03: no Born-rule/measurement derivation, no spin/statistics, no multiparticle entanglement; local derived Lagrangian vs nonlocal Bell assertion. `08` A-09: quantitative “no allowed pure-EM soliton window” (`r_e` field ≈137 `E_c`, `10⁻²⁰ m` self-energy ≈72 GeV). `RED_TEAM` mentions elements inside A-04, B-02, B-03, E-02 and §2.4/§2.10, but gives them no row. | **Needs correction (completeness)** | Add two register rows: (a) **Critical** — “QM not delivered beyond a spinless wave equation: Born rule/measurement, spin/statistics, and multiparticle entanglement not derived; local derived Lagrangian contradicts Bell-evasion claim” (`08` A-03); (b) **High** — “No allowed pure-EM soliton core window; energy/size estimates make the claimed 511 keV pure-EM soliton unviable without an unspecified stress/nonlocal mechanism” (`08` A-09). |

### 2.1 Notes on the two Medium items

**RC-06 (claim-ID scope).** The claim register is used as the single public-claim index throughout. `05` F1–F2 quote C-21 and C-22, and those two posts materially support the numerical criticism (C-21 is the `γ = 1.615` symbol-confusion quote; C-22 is the `R/a = 1/α` admission). Leaving them out of the canonical register means citations to C-21/C-22 cannot be resolved from `sources/cirnosad-claims.md`, and the README’s “C-01–C-20” is inaccurate with respect to `05` and `RED_TEAM` §9. Add them to the register (with their `[OUTDATED]` status) or relabel them as supplemental.

**RC-15 (master-register completeness).** All Critical findings in the companion reports are reachable from the master report, but not all have a dedicated row. `08` A-03 is Critical in the source report and is the core “quantum mechanics emerges” failure: without Born-rule/measurement, spin/statistics and multiparticle entanglement, the headline “QM emerges” fails independently of the soliton question. It is scattered across B-02/B-03/E-05 and the “Born rule delegated to Bohmian mechanics” bullet in §2.4; a grader using only the master register would not see it as a Critical finding of its own. `08` A-09 (High) is the most concrete quantitative stability objection and is only partially captured by E-02. Both should be surfaced.

---

## 3. Verification of high-severity / critical findings

Every Critical and High finding in the first-wave reports was re-read against the assigned primary sources where the claim was checkable. The table groups by report and states what was directly checked; “Confirmed” means the quoted text/page/number was independently found and the conclusion holds.

| Report | Findings checked | Evidence checked | Result |
|---|---|---|---|
| `00` | **F-01–F-04** (Critical) | Abstract p. 1; §§3.6, 5, 5.1, 12; App. B p. 92; p. 29 n. 17; pp. 88–89 quotes | **Confirmed.** Process-of-elimination non-exhaustiveness, `Spin has not been accounted for`, hidden assumptions, and Bell evasion are all textually present. |
| `00` | **F-05–F-21** (High) | Load-bearing quotes and page citations across §§3–5, 10–12, App. A–C; numerical checks | **Confirmed**, with the corrections RC-04, RC-07, RC-08. The `g⁽²⁾(0)` inequality, Poincaré context, and App. C arithmetic (root +1.55%, `γ=1/(2π)` argument ≈ −3.95) were independently verified. |
| `01` | **F-01–F-02** (Critical); **F-03–F-07, F-09** (High) | Eq. (14), (23), (29)–(31), (33), (37), (51); pp. 23–35; Fourier/phase conventions | **Confirmed.** The `χ` definition, wavefunction ansatz, `k^μ` inconsistency with the dispersion, charge-density/Coulomb-tail estimate (`≈1.864 keV`), and KG reverse-engineering all check out. |
| `02` | **F-01** (Critical); **F-02–F-06** (High) | Eq. (147)/(148) expansion; Maxwell/Proca signs in (100)/(168)/(179)/(190); pp. 41–57; London §11.2 | **Confirmed.** Eq. (147) expansion gives `−(ω0 + g1φ/2)²`, not the printed minus; the covariant/spatial `A²` sign mismatch and “not most general” conclusion are textually anchored. |
| `03` | **F-01–F-03, F-05** (High) | Eq. (234); Table 1; Eq. (198); Fig. 6; London `λ_L` fit | **Confirmed.** The `2π` omission, Table 1 arithmetic, `R∞` vs `R_H`, Balmer-label errors, and reverse-fit reading of §11.2 are direct. |
| `04` | **F-01** (Critical); **F-02, F-04, F-05, F-06** (High / Medium–High) | External: Pippard 1953/1950, Shoenberg 1940, Huntemann 2014, SEP, Khrennikov, Planck 1901, Soffer–Weinstein | **Confirmed.** Crossref Pippard 1953 abstract contains the exact London-doubt sentence; Shoenberg title is “Properties of superconducting colloids and emulsions”; Huntemann gives `(1/μ)(dμ/dt)=−0.5(1.6)×10⁻¹⁶/yr`; SEP is Myrvold; Planck 1901 has `Energieelement`; Soffer–Weinstein is nonlinear KG resonance. Tally error RC-10. |
| `05` | **F1** (Critical); **F2–F7** (High) | JSONL quotes; X root; root/sensitivity arithmetic; `8/e^7`; Table 1; `Eq. (254)`; claim IDs | **Confirmed.** All numeric values reproduce (`α=0.007410396`, `+1.549%`; range −1.048%/+11.480%; `8/e^7` −0.0315%; Table rows 122.146/128.245/120.796). Claim-ID scope RC-06. |
| `06` | Vulnerability catalog **V-01–V-09** (Critical) and High findings; source-reliability assessment | Public quotes; X capture; Appendix C; hash/metadata; follower count | **Confirmed.** Quotes (including “10 different instances,” “Opus 4.5,” “private peer reviewers”) are in the captures; source-credibility letter D is internally argued. Residual errors RC-02, RC-03, RC-05. |
| `07` | **L-01–L-03** (Critical); **L-04–L-10** (High) | Prior-art DOIs/metadata; N1–N7 arithmetic; scope quotes | **Confirmed.** Prior-art list is real and correctly characterized; arithmetic matches; “first derivation” is contradicted by the paper’s own “restructuring” admission (p. 89). I did not re-retrieve every cited external full text (see gaps). |
| `08` | **A-01–A-04** (Critical); **A-05–A-10, A-13** (High) | Eq. (147); Eq. (254); App. C; Table 1; p. 89; energy estimates | **Confirmed.** `08` adds valid independent checks; the only correction needed is RC-01 (guardrail 9) and the minor RC-12 angle value. |
| `RED_TEAM_AUDIT.md` | Master register A/B/C/D/E rows | Cross-reference validation against 00–08; counts; relative links | **Confirmed with RC-13, RC-14, RC-15.** All IDs exist; the counts (`00` 23; `01` 21; `02` 12; `03` 14; `07` 17; `08` 14) match the source headings. |
| `README.md` | Provenance, hashes, verdict, files | MD5/SHA-256 match the PDF; Zenodo metadata; `checks/verify_numeric_claims.py` runs; every relative Markdown link exists | **Confirmed.** No broken links; hashes and download/view counts match metadata. The claim-register range is the only wording issue (RC-06). |

### 3.1 Public-claim and external-source spot checks performed

- **X root:** `x-2001336739877830780-fxtwitter.json` has `created_at` = **Wed Dec 17 17:00:36 +0000 2025**, follower count **139,735**, and contains the “10 different instances” and “Opus 4.5” language. `06`’s 139,000/139,735 figures and timestamps are correct.
- **Bluesky captures:** the quoted posts C-01/C-02/C-03/C-05/C-06/C-07/C-09/C-10/C-21/C-22 exist in `cirnosad-bsky-posts.jsonl` with the dates/rkeys used. The mirror is correctly described as a third-party republication.
- **PDF:** MD5 `83816c73a6d4a33c58db719926e247f1`, SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`; metadata `downloads=15091`, `views=20545`, `unique_downloads=11662`, `unique_views=17790`, license `null`. All match `README`/`RED_TEAM`/`07`.
- **References:** layout list contains `[1]` through `[82]`; the `04` tally (67 OK, 10 OK*, 2 mismatch, 2 not found, 1 unverified) is consistent with its reference table.
- **Pippard 1953:** Crossref abstract exact: “It is suggested that this result **throws doubt on the phenomenological theory of F. and H. London**…” — `04` F-01 is correct.
- **Huntemann 2014:** arXiv abstract: `(1/μ)(dμ/dt) = −0.5(1.6)×10⁻¹⁶/yr`; the paper’s `10⁻¹⁸` claim is unsupported as stated (and concerns a mass ratio, not electron mass).
- **Khrennikov / SEP:** Crossref confirms the two real Khrennikov papers; SEP `qt-issues` is Wayne Myrvold (2016, rev. 2022). The audit’s “no matching record” findings are correct.

---

## 4. Cross-report conflicts

| Conflict | Reports | Resolution |
|---|---|---|
| Eq. (234) correctness | `08` guardrail 9 vs `03` F-02 / `RED_TEAM` A-31 | **08 is wrong**; see RC-01. |
| Table 1 sample SD | `00` (3.91), `06` (3.95) vs `03`/`05`/`08`/`07` (3.97) | Use **3.97** from unrounded rows; see RC-03/RC-04. |
| Claim-register extent | `README`/`00`/`06` (C-01–C-20) vs `05`/`RED_TEAM` §9 (C-01–C-22) | RC-06. |
| C-02 “not in paper” | `06` C-02 vs `05` C-02 “partially supported; formula is in Appendix C” | RC-09; distinguish the formula (Eq. 254-equivalent) from the unsupported 1.2% claim. |
| [72] source type | `00` F-15 “nuclear engineer’s measurement” vs `03` F-04 “textbook [72]” | RC-08; 03’s correction is right. |
| Row-2 angle error | `08` “±6.7 EHz” vs `03`/`05` “±6.46/6.5” | RC-12; use ±6.5. |
| Master-register severity | `RED_TEAM` §2.7 “Critical (B-01/B-02/B-04)” vs §3.2 B-03 Critical | RC-13. |

No conflict alters the overall NO-GO conclusion or any Critical/High master finding.

---

## 5. `RED_TEAM_AUDIT.md` completeness check

**Critical findings represented.** The master report captures every Critical finding from the companion reports in some form:

- `00` F-01–F-04 → B-01–B-04.
- `01` F-01/F-02, `02` F-01 → A-02, A-05, A-03.
- `04` F-01 → C-01.
- `05` F1 → D-01.
- `06` V-01–V-09 → D-01–D-05 and A-01–A-04.
- `07` L-01–L-03 → E-01, E-02, A-04.
- `08` A-01–A-04 → A-01, A-02, A-04 (A-03 only partly via A-04/B-02/B-03).

**Gap (RC-15).** `08` A-03 is Critical and has no dedicated master row. It is the “QM is not delivered” finding (Born rule/measurement, spin/statistics, multiparticle entanglement; local derived Lagrangian vs the nonlocal Bell claim). `08` A-09 (High; no allowed pure-EM soliton window) likewise lacks a dedicated row. Adding them would make the master register self-contained for readers who do not open `08`.

**No whole Critical issue is missing in substance.** The points above are mapping gaps, not omissions from the analysis. The master register also correctly records all `06` Critical vulnerabilities and the validated Zaiken citation-laundering event (`RED_TEAM` §6.4; `06` P-I5; record 18129852).

---

## 6. Link, table, and placeholder checks

- **Local links:** all relative Markdown links in `README`, `RED_TEAM`, `audits/00`–`08`, and `sources/cirnosad-claims.md` resolve to existing files. No broken relative link found.
- **Referenced artifacts:** `checks/verify_numeric_claims.py` exists and runs; `sources/zenodo-18129852-citation.md` exists and supports the corrected record ID.
- **Tables:** Markdown tables parse; no missing columns in claim/citation tables. The only table-value defects are those recorded as RC-01–RC-04, RC-09, RC-10, RC-12.
- **Placeholder text:** no TODO/TBD/FIXME or unfilled template markers in the audit reports. The only “placeholder” language is correctly quoted from the paper’s §11.3 (`[To be completed in the final revision…]`, p. 66) and is represented as a source defect, not an audit placeholder.
- **Counts:** 00 = 23 findings (4 Critical, 17 High, 1 Medium, 1 Low); 01 = 21; 02 = 12; 03 = 14; 04 = 42 claim comparisons; 05 = C-01–C-22; 06 = V-01–V-16; 07 = 17; 08 = 14. These match the source reports and the §9 table, except for the claim-ID scope issue (RC-06).

---

## 7. Already covered by the first wave (do not re-flag as new)

| Item | Where already handled | Current status |
|---|---|---|
| Eqs. (148)–(151) “dropped `c`” claim | `08:182` correctly states the `c`/`2ω0` prefactors are present; the defect is the sign | Fixed; do not repeat a dropped-`c` claim. |
| Zaiken record ID | `07` now cites record **18129852**; `RED_TEAM` §6.4 notes 18129851 was the earlier wrong ID | Fixed. Residual: `06` line number only (RC-05). |
| Metadata licence | `RED_TEAM` §1.3 says license null; `06` A-16 now says “no licence specified” | Fixed in current snapshot. |
| Reference count | `RED_TEAM`/`04`/`07` use **82**; `04` verified 82 | Fixed; residual stale P-R1 (RC-02). |
| Eq. (234) missing `2π` | `03` F-02; `RED_TEAM` A-31 | First-wave finding stands; `08` guardrail conflicts (RC-01). |
| Pippard 1953/London contradiction | `04` F-01 / L-25; `RED_TEAM` C-01 | Confirmed. |
| Public α root arithmetic | `03` F-10; `05` F2; `RED_TEAM` §4 | Confirmed. |
| `8/e^7` coincidence | `05` F3; `03` F-10; `07` N1 | Confirmed. |
| “Pure-EM soliton has no allowed window” | `08` A-09 | In `08`, but absent from master register (RC-15). |

---

## 8. Coverage statement, confidence, and gaps

**Coverage achieved.**
- Read all of `README.md`, `RED_TEAM_AUDIT.md`, `sources/cirnosad-claims.md`, and `audits/00`–`08`.
- Re-checked every Critical finding and every High finding that carries a verifiable quote, number, equation, or external-source claim. Checked key equations directly in `sources/zenodo-18109461-layout.txt` (Eqs. 147, 234, 254, 256; pp. 84, 97) and cross-checked the X/Bluesky captures for all public claims relied on.
- Independently recomputed the α roots, sensitivity range, `8/e^7`, Eq. (254) mass ratio, Table 1 rows/SD, Eq. (198) Rydberg, and the `γ = 1/(2π)` Lambert-W domain.
- Verified external metadata for Pippard 1953/1950, Shoenberg 1940, Planck 1901, Huntemann 2014, Khrennikov 2006/2010, the SEP entry, and the Hashes/Zenodo statistics.
- Verified all relative Markdown links and that `checks/verify_numeric_claims.py` runs.

**Confidence.**
- **High** in the corrections above: each is based on a direct primary-text excerpt, a capture field, or an independently computed number.
- **High** that the first-wave NO-GO verdict and its Critical findings survive re-checking.
- **Medium** for the external-literature judgments in `07` that were not re-downloaded in full (e.g., Fleury & Rousselle 2025, DihedralFractal 2026); their specific claims were not used to support any correction here.
- **Low/unresolved** for anything not in the captured public record (live X timeline, edit history, deleted replies, or possible unpublished separate work).

**Gaps / limits.**
- This audit did not re-derive every first-wave equation from scratch; it re-checked the load-bearing arithmetic and textual claims. The deeper mathematical audits (`01`, `02`, `03`, `08`) remain the primary technical record.
- Some external full texts were inaccessible or not re-fetched (e.g., `[71]` Campion, `[76]` Marshall–Santos, the DihedralFractal preprint); the first-wave `[UNVERIFIED]` labels remain appropriate.
- `audits/06` was edited concurrently during this pass; the snapshot caveat at the top applies. If further edits land, the line numbers in this report may shift, but the substance of RC-02/03/05/09 should be checked against the current file.
