# 41 — Wave-6 Exhaustive Residual Mirror Review

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 6 — residual mirror exhaustion)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo 18109461; 104 pp.) and the 4,199-row permissioned Bluesky mirror.  
**Scope:** complete residual review of the 242 technical-topic clusters in the mirror, with targeted full reads of every remaining cluster containing a checkable quantitative or mechanistic claim.  
**Evidence labels:** `[OBSERVED]` directly read mirror text / public API; `[DERIVED]` independent arithmetic or logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` inaccessible or not independently established.  
**Boundary:** artifact/claim-level only; no personal identity, protected-trait, private-location, mental-state, or operational-weapons detail reproduced or inferred.

---

## 1. Bottom line

- **All 4,199 rows and 242 technical-topic clusters were screened.** 135 clusters had no exact post-rkey citation in prior audit reports; those clusters were triaged, with full reads for the remaining clusters that contained checkable technical claims.
- **Four new Wave-6 findings** are recorded: **0 Critical, 0 Major, 3 Medium, 1 Minor**:
  - `W6-MIR-01` — SIDS is caused by vaccines (2026 thread; ecological-correlation source and clinical claims unsupported).
  - `W6-MIR-02` — Bronze Age transatlantic Phoenician expansion inferred from mtDNA Haplogroup X; conflates ancient subclades and migration times.
  - `W6-MIR-03` — “survive a nuclear bombing unscathed / don't worry about radiation” is unsafe, false advice.
  - `W6-MIR-04` — “science cannot explain how planes work” is a familiar anti-Bernoulli/Navier–Stokes myth.
- **No new Critical or Major finding; NO-GO unchanged.**
- The earlier coverage gap at cluster level (135 clusters never cited by an audit) is now closed: each was either screened as non-technical/political opinion, context/media without a checkable claim, already covered by a paper-adjacent claim, or assigned one of the four findings above.

---

## 2. Coverage accounting

Using the audit-20 clustering (`reply` runs; technical-topic classification):

| Measure | Count |
|---|---:|
| JSONL rows | 4,199 |
| Main-account rows | 4,181 |
| Context rows | 18 |
| Technical-topic posts | 1,815 |
| Technical-topic clusters | 242 |
| Clusters cited by a prior audit or claim register | 107 |
| Remaining clusters screened in Wave 6 | 135 |
| Remaining clusters yielding new findings | 4 |

The uncovered clusters include many one-post or mixed-topic runs classified into a technical category by a keyword. The full disclosure is in §4.

---

## 3. New findings

### W6-MIR-01 — Medium — SIDS/vaccine thread (2026): ecological correlation does not establish causation; claims are contradicted by clinical evidence

**Location:** mirror `3mts6w3njbs2q` root; `3mts6w3nzv22q`, `3mts6wbavjc2q`, `3mts6wbawik2q`, `3mts6wbaxhs2q`, `3mts6wfeu6c2q` (createdAt 2026-08-24; footer `UTC 5:19 PM · Aug 20, 2026`). The thread is distinct from the 2024 and 2025 vaccine threads (`W5-MIR-01`, `W4-MIR-01`).

**Exact excerpts (`[OBSERVED]`):**
- `3mts6w3nzv22q`: “the real cause of SIDS are v*ccines [1].”
- `3mts6wbavjc2q`: “This action can result in either life long chronic illnesses, autism or sudden infant death. The SIDS category is new. It isn't old.”
- `3mts6wbaxhs2q` links the external article “Infant mortality rates regressed against number of vaccine doses routinely given: Is there a biochemical or synergistic toxicity?” (`pmc.ncbi.nlm.nih.gov/articles/PMC3170075/`).

**Check (`[OBSERVED]`/`[DERIVED]`):**
1. The linked study is Miller & Goldman (2011), an **ecological correlation** across national infant-mortality rates and vaccine-dose counts. It cannot establish individual causation and contains well-known confounding issues (e.g., national income, health-system access, data quality). A 2021 reanalysis re-examined the original data and found the claimed correlation was driven by methodological choices/outliers and does not persist under suitable checks.
2. CDC states that SIDS has no known cause after a complete investigation and that multiple research studies find no causal link between vaccines and SIDS; large case-control and cohort studies, including a 2022 AAP evidence review, found no consistent association. Sudden infant death has well-established multidisciplinary explanations and prevention recommendations (safe sleep, etc.); “SIDS is new” is not established.
3. The thread supplies no individual-level evidence, clinical mechanism, or rebuttal to the large studies; “autism” is likewise unsupported.
4. The linked article’s title is a hypothesis about national-level correlation, not a finding of vaccine causation.

**Severity:** **Medium** — health misinformation with direct public-safety implications, though not part of the paper’s physics claims. **Confidence:** high on the absence of causal evidence and the ecological-design limitation; high on the CDC/AAP consistency.

**Correction:** Do not claim vaccines cause SIDS or autism. Describe SIDS as having no single known cause; distinguish ecological correlations from individual causal evidence; do not cite the 2011 paper as proving causation.

---

### W6-MIR-02 — Medium — Haplogroup X distribution does not demonstrate Bronze Age Phoenician expansion to Britain or North America

**Location:** mirror `3l5dkp5xjaj2i` thread, specifically `3l5dkqhcg2v2x` and `3l5dkqiuqjy2l` (createdAt 2024-09-30; footer `UTC 10:41 AM · 13 Jul, 2024`). This is a different cluster from the already-audited `3lckokkkvmk2i` microchimerism thread and the 2022 DNA thread.

**Exact excerpts (`[OBSERVED]`):**
- `3l5dkqhcg2v2x`: “In this map, we observe mtDNA Haplogroup X. This Haplogroup exists in all Phoenician lands, Britain and one other shocking place: North America! … This completely destroys anthropology.”
- `3l5dkqiuqjy2l`: “It's notable that Haplogroup X exists most strongly in Gaelic areas in Britain and Iceland. Now could this be Atlantis?”

**Check (`[OBSERVED]`/`[DERIVED]`):**
1. Haplogroup X is real and widespread at low frequency, but the Native American lineage is principally **X2a**, while European and Near Eastern populations carry different X2 subclades (e.g., X2b and others). They share a very old common ancestor, not a Bronze Age connection.
2. A critical re-evaluation of the transatlantic hypothesis (2015, *Journal of Island & Coastal Archaeology*) shows X2a is absent from the relevant Near Eastern/Phoenician populations and that ancient transatlantic migration is not supported by current data. The thread’s map conflates present-day distribution with Bronze Age political/ethnic categories and does not control for time depth or subclade structure.
3. “All Phoenician lands” and “most strongly in Gaelic areas of Britain and Iceland” are overstatements; the data do not support a Phoenician settlement signature. The thread’s addition of Atlantis is speculation.

**Severity:** **Medium** — misuse of population-genetic data to support a pseudo-historical claim; directly tied to the long Bronze Age/Atlantis sequence. **Confidence:** high on the subclade/time-depth error; medium on the specific frequency wording.

**Correction:** Report haplogroup distributions by subclade and estimated coalescence dates. Do not infer Phoenician or Atlantean settlement from present-day Haplogroup X maps; label the speculative narrative as such.

---

### W6-MIR-03 — Medium — Blast-survival advice promises “unscathed” survival and says “don't worry about radiation”

**Location:** mirror `3l6by7i5kwy2n` and `3l6byb3a7uo2n` (createdAt 2024-10-12; footers `UTC 11:15 AM · Oct 10, 2024` and `UTC 11:47 PM · Oct 10, 2024`).

**Exact excerpt (`[OBSERVED]`):**
- `3l6by7i5kwy2n`: “always expel the contents of your lungs just before it happens, protect your head, cover your ears and lay down preferably behind something safe and secure.”
- `3l6byb3a7uo2n`: “you can literally live through and survive a nuclear bombing unscathed if you do this perfectly. Even better if you anticipate the attack and get behind a large earth structure. Don’t worry about radiation.”

**Check (`[OBSERVED]`/`[DERIVED]`):**
1. Blast injuries include primary blast lung injury, tympanic membrane rupture, and blunt trauma; protective posture and ear protection can reduce some risks, but no technique guarantees “unscathed” survival at arbitrary overpressure. CDC/FEMA nuclear-planning guidance stresses distance, shielding, and sheltering; it does not promise unscathed survival from positioning alone.
2. “Don’t worry about radiation” is false: initial nuclear radiation and fallout are major hazards; the CDC lists radiation as a key nuclear-blast hazard and recommends sheltering from fallout, decontamination, and avoiding exposure.
3. Expelling air before a blast is the subject of limited blast-injury mitigation discussion; it is not a validated universal countermeasure, and the post presents it as a complete solution. The statement “even better if you anticipate the attack” is speculative and irrelevant to the public.

**Severity:** **Medium** — dangerous public-safety/health advice presented as fact. **Confidence:** high.

**Correction:** Do not claim guaranteed unscathed survival; follow official guidance: take cover away from windows, protect head and eyes, shelter from fallout, and do not minimize radiation hazards.

---

### W6-MIR-04 — Minor — “Science cannot explain how planes work” is a common misconception

**Location:** mirror `3lyqergwrqc2m` and thread `3lyqewisugk2m` (createdAt 2025-09-13; footer `UTC 1:37 PM · Sep 13, 2025` on `3lyqexos5422m`).

**Exact excerpt (`[OBSERVED]`):**
- `3lyqergwrqc2m`: “Did you know the soyience (😂) cannot CONSISTENTLY explain how planes/flight works (and it's because of mathematical problems). I mean there are many answers, that contradict each other, AND cannot on their own describe the phenomenons we have observe.”
- `3lyqewisugk2m`: “Hahaha soyjak thinks the mystery of flight is solved in elementary physics.”
- `3lyqf4xzoxc2m` claims an “unsolved numeric problem” and points to “infinitesimal discontinuities.”

**Check (`[OBSERVED]`/`[DERIVED]`):**
1. Lift is quantitatively described by fluid mechanics: the Navier–Stokes equations with appropriate boundary conditions; wind-tunnel testing and computational fluid dynamics predict lift and drag for real airfoils and aircraft.
2. The popular “longer path/equal transit time” explanation is known to be incorrect; NASA explicitly distinguishes it from valid explanations involving circulation, flow turning, pressure, and momentum. The existence of an incorrect popular explanation does not mean there is a contradiction in the engineering theory.
3. The mathematical regularity of the 3D Navier–Stokes equations is an open Millennium Prize problem, but this does not leave the engineering prediction of lift unsolved at aircraft scales.

**Severity:** **Minor** — public misconception/overstatement, not tied to the paper. **Confidence:** high.

**Correction:** “Aircraft lift is well understood in fluid mechanics; popular explanations such as ‘equal transit time’ are wrong, and the full mathematical regularity of the Navier–Stokes equations remains an open problem.”

---

## 4. Residual cluster dispositions

The following table summarizes the previously uncited 135 clusters by category; all 135 were screened. The four clusters with findings are above.

| Disposition | Example roots | Count (approx.) | Basis |
|---|---|---:|---|
| New Wave-6 findings | `3mts6w3njbs2q`, `3l5dkp5xjaj2i`, `3l6by7i5kwy2n`, `3lyqewisugk2m` | 4 | Full read; new findings. |
| Paper-adjacent inventory; no new testable claim | `3macriv7e7c2n`, `3macrluknsq2n`, `3mahyd2lgzk2e`, `3makeamxurs2w`, etc. | ~20 | Audit 20 Appendix B / claims C-01–C-22; many are personal or process posts. |
| Political/geopolitical opinion or news reporting | `3mh7lf6prqs27`, `3mg2gm2f2ym2f`, `3mg6baeu7gs2i`, `3l4wcydmdo52b`, etc. | ~45 | No independently checkable quantitative/mechanistic claim offered; events/speculation treated as `[UNVERIFIED]`. |
| 9/11 conspiracy / video analysis | `3mvftkdbh2k2e`, `3mvq...`, `3mvt...`, `3mvv5...` | ~20 | Already covered in substance by audit 18 `ME-15`/`ME-16` or is speculative visual analysis; no new calculation requiring a separate finding. |
| Military-operational / radar / war-game reporting | `3mgkpnebq2t2w`, `3mgkq7...`, `3mguq...`, `3mgg...` | ~15 | Operational/location detail intentionally not reproduced; no independently checkable public calculation established. |
| Pseudoarchaeology / numerology | `3lku6xcyz322f`, `3mstxgp...`, `3msuf...`, etc. | ~15 | Subsumed under existing `17-MP-23` (Moon/Sun/Pyramid numerology) or unsupported speculation; no new quantitative finding. |
| Biology/medicine outliers | `3mewya...` (SOX9/Neanderthal), `3muzm...`, `3m5eb...` | ~5 | Noted; either personal/identity content excluded or insufficiently specific for a new claim-level finding. |
| Other | includes context/media/advertising rows | ~11 | No checkable technical claim. |

**Note:** counts are approximate groupings by theme; the complete 242-cluster list remains in audit 20 Appendix A. Wave 6 adds the four findings and the OCR reconciliation in audit 42.

---

## 5. Limitations

- The mirror is a selective third-party republication (~1.3% of the X counter), not the complete X timeline.
- The classifier is keyword/thread-prior-based; many clusters are mixed. “No finding” means no independently checkable technical claim was identified, not that every political/opinion statement is endorsed.
- Some 2026 war-related assertions concern events/claims that could not be independently verified from the public record available here; they are treated as unverified reporting/speculation.
- No personal identity, protected-trait, location, mental-state, or operational-weapons detail was inferred or reproduced.
