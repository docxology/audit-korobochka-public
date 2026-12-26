# Audit 34 — Final mirror/external technical-claim gap hunt

**Audit date:** 2026-12-24 (America/Los_Angeles)  
**Scope:** Final residual technical-claim screening of `sources/cirnosad-bsky-posts.jsonl` (4,199 rows), the mirror reports `audits/17`–`20` and `28`–`30`, `sources/cirnosad-claims.md` (C-01–C-22), and the accessible external thread archive/captures (GitHub `cirnosad-threads/threads`, Thread Reader, and the saved X captures).  
**Output:** this file only. No existing file was edited; no git, tests, or formatters were run.  
**Severity normalization:** `Critical | Major | Medium | Minor` (prior `High` maps to `Major`; `Low` maps to `Minor`).  
**Evidence labels:** `[OBSERVED]` directly quoted or retrieved; `[DERIVED]` independent arithmetic/logical consequence; `[INFERENCE]` analytic judgment; `[UNVERIFIED]` not independently confirmable from the accessible record.  
**Boundary:** defensive/artifact-level only. No personal attack, protected-trait/mental-state/private-identity inference, operational targeting, weapon-design, or jailbreak detail is reproduced. Only minimum excerpts needed to identify the claim are quoted.

---

## 0. Bottom line and summary counts

The 4,199-row mirror and the external archive do not contain a new *Critical* or *Major* technical finding beyond audits 17–20/23/28–30. Seven residual technical claims are newly itemized (`W4-MIR-01`–`W4-MIR-07`): **0 Critical, 0 Major, 3 Medium, 4 Minor**. Two prior statements are corrected: the characterization of the 2024-09-27 smartphone-acoustic correction as “sound” (`17-MP-10`/`P-33`) is narrowed, and the Swift/Mars moon-period row (`17-P-73`) is corrected from “correct coincidence (with rounding)” to a partial coincidence with ~30% period errors. No known withdrawn/corrected item listed in the assignment was resurrected.

| Block | Count |
|---|---:|
| JSONL rows screened | 4,199 |
| Unique rkeys in JSONL | 4,199 |
| Unique rkeys cited in coverage files (`17`–`20`, `23`, `28`–`30`, claims C-01–C-22) | 724 (722 rows present in JSONL) |
| Uncited rows | 3,477 |
| Broad technical-keyword uncited rows | 1,731 |
| High-signal uncited rows | 515 across 110 60-minute clusters |
| Fully uncited clusters | 51 clusters / 630 rows; 11 clusters had 13 high-signal hits, all non-technical or historical |
| Clusters read in full/targeted text | 20 (including the 7 residual clusters below and DNA/Sol/CMY/Mars/paper threads for duplicate checks) |
| External archive titles screened | 108 PDFs in current GitHub `threads/` listing (audits 23/29 reported 104 at their capture) |
| External PDFs read/extracted | 17 |
| Thread Reader threads screened | 21 recent threads on the user page; 1 un-itemized external AI claim reviewed but not scored |
| New findings | 7 (0 Critical, 0 Major, 3 Medium, 4 Minor) |
| Prior items corrected | 2 (`17-MP-10`/`P-33`; `17-P-73`) |

---

## 1. Coverage and method

### 1.1 Mirror screen

1. Parsed all 4,199 JSONL rows (`uri`, `createdAt`, `text`, `reply`); split author DIDs as in audit 20: 4,181 `@cirnosad.bsky.social`, 6 `@cirnohappy.bsky.social`, 12 `@kiritonervegear.bsky.social`.
2. Extracted 724 unique rkeys cited in the coverage files (`sources/cirnosad-claims.md`, `audits/17`–`20`, `23`, `28`–`30`); 722 of those exist in the JSONL. Rows not in that rkey set (3,477) were treated as uncited at rkey level.
3. Screened uncited rows with (a) a broad technical vocabulary across physics, engineering, AI/CS, biology/medicine, mathematics, Earth/space, history of science, and high-signal numeric/formula patterns, and (b) a narrower high-signal technical regex. The narrower screen returned 515 rows in 110 clusters.
4. Grouped rows by 60-minute `createdAt` gaps for triage only (the mirror contains no parent/reply pointers); adjacent-row gaps in the capture are milliseconds, so this groups bulk-imported threads but is not a provenance claim. Every high-signal cluster was triaged; the strongest residual clusters were read from the JSONL in full or in all relevant rows.
5. The 13 high-signal rows in fully uncited clusters were inspected: they were historical/religious/social statements (e.g., Younger Dryas/flood, “Satan,” commentary) with no testable technical claim. The remaining 502 high-signal rows sit in clusters with at least one already-cited post and were checked against the itemized findings in audits 17–20/28–30.

### 1.2 External archive and captures

- **GitHub archive:** `https://github.com/cirnosad-threads/threads/tree/main/threads` returned 108 PDF files at capture. Titles were screened; the technical PDFs read/extracted were `cirnosad-mars`, `cirnosad-retrocausality`, `cirnosad-sol`, `cirnosad-primary-colors`, `cirnosad-albert-einstein`, `cirnosad-bronze-age-book-analysis`, `cirnosad-epstein-covid-vax`, `cirnosad-dna`, `cirnosad_quantum_mechanics_from_scratch`, `cirnosad-systems-poison`, `cirnosad-4b-6b-movement`, `cirnosad-golden-thaler`, `cirnosad-outdated-information`, `cirnosad-normies-and-science`, `cirnosad-beyond-the-amateur-war-analysis-game-theory`, `cirnosad-poisoned-world`, and `cirnosad-middle-eastern-jews-and-hindus-origin`; relevant extracts were also compared with the mirror threads. Most are mirror duplicates already covered by audits 17/29/30 or first-wave audits.
- **Thread Reader:** the 21 recent listed threads were fetched and title/first-post screened. The photons and fine-structure threads confirm audit 23; one un-itemized external AI thread (Sonnet 4.5 benchmark accusation) is noted in §4. Older technical threads were reached through the GitHub PDF archive.
- **X captures:** the saved `sources/x-2001336739877830780-fxtwitter.json` and profile JSON were used as in audits 20/30; the full X timeline remained login-walled and was not read.

### 1.3 Relationship to prior coverage

Audit 17 explicitly excluded “biology/medicine/evolution/vaccine posts” and audit 20 inventoried the “vaccines/SIDS” and “human-genetics/SOX9” clusters but stated they were “not audited.” Audit 29 later audited the 2022 DNA thread (`W3-AI-01`), but not the 2024 BCM7, 2024 microchimerism, 2025 vaccine, or 2025 retrocausality threads. This pass closes those specific gaps; it does not duplicate the DNA/codon findings in `29-W3-AI-01`.

---

## 2. New findings (`W4-MIR`)

### W4-MIR-01 — Medium — COVID-19 vaccine thread: 19-nt sequence is not proof of engineering, the cited patent is not a vaccine patent, LNP/sperm “identity” is false, and genome-integration claims are misstated

- **Location and date:** mirror `3m5x22yqivs2d`, `3m5x236vkl22d`, `3m5x23dxfbs2d`, `3m5x23hpnw22d`, `3m5x23on3u22d` (mirror `createdAt` 2025-11-19 00:53:23 UTC; footer `[UTC 11:27 PM · Nov 18, 2025]` on `3m5x23on6rs2d`); external capture `cirnosad-epstein-covid-vax.pdf`, X status `1990924809023451454` (2025-11-18). Personal allegations in the same thread are out of scope and not evaluated.
- **Exact excerpts:** `[OBSERVED]`
  - `3m5x22yqivs2d`: “mRNA shot's lipid nanoparticles and sperm heads are almost identical in their structure”; “Moderna patented and used a reverse complementary version of the sequence CTCCTCGGCGGGCACGTAG in its deathj*b”; “The COVID-19 virus itself contained the same sequence, proving it was engineered beyond any reasonable doubt.”
  - `3m5x236vkl22d`: “This sequence matches something found in two places: Mycobacterium Smegmatis and human genital discharge.”
  - `3m5x23hpnw22d`: “We recently discovered cancer patients with cells that didn't just reverse transcribe the RNA … but also integrated into the genome.”
  - `3m5x23on3u22d`: “The mRNA vaccines' lipid nanoparticles act exactly like sperm heads do.”
- **Check:** `[OBSERVED]`/`[DERIVED]`
  1. **Patent:** `JP2017197545A` is a ModernaTx filing titled “Modified polynucleotides for the production of oncology related proteins and peptides” (priority 2012-04-02; filed 2017-05-10; withdrawn), not a COVID-19 vaccine patent. The related US patent `9,587,003` / GenBank `KH664781.1` contains sequence 11652 based on human MSH3; the 19-nt sequence `CTCCTCGGCGGGCACGTAG` is on the reverse-complement strand and does not encode the furin cleavage site in that context (Science Feedback 2022; Frontiers in Virology commentary 2022). The date “before COVID” is true but does not show engineering, and “used in its vaccine” is not demonstrated by a patent sequence listing.
  2. **Sequence specificity:** the same 19-nt sequence occurs naturally in other organisms, including a bird and a mycobacterium (Science Feedback 2022, citing public BLAST results). A 19-nt match is too short and non-unique to prove engineering; the “two places” claim is not a unique signature and no primary source is supplied.
  3. **LNP vs sperm:** mRNA lipid nanoparticles are multicomponent particles typically ~50–120 nm in diameter; a normal human sperm head is ~4.0 × 2.5 µm (about 25–50× larger in linear dimension) with a condensed nucleus and acrosome. Both interact with membranes, but “almost identical in their structure” and “act exactly like sperm heads” are false.
  4. **Genome integration:** the commonly cited reverse-transcription study (Aldén et al., *Curr. Issues Mol. Biol.* 2022, 44:1115–1126) was an **in vitro** study in the Huh7 human liver cancer cell line; the authors wrote that they did not know whether reverse-transcribed DNA was integrated into the cell genome and called for further studies. No cancer-patient integration result is reported there; subsequent fact checks (HKBU 2022; Lund University Q&A 2022; AAP 2022) state the study does not prove vaccine mRNA alters or integrates into human chromosomes.
- **Severity:** Medium (multiple false/unsupported biomedical claims in a public thread; not scored Major because it is a single social-media thread rather than a paper headline). **Confidence:** High for patent/sequence/LNP/structural facts; Medium-High for the integration claim (misread of an in vitro study).
- **Correction:** Withdraw “proving it was engineered beyond any reasonable doubt”; state that the 19-nt match is short and occurs naturally, cite Ambati et al. (2022) and the published critique; describe the patent accurately (oncology polynucleotide filing, reverse-complement match, no evidence of vaccine use); compare LNP and sperm accurately by scale/composition; describe the Huh7 study as in vitro and do not claim integration in cancer patients. Personal allegations should not be presented as technical evidence.

### W4-MIR-02 — Medium — A1/A2 β-casein and BCM7: real polymorphism and opioid peptide, but “severe long-term illness” and “addictive” claims are unsupported and the protein fraction is conflated

- **Location and date:** mirror `3lkfo3gwl3222`, `3lkfo3js5qc22`, `3lkfo3js5qd22`, `3lkfo3jsbnd22` (mirror `createdAt` 2025-03-15 08:04:57 UTC; footer `[UTC 1:02 PM · Jun 26, 2024]` on `3lkfo3noja322`); original date 2024-06-26.
- **Exact excerpts:** `[OBSERVED]`
  - `3lkfo3gwl3222`: “there is a A2/A1 genomic variance in the main phosphoprotein of milk (comprising 80% of cow milk), where proline is substituted with histidine.”
  - `3lkfo3js5qc22`: “resulting in the generation of a peptide called BCM7. This is an opioid. It also causes severe long term illnesses in animals and presumably human beings too.”
  - `3lkfo3js5qd22`: “BCM7 is *ADDICTIVE* … Avoid A1 milk like the plague.”
  - `3lkfo3jsbnd22`: “single (or double) codon swap involving the second codon letter changing from a C[ytosine] to an A[denine].”
- **Check:** `[OBSERVED]`/`[DERIVED]`
  1. The A1/A2 difference at β-casein residue 67 is real: A1-type variants carry histidine, A2 carries proline; a CCT→CAT (Pro→His) codon change is consistent with the second-position C→A substitution. This part is broadly correct.
  2. β-casein is about **30%** of total milk protein, while total caseins are about 80% of milk protein. The post’s “main phosphoprotein … comprising 80% of cow milk” conflates β-casein with total casein (Giribaldi et al., *Front. Nutr.* 2022).
  3. BCM7 is an opioid peptide released from A1-type β-casein during digestion; opioid activity is demonstrated in vitro/animal models, but intact peptide transfer across the gut/blood-brain barrier is limited and not established in humans (EFSA Scientific Report 231, 2009). EFSA concluded that “a cause-effect relationship between the oral intake of BCM7 or related peptides and aetiology or course of any suggested non-communicable diseases cannot be established.” Later reviews find the health evidence weak/inconsistent; “severe long term illnesses” and “addictive” are not established human effects.
- **Severity:** Medium (unsupported health/dietary claims). **Confidence:** High.
- **Correction:** State that A1/A2 is a real single-amino-acid polymorphism and BCM7 is an opioid peptide in vitro, but human disease and addiction claims are unproven; correct the β-casein fraction (~30% of milk protein; total casein ~80%); avoid “avoid A1 milk like the plague.”

### W4-MIR-03 — Medium — Retrocausality/precognition claim presented as “confirmed by the DIA and CIA” is not supported

- **Location and date:** mirror `3lrcav26u6c2w`, `3lrcav26u6d2w`, `3lrcav26y3d2w` (mirror `createdAt` 2025-06-11 01:26:55 UTC; footer `[UTC 4:43 PM · Jun 10, 2025]` on `3lrcavq5kit2w`); external `cirnosad-retrocausality.pdf`, X status `1932478652752802000` (2025-06-10). Personal dreams/experiences in the thread are not evaluated.
- **Exact excerpts:** `[OBSERVED]`
  - `3lrcav26u6c2w`: “In physics and philosophy this is called Retrocausality, and it has been confirmed in all people who possess a certain level of ‘extra-sensory perception’.”
  - `3lrcav26u6d2w`: “Here's the repeatable experiment, confirmed by the DIA and CIA: Have someone guess what is drawn on a paper. Control: Do not show them what it was after the guess. Experimental group: Show them what it was.”
  - `3lrcav26y3d2w`: “Showing them the answer afterwards cannot affect their answer right? But when measured, the difference is real. And it's repeatable across different setups: Precognition.”
- **Check:** `[OBSERVED]`/`[DERIVED]`
  1. CIA’s own account of the remote-viewing program: CIA research 1972–1977; DIA’s STARGATE; program returned to CIA in the mid-1990s; an independent American Institutes for Research evaluation (September 1995) found the phenomenon too unreliable, inconsistent, and sporadic to be useful for intelligence, and CIA did not restore the program (CIA “Ask Molly,” 2021; AIR evaluation via CIA FOIA). This is not a confirmation of retrocausality or of a repeatable precognition experiment.
  2. The “guess then show the answer” design is a precognition/retroactive-facilitation paradigm, not evidence for backward causation. Under ordinary causality, a later display cannot change an already recorded guess; apparent distributional differences require controls for randomization, sensory leakage, selective reporting, and analysis flexibility. Bem’s 2011 “Feeling the Future” report failed to replicate in preregistered attempts (e.g., Ritchie et al., *PLOS ONE* 2012, three failures; FORRT records seven failed replications; a 2025 *PLOS ONE* multi-site project with 26,483 participants reported a failure to replicate in its primary test).
  3. “Confirmed in all people who possess ESP” is unfalsifiable as stated and supplies no independent measurement; no protocol, sample size, or raw data are given.
- **Severity:** Medium (extraordinary empirical claim presented as confirmed by intelligence agencies). **Confidence:** High.
- **Correction:** Describe the CIA/DIA program accurately (remote viewing, terminated; AIR evaluation found no operational utility); distinguish physical retrocausality interpretations from ESP claims; treat precognition as unconfirmed and cite replication failures; do not say “confirmed by the DIA and CIA.”

### W4-MIR-04 — Minor — Smartphone audio “~50 dB drop over 220 m” is uncalibrated and cannot refute a Dirac-delta source; narrows `17-MP-10`/`P-33`

- **Location and date:** mirror `3l53woymhzu2g`, `3l53wra4fuu2s`, `3l53xeckdu52a` (2024-09-27 00:44–00:56 UTC), with `3l53whdjobu2s`/`3l53xcrb2432x` already cited in `17-P-33`. No footer in the captured rows; date is mirror `createdAt`.
- **Exact excerpts:** `[OBSERVED]`
  - `3l53woymhzu2g`: “Putting this genocidal video into a professional audio editor reveals something illuminating … a very extended (not sharp) bomb sound, with mostly low frequencies.”
  - `3l53wra4fuu2s`: “A ~50dB drop over just 220 meters! This immense drop refutes the hypothesis that this sound came from a Dirac delta at negative time, i.e. a unconventional payload.”
  - `3l53xeckdu52a`: “using just your smartphone, some professional audio editing software and some characteristic curves of wave propagation, you can test whether a bombing is not conventional.”
- **Check:** `[DERIVED]`/`[UNVERIFIED]`
  1. For a 220 m increase in distance (e.g., ~180→400 m), inverse-square spreading is `20 log10(400/180) ≈ 6.9 dB`. Atmospheric absorption at low frequencies is small over 220 m (~0.4 dB at 1 kHz; ~5–6 dB at 4 kHz using the ISO 9613-1 coefficients used in audits 18/28); only high frequencies approach tens of dB. The quoted 50 dB therefore cannot be attributed to propagation of the low-frequency bomb sound described.
  2. Smartphone microphones with automatic gain control, compression, and unknown device response are not calibrated sound-pressure-level instruments; no raw audio, distance pair, device metadata, gain settings, or SPL calibration is supplied. A “professional audio editor” does not recover absolute source spectrum from a lossy video.
  3. The qualitative boxcar-vs-delta argument is plausible; the quantitative “50 dB/220 m” test and the claim that a smartphone can test conventional vs unconventional payloads are not established. Contrast `17-MP-10`/`P-33`, which credited the later boxcar/Sinc correction as “sound”.
- **Severity:** Minor. **Confidence:** Medium-High (arithmetic/calibration); `[UNVERIFIED]` on the raw recordings.
- **Correction:** Retract the “~50 dB over 220 m” figure or supply calibrated recordings; state that smartphone video cannot test source waveform/payload type; retain only the qualitative caution. Update `17-MP-10`/`P-33` to credit only the qualitative direction of the boxcar correction.

### W4-MIR-05 — Minor — Mars/Gulliver: two-moon prediction is a real coincidence, but the claimed periods are ~30% off; corrects `17-P-73`

- **Location and date:** mirror `3mfraji6w7e2i`, `3mfraji6x6m2i`, `3mfraji6x6n2i` (2026-02-26 12:54:22 UTC); external `cirnosad-mars.pdf`, X status `2026960399934091319` (2026-02-26).
- **Exact excerpts:** `[OBSERVED]`
  - `3mfraji6x6m2i`: “he claimed that Mars had two moons. He even gave them orbital periods (a strange choice for a story writer): 10 and 21.5 hours.”
  - `3mfraji6x6n2i`: “And the orbital periods weren't off: 7.6 and 30 hours. For a ‘guess’, it was eerily close.”
- **Check:** `[OBSERVED]`/`[DERIVED]` Actual mean orbital periods are Phobos **7.65 h** and Deimos **30.3 h** (NASA). The stated 10 h is **+30.7%** above Phobos; 21.5 h is **−29.0%** below Deimos. Swift’s 1726 prediction of two moons is a genuine literary coincidence, but the periods are not “not off” or “eerily close.” `17-P-73` labels this “Correct coincidence (with rounding)” and gives the actual periods; that label is too generous.
- **Severity:** Minor. **Confidence:** High.
- **Correction:** Replace “orbital periods weren't off/ eerily close” with “the existence of two moons was a genuine prediction; the stated periods are ~30% from actual.” Update `17-P-73` from “Correct coincidence (with rounding)” to “partial coincidence: two moons correct; periods ~30% off.”

### W4-MIR-06 — Minor — Bronze Age Pervert book-review thread: “Darwin abandoned evolution,” “random mutation is invalid,” and “Lamarckism is valid via epigenetics” are false or overstated

- **Location and date:** mirror `3lkhma3mb3d24`, `3lkhmasvolt24`, `3lkhmay7vud24` (mirror `createdAt` 2025-03-16 02:36:11 UTC); external `cirnosad-bronze-age-book-analysis.pdf`, X status `1728745204860252585` (2023-11-26). Only these technical biology sentences are evaluated; the rest of the thread is out of scope.
- **Exact excerpts:** `[OBSERVED]`
  - `3lkhma3mb3d24`: “Darwinism was disproven by Darwin himself who eventually abandoned it.”
  - `3lkhmasvolt24`: “He correctly dismisses random mutation as a valid mechanism but out of the blue he attacks the Lamarckian model... which is actually valid as we have discovered in epigenetics.”
  - `3lkhmay7vud24`: “There's a signalling system indeed. DNA is not read only. It's read/write.”
- **Check:** `[OBSERVED]`/`[INFERENCE]`
  1. Darwin did not abandon evolution or natural selection; he defended descent with modification through later editions of *On the Origin of Species* and other works. Modern evolutionary biology integrates genetics, population genetics, paleontology, and comparative genomics; the claim that Darwin “disproved” or abandoned evolution is false.
  2. Random mutation is a real and major source of heritable genetic variation; mutations occur randomly with respect to fitness, and selection is non-random. “Correctly dismisses random mutation as a valid mechanism” is false as a general claim.
  3. Epigenetic inheritance (e.g., imprinting, paramutation, some transgenerational effects in model organisms) is real but does not establish the general Lamarckian inheritance of acquired characters; historians and philosophers of biology distinguish modern epigenetics from Lamarckism (e.g., *Biology & Philosophy* 2018; *Phil. Trans. R. Soc. B* 2021).
  4. DNA is replicated and transcribed; epigenetic marks can be written/read, but the genome is not generally rewritten by experience. “Read/write” is at best a metaphor for epigenetic regulation, not a claim that experience edits DNA sequence.
- **Severity:** Minor. **Confidence:** High (standard evolutionary biology); Medium on the precise scope of any epigenetic example.
- **Correction:** State that Darwin continued to defend evolution; mutation is a valid mechanism; epigenetics does not validate Lamarckian inheritance in general; clarify “read/write” as epigenetic regulation rather than sequence rewriting.

### W4-MIR-07 — Minor — “Male DNA from sex ends up in the brain / women share all their DNA in their brains” misstates the microchimerism evidence

- **Location and date:** mirror `3lckokkkvmk2i`, `3lckokn7drc2i` (2024-12-05 12:35:10 UTC; no footer in captured rows; mirror date used).
- **Exact excerpts:** `[OBSERVED]`
  - `3lckokkkvmk2i`: “after having sex with a man, genetic material *from the man* ends up in her brain.”
  - `3lckokn7drc2i`: “They share all their DNA inside their brains! [Aside: They blame this on male births, but its seen in women who have *never* given birth, but all of them have previously had sex.]”
- **Check:** `[OBSERVED]`/`[INFERENCE]`
  1. Male microchimerism—small numbers of male cells/DNA in a woman’s tissues—is real. Chan et al. (*PLOS ONE* 2012) detected Y-chromosome DNA in autopsied brain tissue from 59 women and concluded it was most likely derived from prior pregnancy with a male fetus; male microchimerism can also arise from other sources (e.g., twins, miscarriage, maternal transfer). The study did not test sexual transmission.
  2. Reuters (2024-01-22) and AAP fact checks state that the study did not find women “store” DNA from intercourse; the “all of them have previously had sex” claim is not established. “They share all their DNA inside their brains” is false: microchimerism is low-level presence of male cells/DNA, not whole-genome sharing.
- **Severity:** Minor. **Confidence:** High.
- **Correction:** Describe microchimerism as a real but low-level phenomenon most often associated with pregnancy; do not claim sexual transmission to the brain or whole-DNA sharing; note the nulliparous cases have other possible explanations and were not established as sex-related.

---

## 3. Validation of prior findings touched by this pass

| Prior ID | Verdict | Normalized severity | Confidence | Evidence / correction |
|---|---|---|---|---|
| `17-MP-10` / `17-P-33` (nuclear-sound Dirac inference; later boxcar correction) | **Partially validated** | **Medium** | High for core; Medium for later-correction credit | The original 34 dB/1.9 km inversion and Dirac/negative-time inference are unsupported (Validated). However, `17-P-33`/`17-MP-10` say the later boxcar/Sinc correction (`3l53whdjobu2s`, `3l53xcrb2432x`) “is sound and is credited.” The qualitative direction is plausible, but the same thread’s `3l53wra4fuu2s` “~50 dB over 220 m” smartphone measurement is uncalibrated/implausible and cannot establish the source spectrum. See `W4-MIR-04`. |
| `17-P-73` (inventory row, Mars/Swift moon periods) | **Partially validated** | **Minor** (inventory row; `17-MP-22` remains Medium) | High | `17-P-73` calls “10 and 21.5 hours” vs actual “7.6 and 30 hours” a “Correct coincidence (with rounding).” The two-moon prediction is a real coincidence, but 10 vs 7.65 h is +30.7% and 21.5 vs 30.3 h is −29.0%; the label should be partial coincidence. See `W4-MIR-05`. |
| `29-W3-AI-01` (DNA/ribosome/codon/junk-DNA thread) | **Validated** | **Medium** | High | Rechecked the 2022 DNA thread (`3l3l7ll4hu72c` and replies, including `3l3l7mhgshj2n`) against audit 29: the ribosome/transcription reversal, codon-context overstatement, and junk-DNA/neuronal-DNA conclusions remain as stated. No new finding duplicates `W3-AI-01`; the 2025 vaccine thread (`W4-MIR-01`) and 2024 BCM7 (`W4-MIR-02`) are distinct. |
| `17-MP-22` (Mars xenon “nuclear war only”) | **Validated** | **Medium** | High | Rechecked `3mfraji6y5w2i`, `3mfraji6y5x2i`, `3mfraji6y5y2i`; the mainstream radiogenic/escape explanation and the non-mainstream status of Brandenburg’s hypothesis remain as in `17-MP-22`. No change to severity; only the Swift-period row is corrected above. |
| `17-MP-16` / external `cirnosad-sol.pdf` | **Validated** | **Medium** | High | The 2025-04-19 Sol/plasma thread is the same claim set as `17-MP-16`; the external PDF adds ancient-color-vocabulary questions/opinions but no new testable physics model. No new finding. |

**Inventory-only prior mentions:** audit 20 classified the `3m5x22yqivs2d` vaccine cluster and the `3lkfo3gwl3222` milk/A1 cluster as technical-topic `other_technical` clusters but explicitly stated these were “not audited” (`audits/20-mirror-inventory-timeline.md` §0/§7). This pass does not claim those were previously validated; they are newly itemized as `W4-MIR-01` and `W4-MIR-02`.

---

## 4. Residual claims considered, not separately scored

| Candidate | Location | Reason not scored |
|---|---|---|
| Nuclear decay randomness / “structural model of the nucleus” | `3m3qwxfazbk2h`, `3m3qwxfb2as2h` (2025-10-22) | No quantitative model or data; a philosophical/opinion assertion against stochastic decay. Treated as `[UNVERIFIED]` opinion; no separate finding. |
| Game theory / prisoner’s dilemma thread | cluster around `3l4wcy...` (2024-09-24) | Descriptive/strategic commentary; no material quantitative error beyond ordinary simplification. |
| Just intonation / 2^19 ≠ 3^12 | `3msxxy2pmpk2q` etc. (2026-08-13) | Check passed: 2^19=524,288 and 3^12=531,441 are close; 2^(7/12)=1.4983 vs 3/2; 2^(19/12)=2.9966. No finding. |
 | External Sonnet 4.5 benchmark accusation | Thread Reader `1975157535192850814` (external-only) | Claims benchmarks were “cooked” and Opus 4.1 is superior to Sonnet 4.5; no benchmark data, version details, or logs supplied. `[UNVERIFIED]` opinion/accusation; no finding. |
 | Mars/Project Stargate historical claim | `3mfraji6z5b2i` (2026-02-26) | “They shared their results with the Soviet Union and this apparently contributed towards strategic arms reductions … dissolution of the Soviet Union.” Historical causal claim, no primary evidence; not a technical claim and not scored. |
| External “pages 152–153 removed” claim | `cirnosad-golden-thaler.pdf` (X `1932454959506952694`) | Bibliographic/archival assertion about a book scan, not a technical claim; not evaluated. |
| Placenta/milk physiology thread | `3l5d5datkuh25` etc. (2024-09-29) | Mixed social commentary with qualitative placenta/milk statements; no clear, quantifiable technical error established in this pass. |
| “Operational” radar/data-centre war-game threads | `3mh7...`, `3mgkp...` (2026-03) | Operational targeting/location content is deliberately excluded by scope; no operational detail reproduced. |

**External-only technical thread note:** the Sonnet 4.5 Thread Reader thread is the only un-itemized external technical/AI claim encountered that is not represented in the mirror; it is not scored because it is an unsupported benchmark accusation rather than a reproducible technical result. The external `cirnosad-blood-sweat-and-tears.pdf` URL returned a 14-byte placeholder, so that Thread Reader thread could not be extracted in this pass.

---

## 5. Limitations and remaining gaps

1. **Mirror selectivity:** the Bluesky JSONL is a third-party, permissioned selection of 4,181 `@cirnosad` rows (~1.3% of the X profile’s reported 328,260 tweets), not a complete X archive. Absence from the mirror is not absence from X.
2. **X access:** the full X timeline/search remains login-walled; only selected statuses/captures were available. X edit/delete history is unavailable. Dates are mirror `createdAt` except where a footer or external capture supplies the original date; footerless threads may have shifted dates.
3. **Media:** 98 rows have empty/short-marker text; images/video frames were not systematically OCRed. Some claims may exist only in images or audio. The 2024-09-27 smartphone-audio thread’s raw media was not available, so its 50 dB claim is `[UNVERIFIED]` beyond calibration/physics checks.
4. **External archive:** current GitHub listing has 108 PDFs; 17 technical PDFs were read/extracted. The archive is selective and not a substitute for the X timeline. Thread Reader’s 21 recent threads were screened; older threads were reached through the PDF archive.
5. **Primary-source limits:** the vaccine/BCM7/microchimerism/evolution/retrocausality assessments rely on published reviews, agency fact sheets, and replication studies; no new laboratory or clinical data were generated. The vaccine patent/sequence and the Huh7 study were checked against the cited patent page and author/fact-check statements, not re-sequenced from raw vaccine material.
6. **Scope/ethics:** no inference is made about the author’s identity, protected traits, mental state, private location, or intent. Personal allegations in the vaccine/Epstein thread, identity material in the Bronze Age/microchimerism threads, and operational war-game material were not used as technical evidence.

---

## 6. Primary and technical sources checked

- Mirror feed: `sources/cirnosad-bsky-posts.jsonl` (relative: `../sources/cirnosad-bsky-posts.jsonl`); claim register: `sources/cirnosad-claims.md` (relative: `../sources/cirnosad-claims.md`); prior audits: `17-mirror-physics-claims.md`–`20-mirror-inventory-timeline.md`, `23-external-x-claims.md`, `28-redteam-mirror-validation.md`–`30-redteam-provenance-validation.md`.
- GitHub thread archive: `https://github.com/cirnosad-threads/threads/tree/main/threads` (108 files at capture).
- Thread Reader: `https://threadreaderapp.com/thread/1975157535192850814.html`; `https://threadreaderapp.com/thread/1995011430429724895.html`; `https://threadreaderapp.com/thread/2001897790176460855.html`.
- Vaccine/sequence: `https://www.frontiersin.org/journals/virology/articles/10.3389/fviro.2022.834808/full`; `https://www.frontiersin.org/journals/virology/articles/10.3389/fviro.2022.914888/full`; `https://science.feedback.org/review/short-identical-gene-sequence-sars-cov-2-and-gene-sequence-patented-moderna-found-in-other-organisms-not-evidence-virus-engineered-daily-mail/`; `https://patents.google.com/patent/JP2017197545A/en`; `https://patents.google.com/patent/US9587003B2/en`; `https://www.ncbi.nlm.nih.gov/nuccore/KH664781.1`.
- Vaccine integration: `https://www.mdpi.com/1467-3045/44/3/73`; `https://factcheck.hkbu.edu.hk/home/en/fc_report_eng/22030701/`; `https://www.lunduniversity.lu.se/article/qa-covid-19-vaccine-study-gains-attention`; `https://www.aap.com.au/factcheck/a-swedish-study-did-not-say-covid-vaccine-changes-human-dna`.
- LNP/sperm dimensions: `https://web.mit.edu/braatzgroup/Udepurkar_Devos_Sagmeister_ACSNano_2025.pdf`; `https://www.nature.com/articles/s41598-023-43898-x`; `https://journals.lww.com/ajandrology/fulltext/2024/26030/normal_sperm_head_morphometric_reference_values_in.14.aspx`; `https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2025.1546290/full`.
- BCM7/A1-A2: `https://edepot.wur.nl/8139` (EFSA Scientific Report 231, 2009); `https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2022.842375/full`; `https://academic.oup.com/nutritionreviews/article/83/3/e1259/7716583`; `https://www.nutraingredients.com/Article/2009/02/09/EFSA-reveals-milk-protein-safety-conclusions`.
- Stargate/precognition: `https://www.cia.gov/stories/story/ask-molly-did-cia-really-study-psychic-powers`; `https://www.cia.gov/readingroom/document/cia-rdp96-00791r000200180006-4`; `https://irp.fas.org/program/collect/stargate.htm`; `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0033423`; `https://forrt.org/flora-replication-atlas/doi/10.1037/a0021524`; `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0335330`.
- Microchimerism: `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0045592`; `https://www.fredhutch.org/en/news/releases/2012/09/men-on-the-mind--study-finds-male-dna-in-womens-brains.html`; `https://www.reuters.com/fact-check/study-did-not-find-women-store-dna-intercourse-with-men-2024-01-22`; `https://www.aap.com.au/factcheck/male-dna-living-forever-in-women-after-sex-is-short-on-evidence`.
- Evolution/epigenetics: `https://link.springer.com/article/10.1007/s10539-018-9642-2`; `https://royalsocietypublishing.org/rstb/article/376/1826/20200120/31518/Epigenetic-inheritance-and-evolution-a-historian-s`; `https://pmc.ncbi.nlm.nih.gov/articles/PMC7875938`; `https://darwin-online.org.uk/`.
- Mars moons: `https://science.nasa.gov/mars/moons/` (Phobos mean period 7.65 h; Deimos 30.3 h).
- Acoustic propagation: ISO 9613-1; values used in `audits/18-mirror-engineering-claims.md` C-27 and `audits/28-redteam-mirror-validation.md` §5 (`18-ME-16` correction).
- External X status URLs recorded from the archive PDFs: `https://x.com/cirnosad/status/1990924809023451454` (vaccine), `https://x.com/cirnosad/status/1932478652752802000` (retrocausality), `https://x.com/cirnosad/status/2026960399934091319` (Mars), `https://x.com/cirnosad/status/1728745204860252585` (Bronze Age).

---

## 7. Final count

| Severity | New findings |
|---|---:|
| Critical | 0 |
| Major | 0 |
| Medium | 3 (`W4-MIR-01`, `W4-MIR-02`, `W4-MIR-03`) |
| Minor | 4 (`W4-MIR-04`, `W4-MIR-05`, `W4-MIR-06`, `W4-MIR-07`) |
| **Total** | **7** |

**Confidence in exhaustiveness:** Medium-High for the text-bearing mirror and the accessible external PDF archive; Low for the unread X timeline, image-only posts, and audio/video media. No new Critical/Major finding was identified in this residual pass; the prior audit’s Critical/Major core findings remain the dominant issues.
