# Fourth-Wave Final Red-Team Synthesis — *Relativistic Soliton Mechanics*

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 4 — final validation)
**Audit date:** 2026-12-24. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104-page PDF; public claims C-01–C-22 and the third-party Bluesky mirror.
**Companion register:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) — canonical normalized register, duplicates, errata, and programmatic counts.
**Validation reports:** [audit 31](audits/31-final-critical-validation.md) (all 16 Critical rows), [audit 32](audits/32-final-major-validation.md) (all 78 Major rows), [audit 33](audits/33-final-paper-gap-hunt.md) (paper-wide gap hunt), [audit 34](audits/34-final-mirror-gap-hunt.md) (mirror/external gap hunt), [audit 35](audits/35-final-numeric-validation.md) (numeric/factual validation), [audit 37](audits/37-final-public-claim-audit.md) (public-claim/timeline audit).
**Numbering note:** there is **no audit 36**. The gap is retained honestly; no report was fabricated or renumbered.
**Overall verdict:** **NO-GO unchanged** (see [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md)).

---

## 1. Bottom line

**NO-GO is unchanged.** All six Wave-4 validation reports completed. They:

- Independently revalidated **all 16 normalized Critical rows**: **16 Validated, 0 Partially validated, 0 False positive, 0 Duplicate, 0 Unverified**. No Critical finding collapses or is downgraded. The raw 16 rows correspond to **13 distinct Critical clusters** under minimal merging (`A-01`+`E-02`; `A-03`+`16-GAP-01`; `A-39`+`B-03`) and **11** under broad merging (also `B-02` into `B-01`/`A-39`, `A-02` into `A-04`).
- Revalidated **all 78 normalized Major rows** (43 Part A + 34 Part B + 1 Part C): **70 Validated, 5 Partially validated, 0 False positive, 3 Duplicate, 0 Unverified**. The 78 is a raw row count; after duplicates, bundle overlaps, the residual synthesis `W3-FND-05`, and the marked MP/ME clusters, there are at most **~67 independent Major rows**, fewer under public/paper consolidation.
- Recorded **24 new Wave-4 findings**: **0 Critical, 1 Major, 7 Medium, 16 Minor**. No new Critical or Major artifact defect beyond the existing register was found; the single new Major (`W4-PUB-03`) strengthens existing Critical `D-01` rather than creating a separate artifact defect.
- Found **no new Critical/Major/Medium** defect in the paper-wide gap hunt (7 new Minor `W4-PAPER` IDs), no new Critical/Major in the mirror gap hunt (3 Medium, 4 Minor `W4-MIR` IDs), and one new Minor numeric defect (`W4-NUM-01`).
- Corrected earlier severities/rows: **`D-07` Major → Medium** (epistemic posture, not a load-bearing technical claim); **`D-02` marked full duplicate of `20-INV-02`**; **`A-29` marked bundle duplicate of `13-FT-03`**; **`17-MP-10` Partially validated** (the smartphone 50 dB/220 m claim is uncalibrated; the boxcar correction is credited only qualitatively); and the earlier Eq. (254) “8 = 2πγ²” note corrected (the log’s 8 is the Kelvin/Neumann thin-ring constant; the prefactor 8π depends on the fitted γ=2).
- Did **not resurrect** any withdrawn/false-positive item (`15-CIT2-01`, Eq. (166) as equation defect, `g=1` subclaim, etc.).

**Updated normalized register total (after Wave-4 integration):** **347 active rows = 16 Critical / 78 Major / 134 Medium / 119 Minor**. Base (post-W3) was 323 rows; moving `D-07` to Medium gives 16 / 77 / 127 / 103; adding the 24 Wave-4 rows (0 / 1 / 7 / 16) gives **16 / 78 / 134 / 119**. Counts are raw row counts with the overlap caveat, not independent-issue counts.

---

## 2. Wave-4 validation results

| Report | Scope and method | Result |
|---|---|---|
| **31 — Final Critical validation** | All 16 normalized Critical rows (12 first-wave + 4 second-wave) rechecked against rendered PDF pages, layout text, mirror JSONL, direct X captures, Crossref/OpenAlex abstracts, NIST/ASCE/CDC/Lippmann, and independent arithmetic. | **16/16 Validated**; 0 false positives; 0 unverified; no new Critical. Severity calibration: no mandatory downgrade; `E-01` weakest Critical (optional Major only under a physics-thesis-only rubric); promotion recommendation for canonical “only P-700” cluster (`18-ME-10`/`17-MP-02`); `17-MP-01` Critical-adjacent; `A-33`/`D-06` and `A-40` borderline kept Major. |
| **32 — Final Major validation** | All 78 normalized Major rows (Part A 43, Part B 34, Part C 1) re-read against the PDF, mirror JSONL, primary sources, and recomputed arithmetic. | **70 Validated / 5 Partially validated / 0 False positive / 3 Duplicate / 0 Unverified**. No new Major finding (`W4-MAJ`: none). Corrections: `D-07` → Medium recommendation; `D-02` = `20-INV-02` duplicate; `A-29` bundle; `A-09` mapping; `18-ME-16` ISO values; `W3-FND-05` residual synthesis. |
| **33 — Final paper-wide gap hunt** | All 104 pages, §§1–12, Figures 1–8, Tables 1–2, Appendices A–C, Epilogue, references [1]–[82]; compared with the register and all prior audits; 6 prior load-bearing rows directly rechecked. | No new Critical/Major/Medium. **7 new `W4-PAPER` Minor IDs**: 3 independent (`-01`, `-04`, `-05`) and 4 material extensions (`-02`, `-03`, `-06`, `-07`). All 6 prior rechecks Validated; no regression. |
| **34 — Final mirror/external gap hunt** | All 4,199 JSONL rows screened; 724 unique cited rkeys (722 present); 3,477 uncited rows keyword-screened (515 high-signal in 110 clusters); 108 external thread PDFs listed, 17 technical PDFs read; 21 Thread Reader threads screened; X captures used. | **7 new `W4-MIR` IDs: 0 Critical, 0 Major, 3 Medium, 4 Minor.** Two prior statements corrected (`17-MP-10`/`P-33`, `17-P-73`). No withdrawn item resurrected. |
| **35 — Final numeric/factual validation** | Independent recomputation of quantitative claims in the paper and public claim record (equations 4–5, 147–151, 162, 166, 198, 213, 225, 232–238, 240–256, Tables 1–2, Figures 3/6, fine-structure/`8/e^7` claims, mirror counts). | Primary matrix A–D (56 rows): **45 Validated, 9 Partially validated, 2 Unverified, 0 False positive**. Existing-finding reconciliation (19 rows): **15 Validated, 2 Partially validated, 2 False positive** (one is the already-withdrawn `15-CIT2-01`). **1 new Minor (`W4-NUM-01`)**; no new Critical/Major/Medium. |
| **37 — Final public-claim/timeline audit** | `sources/cirnosad-claims.md` C-01–C-22 (quotes, original dates, rkeys, statuses, arithmetic); X root live re-fetch; `[OUTDATED]` semantics; mirror counts; audits 05/06 fact checks; uncovered public technical claims. | C-01–C-22: **17 Validated, 5 Partially validated, 0 False positive, 0 Duplicate, 0 Unverified**. 16 uncovered-claim rows: **9 new findings (1 Major, 4 Medium, 4 Minor)**, 5 duplicate/cross-ref, 2 validated with qualification. 9 audit-QA corrections (`W4-COR-01`–`09`). No new Critical; `D-01` remains controlling. |

**X/mirror limits preserved:** the full X timeline (~328K posts) is login-walled and was **not** read; only selected statuses/captures were fetched. The Bluesky mirror is a third-party, selective (~1.3% of the X counter), permissioned republication, not independent corroboration. The 9 mirror `[OUTDATED]` labels are third-party annotations, not author retractions; edit history is unavailable.

---

## 3. New Wave-4 findings (24 IDs)

### 3.1 Counts

| Source report | IDs | Critical | Major | Medium | Minor |
|---|---|---:|---:|---:|---:|
| Audit 33 — `W4-PAPER` | 7 | 0 | 0 | 0 | 7 |
| Audit 34 — `W4-MIR` | 7 | 0 | 0 | 3 | 4 |
| Audit 35 — `W4-NUM` | 1 | 0 | 0 | 0 | 1 |
| Audit 37 — `W4-PUB` (new only) | 9 | 0 | 1 | 4 | 4 |
| **Total new Wave-4 findings** | **24** | **0** | **1** | **7** | **16** |

Not scored as new: `W4-CRIT` — none; `W4-MAJ` — none. `W4-PUB-08`, `-09`, `-10`, `-12`, `-14` are duplicates/cross-refs of existing rows (`D-04`/`05-F9`, `20-INV-13`, `20-INV-12`, `20-INV-05`, `05-F3`/`19-MA-23`); `W4-PUB-13` and `-15` are validated qualifications, not new defects.

### 3.2 New finding register

| ID | Norm. sev. | Short finding | Location / source | Confidence | Relationship |
|---|---|---|---|---|---|
| **W4-PAPER-01** | **Minor** | Rydberg 1888/1889 credited with analyzing H, He⁺, and Li²⁺ “all having only one orbiting electron”; He⁺ Pickering series was 1896 and identified as ionized helium in 1913. | §11.4.1 pp. 67–68 | High | New historical error; corrects audit 14 `HC-14`/`HC-54`. |
| **W4-PAPER-02** | **Minor** | 3D cube invoked but Eq. (164) is the 1D string formula `ν_n = n c/(2L)`, not the 3D cavity spectrum `ν=(c/2L)√(n_x²+n_y²+n_z²)`. | §11.1 p. 59 Eq. (164) | High | Extension of `A-32`/`03-F-01`. |
| **W4-PAPER-03** | **Minor** | “That very same experiment” >m_ec² robustness is misattributed to Compton 1923 (~17.5 keV Mo Kα); the >511 keV rows are modern Cs-137/Tl-208 data. | §5.5 p. 19; §11.7.7 p. 85; §12 p. 89 | High | Extension of `B-14`/`14-HIS-08`. |
| **W4-PAPER-04** | **Minor** | “Arbitrary volume V” criticism is invalid: V cancels between `\lvert M\rvert²∝V⁻¹` and `ρ(E)∝V`; continuum limit is standard. | §11.4.8 p. 75 | High | New conceptual error; distinct from `12-EQ-06`. |
| **W4-PAPER-05** | **Minor** | Footnote 56 long Dirac quotation has no reference, page, lecture, or bibliography entry. | p. 76 n. 56 | High (uncited) / Medium (source identity) | New citation gap; extends `15-CIT2-07`/`C-09`. |
| **W4-PAPER-06** | **Minor** | Primary sources for Balmer, Rydberg, Haas, Kramers, Sommerfeld, and Pauli are discussed but absent from [1]–[82]. | pp. 6, 67–70; refs pp. 100–104 | High | Extension of `15-CIT2-10`. |
| **W4-PAPER-07** | **Minor** | “The two differential operators are linearly independent” does not force `g3=0` and `g2=g1²/4`; extra steady-state/compact-support/gauge assumptions are required. | §10.3.3 pp. 50–51 Eq. (115) | Medium–High | Logical extension of `02-F-06`/`10-EQ-04`; final coupling values happen to be standard. |
| **W4-MIR-01** | **Medium** | COVID-19 vaccine thread: 19-nt sequence is not proof of engineering, cited patent is an oncology polynucleotide filing, LNP/sperm “identity” is false, genome-integration claims misstate an in vitro Huh7 study. | Mirror `3m5x22yqivs2d` etc.; external PDF/X `1990924809023451454` | High (patent/sequence/LNP) / Medium–High (integration) | New; previously “not audited” inventory cluster. |
| **W4-MIR-02** | **Medium** | A1/A2 β-casein and BCM7: polymorphism and opioid peptide are real, but “severe long-term illness”/“addictive” claims are unsupported and β-casein (~30%) is conflated with total casein (~80%). | Mirror `3lkfo3gwl3222` etc. | High | New biomedical-claim finding. |
| **W4-MIR-03** | **Medium** | Retrocausality/precognition claim presented as “confirmed by the DIA and CIA” is unsupported; the 1995 AIR evaluation found remote viewing unreliable; Bem 2011 failed preregistered replication. | Mirror `3lrcav26u6c2w` etc.; external PDF/X `1932478652752802000` | High | New. |
| **W4-MIR-04** | **Minor** | Smartphone audio “~50 dB drop over 220 m” is uncalibrated and implausible (spreading ≈6.9 dB; low-frequency absorption small); the later boxcar/Sinc correction is credited only qualitatively. | Mirror `3l53woymhzu2g` etc. | Medium–High | Narrows `17-MP-10`/`P-33`. |
| **W4-MIR-05** | **Minor** | Mars/Gulliver two-moon prediction is a real coincidence, but the stated 10/21.5 h periods are +30.7%/−29.0% from actual 7.65/30.3 h. | Mirror `3mfraji6x6m2i` etc.; external PDF/X `2026960399934091319` | High | Corrects `17-P-73` from “correct with rounding” to partial coincidence. |
| **W4-MIR-06** | **Minor** | “Darwin abandoned evolution,” “random mutation is invalid,” and “Lamarckism is valid via epigenetics” are false/overstated. | Mirror `3lkhma3mb3d24` etc.; external PDF/X `1728745204860252585` | High | New. |
| **W4-MIR-07** | **Minor** | “Male DNA from sex ends up in the brain”/“women share all their DNA in their brains” misstates microchimerism evidence (Chan et al. 2012; pregnancy-associated, no sexual transmission). | Mirror `3lckokkkvmk2i`, `3lckokn7drc2i` | High | New. |
| **W4-NUM-01** | **Minor** | Coulomb-law precision printed as 10¹⁶ (positive), not 10⁻¹⁶ or “one part in 10¹⁶”; literal sentence is wrong by 32 orders of magnitude. | p. 61 §11.2.1 | High | New Minor; prior audit 03 F-12 prose note not carried into a numbered row. |
| **W4-PUB-01** | **Medium** | 17 Dec morning fine-structure thread and 10:02:34 pre-commitment are omitted from the C-register timeline; morning X statuses are live and the mirror `[OUTDATED]` label is third-party. | X `2001231538495861127`, `2001235361352327336`, `2001235567531766130`; mirror `3mahzkpsjnc2e`–`3mahzlklu7k2e` | High quotes/dates; Medium label semantics | New; fills timeline gap. |
| **W4-PUB-02** | **Medium** | “Scale free… as I had proven in the superconduction part” is unsupported: no proof in the paper; importing BEC δ=1.615 to the electron is an unproved scale-transfer premise. | X root/B `3mai4ryeqkj2o` | High (no proof) | New; extends `W3-FND`/audit 05 F1 ingredient note. |
| **W4-PUB-03** | **Major** | “Two parameters” hides Eq. (254)'s four parameters (β, γ, κ, δ) and the fitted γ=2; γ=1 gives 24.69%, γ=2 gives 98.76% (factor-4 fit), then p. 97 rejects the model. | X root/B `3mai4ryepl62o`, `pl72o`, `ryerjr2o`; Eq. (254), p. 97 | High | New but supports existing Critical `D-01`/05 F1; not a separate artifact defect. |
| **W4-PUB-04** | **Medium** | 19 Dec 6:26 post inverts the α radius ratio (“α = Compton radius / classical radius”); actually α = r_e/λ̄_C = inner/outer; 3/4 speculation unsupported. | Mirror `3makfowjrxt2c`, `3makfowjrxu2c` | High | New. |
| **W4-PUB-05** | **Minor** | “Analysis from 1970” on NLSE is ref [82] Roberts & Grant (1971). | X root/B `3mai4ryeqkj2o`; refs p. 104 | High | New for root/mirror; C-21 already noted 1971 for a separate post. |
| **W4-PUB-06** | **Medium** | “Without making ansatz or postulates” is contradicted by the model's own choices (R=βλ̄_C, a=καR, β=κ=1, γ=2 fit, δ=1.615 import, admitted free variable/2π). | X root/B `3mai4ryerjt2o`; Eq. (253)–(254) | High | New. |
| **W4-PUB-07** | **Minor** | Superfluid-vortex analogy imprecise: quantized circulation (Γ=h/m), not a “quantised Noether charge”; “mass from vorticity”/“any speed” overbroad. | X root; paper p. 95 fn. 69, p. 9, p. 27 | Medium–High | New. |
| **W4-PUB-11** | **Minor** | “All physics textbooks censor 1890s–1930” is an unsupported generalization; no text or omission identified. | Mirror `3mahxmbn7l22u` | High that claim is vague | New. |
| **W4-PUB-16** | **Minor** | Removed-image “function is almost LINEAR… Proof will be in paper” is unverified: image unavailable, no proof in paper, Eq. (254) is logarithmic and δ sensitivity is ~12.5%. | Mirror `3makdpjbzn22w` | High (absence) / Low (intended function) | New. |

### 3.3 Severity calibration and overlap notes

- **16 Critical rows:** all remain **Critical** under the register's headline-claim rubric. No mandatory downgrade. **`E-01`** is the weakest Critical in physics-impact terms (priority/novelty; the equations are unaffected) and could be normalized to Major only under a strictly physics-thesis-only rubric; the NO-GO does not depend on it.
- **Critical→Major wording/overlap nuances:** `B-02` and `16-GAP-01` are best treated as overlap components of `B-01`/`A-39` and `A-03`; `A-04` should be worded “excludes openly assumed/fitted inputs,” not “all premises hidden.” `18-ME-01` is Critical under the public-claim rubric; the 90,000 t per-tower figure is approximately consistent with NIST's two-tower 200,000 short tons — the failed premise is “vanished/turned to dust,” not the tonnage itself.
- **Major→Critical recommendation, not applied:** audit 31 recommends promoting the canonical “only P-700” cluster (`18-ME-10`/`17-MP-02`) to Critical because the Mach 1 cap contradicts the P-700's own supersonic speed and excludes P-1000/Kh-22; audit 32 finds no Major warrants upgrade. The conflict is recorded; the register keeps both rows **Major** and flags the calibration. `17-MP-01` is Critical-adjacent (Flight 77 KE 2.33 GJ = 8.34× the 279 MJ threshold).
- **Stayed Major:** `A-33`/`D-06` (overstated ℏ-independence consistency check), `A-40` (pure-EM no-window), `A-22` (conditional London derivation; `C-01` is the Critical), `A-31` (Eq. 234 transcription), `16-GAP-02` (ψ/tensor derivation gap).
- **D-07:** moved **Major → Medium** (audit 32): epistemic-posture/credibility finding, not a load-bearing technical claim; no mental-state/intent inference.
- **Duplicates/overlaps confirmed:** `D-02` = `20-INV-02` (full duplicate); `A-29` bundle's Major component is `13-FT-03`; `A-33`+`B-14`+`D-06` one cluster; `B-11`+`C-05`; `B-17`+`A-38`+`D-01`; `D-03`+`20-INV-14`; `D-05`+`A-04`; `E-04`+`B-07`; `16-GAP-06`+`A-01`/`B-03`; `W3-FND-05` residual synthesis of `B-15`/`A-39`/`E-01`.

---

## 4. Corrections and errata to earlier rows/reports

All are record corrections; none reverses a verdict or the NO-GO.

| # | Topic | Correction | Source |
|---:|---|---|---|
| 1 | `D-07` severity | Major → **Medium** (posture/credibility, not load-bearing technical claim). | audit 32 §1, §9 |
| 2 | `D-02` / `20-INV-02` | Same retraction-lag/chronology issue; `D-02` marked **Duplicate**; count once. | audit 32 §5.1; audit 37 |
| 3 | `A-29` bundle | Major component is `13-FT-03`; residual components Minor/Medium; not an independent Major. | audit 32 §5.2 |
| 4 | `A-09` mapping | Prior register cited audit 25 crosswalk row 31 (`E=χω`/A-02); A-09 is not in audit 25. Rechecked directly at p. 25; validated. | audit 32 §9 |
| 5 | `18-ME-16` ISO 9613-1 | Correct prior audit-28 values: ~**8.9 dB** at 1 kHz over 1.9 km, ~**56 dB** at 4 kHz, ~**621 dB** at 15 kHz (20 °C/50% RH); finding stands. | audit 32 §9 |
| 6 | `18-ME-01` tonnage nuance | NIST 200,000 short tons is a two-tower total (≈181,400 t; ≈90,700 t/tower); the 90,000 t figure is approx correct. Contradiction is “vanished/turned to dust,” “99% above,” “80 µm average.” | audit 31 §4.14, §7 |
| 7 | `18-ME-03` provenance | 150 kT claim **is in the mirror** (`3l43odin4sa2l`, `3l43odm4eib2f`); the direct X correction `1834595217082892431` (13 Sep 2024) is external, not in the mirror. | audit 31 §4.15, §7 |
| 8 | `D-01` “1.2%” nuance | Root is +1.549% in α (1/134.9456); 1.2435% is the forward Eq. (255) mass shortfall at γ=2 (printed 98.75%, exact 98.7565%), not an α accuracy. Root is hedged; replies stronger; no observed retraction. | audit 31 §4.10; audit 37 §4 |
| 9 | `E-01` prior art | PCSFT [77,78] is **cited but dismissed**; omitted prior art is Madelung, Nelson, Wallstrom, Drezet, Gomila. Say “omitted or cited-but-not-engaged.” | audit 31 §4.11, §7 |
| 10 | `A-02` concession | Paper openly concedes χ=ℏ and g1=2q/ℏ are “determined experimentally” (p. 53) and one-species (p. 25); defect is the abstract's “Lorentz invariance alone” framing. p. 25 sentence has a dropped word (`[sic]`). | audit 31 §4.2, §7 |
| 11 | `C-01` Pippard content | Pippard 1953 proposes a nonlocal kernel (ξ) and doubts London; citing [52] as confirmation is a reversal. [49] title corrected to “Properties of superconducting colloids and emulsions.” | audit 31 §4.9, §7 |
| 12 | `B-03` citation slip | Appendix B's “Bohm's 1952 papers … [79, 80]” cites Bell 1982/1987; add Bohm 1952 refs (`10.1103/PhysRev.85.166`/`180`). | audit 31 §4.8, §7 |
| 13 | `16-GAP-01` self-admission | Add p. 43: “ψ acquires a unit of the square root of charge density … the value 1 is taken for consistency.” | audit 31 §4.13, §7 |
| 14 | `A-04` wording | Say the claim excludes openly assumed/fitted inputs; do not imply all premises were hidden. The p. 89 quote spans pp. 89–90. | audit 31 §4.4, §7 |
| 15 | Master `A-04` vs `08 A-04` | ID collision: master `A-04` = `00 F-03` (Critical); audit 26's row labeled `A-04` is `08 A-04` (Major). Same for audit 26 `A-03` = master `A-39`. | audit 31 §7 |
| 16 | `17-MP-10` / `P-33` | **Partially validated**: original 34 dB/1.9 km inversion and Dirac inference unsupported; later boxcar/Sinc correction credited qualitatively only; the “~50 dB/220 m” smartphone measurement is uncalibrated (W4-MIR-04). | audit 34 §3 |
| 17 | `17-P-73` Mars/Swift periods | Two-moon prediction real coincidence, but stated 10/21.5 h are +30.7%/−29.0% from actual 7.65/30.3 h; label partial coincidence. | audit 34 §3 |
| 18 | W4-COR-04 / `W3-PROV-06` “8” | Eq. (254) prefactor `2πγ²/β = 8π` at γ=2, while the log is `ln(8/(κα))`; `2πγ² ≠ 8`. The log's 8 is the Kelvin/Neumann thin-ring constant (supported); the prefactor 8π uses the fitted γ=2 rejected at p. 97. | audit 35 §8; audit 37 §0/§7 |
| 19 | Table 1 row 3 wording | “Kinematic impossibility” requires fixed electron f0 (f′≥56.279 EHz; listed 55.13 is 2.04% low, implies cosθ=−1.0457); with free f0 the row returns 120.796 EHz. | audit 35 §8 |
| 20 | Table 1 scatter rounding | Exact sample SD from unrounded rows = 3.9685 (rounded-row 3.9509; population 3.2403); standard rounding is 4.0; printed ±3.9 is a truncation. | audit 35 §8 |
| 21 | Figure 3 ratios / Eq. (151) bracket | Both ratios right: 8×10¹¹/8.6403×10⁻⁷ = 9.26×10¹⁷ (axis max), 8.63×10¹¹/8.6403×10⁻⁷ = 9.99×10¹⁷ (pixel peak). Rendered p. 55 confirms Eq. (151) 1/(2ω0) outside the whole bracket; no χ². | audit 35 §8 |
| 22 | α/R∞ precision; `8/e^7` | Use exact ħ=h/(2π) for CODATA precision (α=0.00729735256433; R∞=10973731.56814 m⁻¹). `8/e^7` = −0.031475% relative (315 ppm) / 2.29684×10⁻⁶ absolute (2.30 ppm). | audit 35 §8 |
| 23 | Public chronology (`W4-COR-01`) | Replace mirror capture dates with original dates (C-02–C-05 17 Dec 2025; C-06 19 Dec 04:33; C-07/C-21 18 Dec 02:59 / 19 Dec 17:14–17:43 window; C-08 18 Dec 05:25; C-09/C-10/C-22 19 Dec 06:10–06:51; C-11 18 Dec 06:49; C-12 31 Dec 15:58Z; C-13–C-16 11 Jan 2026; C-17–C-19 28 Nov 2025; C-20 3/15 Dec). | audit 37 §7 |
| 24 | C-14 paraphrase (`W4-COR-02`) | “I disprove this directly” refers to Schrödinger-equation non-derivability, not photons; the photon clause is a separate sentence. Change “non-existence of photons” to “calls photon mythical/argues non-ontic.” | audit 37 §7 |
| 25 | Mirror footers (`W4-COR-03`) | Original dates for `3makdpjbtrk2w`/`3makfbtv2ns2c` are present as cluster footers (`3makdpx3oh22w`, `3makfc33ok32c`); only per-post mapping within the C-07/C-21 cluster is unresolved. | audit 37 §7 |
| 26 | Counts/date caveats (`W4-COR-05`) | Claims register: 199 rows / 203 footer-date occurrences; original footer/X date where available; mirror feed is 4,181 + 18 context rows selective relative to X. | audit 37 §7 |
| 27 | Register rkeys (`W4-COR-06`) | Add `3mai4ryerjr2o` (C-02), `3makfowjtwe2c` (C-09 `8/e^7`); add C-07 follow-up “So no one relies on the above incorrect formula”; C-08 predates C-06 (later contradicted); split C-10 standard c/v₁=1/α from unexplained 7; C-18 omitted sentence. | audit 37 §7 |
| 28 | C-07/C-21 cluster (`W4-COR-07`) | Audit 20's 18 Dec → 19 Dec sequence not established for the shared cluster; footer spans both dates. | audit 37 §7 |
| 29 | Public severity normalization (`W4-COR-08`) | D-01 Critical; D-02–D-06 Major; C-11/C-20 rhetoric Minor standalone (D-07 context); C-06/C-16/C-18 Medium; C-09/C-10/C-21/C-22 Minor–Medium. | audit 37 §7 |
| 30 | C-21 numeric disproof (`W4-COR-09`) | γ=1.615 in Eq. (254) gives mass ratio 0.64395 and root α=0.012614 (+72.86%), not 1.2%; δ=1.615 is the parameter. | audit 37 §7 |
| 31 | Paper-history corrections (audit 33) | Rydberg He⁺/Li²⁺ chronology anachronistic (`W4-PAPER-01`); Compton >511 keV attribution modern data (`W4-PAPER-03`); missing primary refs add Balmer/Rydberg/Haas/Kramers/Sommerfeld/Pauli (`W4-PAPER-06`); `HC-29` Bohm “Ehrenfest in reverse” closed (supported); box V cancels (`W4-PAPER-04`); Eq. (115) linear-independence gap (`W4-PAPER-07`). | audit 33 §4 |
| 32 | Overlap/cluster counts | 16 Critical raw rows → 13 minimal / 11 broad distinct clusters; 78 Major raw rows → at most ~67 independent before public/paper consolidation. | audit 31 §5.3; audit 32 §1 |
| 33 | Audit 28 `18-ME-16` and `17-MP-01` prior figures | ISO values corrected as #5; `17-MP-01` 82.3 t / 2.33 GJ / 8.34× confirmed (not 84–90 t / 2.36–2.53 GJ). | audit 32 §9 |
| 34 | Audit 28 `20-INV-01` counts / claims register caveat | Tolerant parser gives 199 rows/203 occurrences (198/202 only with comma-only parser); stale claims-register caveat noted. | audit 32 §9 |

No withdrawn or false-positive item was resurrected: `15-CIT2-01` remains withdrawn; Eq. (166) remains a false positive as an equation defect; the `g=1` subclaim caveat remains; known non-errors (Eqs. 148–151 c-factors, Eq. 232, Eqs. 4–5, Eqs. 254–256 algebra) remain non-errors.

---

## 5. Crosswalk updates

- `EQUATION_CROSSWALK.md`: Eq. (115) adds `W4-PAPER-07` (linear-independence claim insufficient for `g3=0`); Eq. (164) adds `W4-PAPER-02` (1D string formula used for a 3D cube); Eq. (202) adds `W4-PAPER-04` (box-volume `V` cancels in transition rates); Eq. (254) adds the W4-COR-04 clarification of the two distinct “8” factors. Revalidated known rows (147, 173, 198, 234) unchanged.
- `SECTION_CROSSWALK.md`: §5.5 and §11.7.7 add `W4-PAPER-03`; §10.3.3 adds `W4-PAPER-07`; §11.1 adds `W4-PAPER-02`; §11.2.1 adds `W4-NUM-01`; §11.4.1 adds `W4-PAPER-01`; §11.4.8 adds `W4-PAPER-04`; References add `W4-PAPER-05`/`W4-PAPER-06`.

---

## 6. Residual limits and uncertainty

- **No audit 36 exists.** The numbering gap is preserved; no report was invented.
- **X access:** the full X timeline/replies are login-walled and were not read; only selected statuses, the saved captures, and seven live FxTwitter fetches were used. X edit/delete history is unavailable. Absence of an observed retraction is bounded, not proof.
- **Mirror:** third-party, selective (~1.3% of the X counter), permissioned republication; 4,199 rows = 4,181 main + 18 context; 9 `[OUTDATED]` rows are third-party annotations; `createdAt` can be capture time; image/audio content was not exhaustively OCRed.
- **Paper artifact:** no explicit soliton solution, no nonlocal kernel action; dimension-6 operator enumeration unpublished/unverified; future nonlocal completion (e.g., Buoninfante et al.) remains open.
- **External evidence:** some inherited `†` primary documents (ASCE, ENDF MT458, Swarm/IGRF, Urich mass model, B61/MOAB fact sheets, OpenAI classifier, sonoluminescence PRL) were not reopened in full in Wave 4; their conclusions were rechecked logically/textually/arithmetically and remain marked for archival before publication.
- **Public claims:** the 19 Dec removed-image post and the X root's ~16-minute video/images were not transcribed/OCRed; fine-structure novelty, Kelvin attribution, Hestenes/Consa lineage, and “no one else” remain `[UNVERIFIED]`.
- **Boundary:** artifact/claim-level defensive analysis only; no personal identity, protected-trait, location, mental-state, or intent inference; no operational weapon/jailbreak detail reproduced.

---

## 7. Final verdict

**NO-GO unchanged.** Wave 4 independently confirms all 16 Critical rows, validates 70 of 78 Major rows (5 partial, 3 duplicate), finds no new Critical and only one new Major public-claim row that strengthens Critical `D-01`, and adds 24 new findings (0 Critical, 1 Major, 7 Medium, 16 Minor). The updated normalized register is **347 active rows: 16 Critical / 78 Major / 134 Medium / 119 Minor** (raw row counts with overlap caveat). The paper remains a conditional, heavily calibrated spinless reconstruction with no constructed soliton, an unspecified nonlocal sector, no derivation of Born rule/spin/statistics/antiparticles, and a public fine-structure claim contradicted by its own Appendix C. **GO-WITH-CONDITIONS** remains limited to critical study with the caveats pinned in [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md).

**Links:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) · [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md) · [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) · [`RED_TEAM_AUDIT.md`](RED_TEAM_AUDIT.md) · [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md) · [audit 31](audits/31-final-critical-validation.md) · [audit 32](audits/32-final-major-validation.md) · [audit 33](audits/33-final-paper-gap-hunt.md) · [audit 34](audits/34-final-mirror-gap-hunt.md) · [audit 35](audits/35-final-numeric-validation.md) · [audit 37](audits/37-final-public-claim-audit.md).

*End of Wave-4 synthesis.*
