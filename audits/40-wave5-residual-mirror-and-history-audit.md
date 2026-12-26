# 40 — Wave-5 Residual Mirror, Biomedical, and History Audit

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 5 — residual mirror review)  
**Audit date:** 2026-12-25. **Scope:** the 4,199-row Bluesky mirror and external thread archive beyond the clusters already audited in audits 17–20, 28–30, 34, and 37; targeted review of previously “inventoried but not audited” technical clusters and residual uncited rows.  
**Method:** independent JSONL parse; rkey-level cited-coverage comparison against all prior audit reports; technical-keyword cluster screen; full reads of the 2024-09-02 vaccine thread, 2024-09-29 lactation thread, and 2024-09-03 Pacific-war thread; web verification of factual claims.  
**Evidence labels:** `[OBSERVED]` mirror text quoted; `[DERIVED]` arithmetic/logical consequence; `[INFERENCE]` calibrated judgment; `[UNVERIFIED]` inaccessible/not established.

---

## 1. Bottom line

- **3 new Wave-5 findings** are recorded: **1 Medium (`W5-MIR-01`)** and **2 Minor (`W5-MIR-02`, `W5-MIR-03`)**. No new Critical or Major mirror finding was found.
- The new findings come from two previously uninspected clusters (the 2024-09-02 vaccine thread and the 2024-09-29 lactation/anatomy thread) and one historical aside in the 2024-09-03 Pacific-war thread.
- **Coverage:** 4,199 JSONL rows; 4,181 main-account rows + 18 context rows; 3,444 rows have no rkey citation in any prior audit. 158 technical-keyword clusters were screened in this pass; the high-risk uncited clusters read in full produced the three findings above. The remaining candidate clusters were either already audited under a representative rkey, non-technical rhetoric/identity/opinion, or unverified without a testable quantitative claim.
- The prior Wave-4 conclusions are unchanged: the mirror is a selective third-party republication (~1.3% of the X counter), not independent corroboration; the full X timeline remains login-walled.

---

## 2. New findings

### W5-MIR-01 — Medium — 2024 vaccine thread repeats false nuclear/neuronal and autoimmune claims

**Location and date:** mirror `3l37ihpojxz2q`, `3l37ihqrxjm2x`, `3l37ihquoi327`, `3l37ihqxfx22o` (2024-09-02 23:50:33–23:50:35 UTC). This is a **different, earlier thread** from the 2025-11-19 vaccine thread audited as `W4-MIR-01`.

**Exact excerpts (`[OBSERVED]`):**
- `3l37ihpojxz2q`: “if you were unlucky and didn't get a saline shot (30% chance in some places), the lipid nanoparticles went into your blood stream and ended up in all parts of your body.”
- `3l37ihqrxjm2x`: “they entered the nucleus of many cells and turned them into factories churning out deadly spike proteins -- without the ability to every turn it off without the cell dying. Enough of those cells were neurons? you're f**ked because the immune system doesn't attack 'em!”
- `3l37ihquoi327`: “the constant exposure to this antigen trains your immune system to tolerate it with IgG4-RD inflammation response. The flip side of the coin is the body will then attain cytokinopathy against your own organ. That is, reject it as if it was a donated organ.”

**Check (`[OBSERVED]`/`[DERIVED]`):**
1. **Cell nucleus / DNA:** The EMA, RIVM, and CDC explain that mRNA vaccine material stays in the cytoplasm and does not enter the cell nucleus or alter DNA. The claim that mRNA “entered the nucleus of many cells” is chemically/biologically false as a mechanism.
2. **Neurons/spike-protein persistence:** The mRNA is transient; the “deadly spike proteins” and neuron-infection claim is unsupported. Reviews of SARS-CoV-2 vaccination and neuroimmunological disease find no established causal link between spike antigen and autoimmune neurological disease; the cited “immune system doesn't attack neurons” framing is not evidence for a vaccine mechanism.
3. **IgG4:** Repeated mRNA vaccination can increase spike-specific IgG4 as a fraction of anti-spike IgG (Irrgang et al., *Science Immunology* 2023; later studies). This is a real immunological observation, but it does not establish IgG4-related disease (IgG4-RD), “cytokinopathy,” or organ rejection; the cited claims jump from class-switch correlation to clinical disease without evidence.
4. **“30% saline”:** no source or distribution data is supplied; the figure is `[UNVERIFIED]` and unsupported by the linked post.

**Severity:** **Medium** — multiple false/unsupported biomedical claims in a public thread; does not by itself overturn the paper's physics claims. **Confidence:** high on the nucleus/cytoplasm error and the unsupported clinical leaps; medium-high on the IgG4/clinical interpretation.  
**Correction:** state that mRNA vaccines deliver mRNA to the cytoplasm, not the nucleus; do not claim DNA alteration, neuronal infection, IgG4-RD, or organ rejection; distinguish the observed IgG4 class-shift correlation from clinical disease.

**Relationship:** extends `W4-MIR-01` (2025 thread) with an earlier 2024 thread; no duplicate of the prior finding.

---

### W5-MIR-02 — Minor — Lactation anatomy: “20 alveoli” conflates lobes and alveoli

**Location and date:** mirror `3l5d5dfifzb2l` (2024-09-29 21:32 UTC), within the “Red vs White species, Part 3” thread. Only the anatomical claim is scored; the ideological/identity content is out of scope and not reproduced.

**Exact excerpt (`[OBSERVED]`):** “The mammary glands consist of 20 alveolus. These are like little pipettes, which are actuated by the nervous system when baby suckling is detected.”

**Check (`[OBSERVED]`):** The adult human breast contains **15–20 lobes** of glandular tissue, each divided into lobules containing many **alveoli** (SEER Training Modules; OpenStax *Anatomy and Physiology*; PMC review). There are millions of alveoli, not 20. “20 alveoli” is wrong by orders of magnitude; “20 lobes” would be approximately correct. The surrounding claim that milk is not directly connected to maternal blood is broadly correct at the gross anatomical level.

**Severity:** **Minor** (anatomical terminology/count error). **Confidence:** high.  
**Correction:** “15–20 lobes, each with many alveoli.”

---

### W5-MIR-03 — Minor — “US had no more nuclear bombs after Nagasaki” is false

**Location and date:** mirror `3l37jxj72ab2i` (2024-09-03 00:17:17 UTC), in the Pacific-war thread `3l37jxddxvr2i`–`3l37jxj72ab2i`. The surrounding text is historical/geopolitical commentary; only the factual bomb-stockpile claim is scored.

**Exact excerpt (`[OBSERVED]`):** “If only the Russians knew that the US had no more nuclear bombs after Nagasaki, history would be different.”

**Check (`[OBSERVED]`/`[SEARCH]`):** Los Alamos National Laboratory's history (“A Tale of Two Bomb Designs”) states that a third bomb was forthcoming after Nagasaki; National Geographic's history of the end of the war likewise documents that the “no more bombs” claim is a persistent myth. The United States had a third Fat Man unit/assembly in preparation and an ongoing production pipeline; it was not “out of bombs.” The later claim that Japan and the USSR never signed a formal peace treaty is separately true as a technical matter.

**Severity:** **Minor** (historical factual error in a public thread). **Confidence:** high.  
**Correction:** “The US had a third bomb in preparation after Nagasaki; ‘no more bombs’ is a myth.”

---

## 3. Residual cluster coverage and dispositions

| Cluster / date | Previously covered? | Disposition in Wave 5 |
|---|---|---|
| 2024-09-02 23:50 vaccine thread (`3l37ih...`) | Inventory only; not audited (`audits/20` §7) | **W5-MIR-01** new Medium. |
| 2024-09-29 21:32 lactation thread (`3l5d5d...`) | Not audited | **W5-MIR-02** new Minor; remaining ideological content excluded. |
| 2024-09-03 00:17 Pacific-war thread (`3l37jx...`) | Not audited | **W5-MIR-03** new Minor for bomb-stockpile claim; other historical/political assertions not scored. |
| 2024-09-07 DNA thread (`3l3l7l...`) | Audited `W3-AI-01` | Confirmed; uncited subposts are same thread; no new finding. |
| 2024-09-18/20 nuclear-weapons threads (`3l4fj...`, `3l4kh...`) | Audited 17/18 (PHYS003/004) | Confirmed; no new finding. |
| 2024-09-03 PHYS001/002 (`3l3bn...`, `3l3br...`) | Audited 17/18 | Confirmed; no new finding. |
| 2024-09-30 genetics thread (`3l5dkq...`) | Not individually audited | Chromosome/mtDNA/Y-lineage statements checked; standard/incomplete but no clear false technical claim scored. |
| 2025-07-04 Descartes thread (`3lt62...`) | Not individually audited | Biographical/historical narrative; no new testable quantitative claim scored; historical details remain secondary-source-dependent. |
| 2025-09-16 AI economics thread (`3lywc...`) | Audited 19 (`MA-01/02/04/12/18`) | Confirmed; uncited rows are the same thread; no new finding. |
| 2025-10-22 Bohm/nuclear-randomness thread (`3m3qwx...`) | Not audited | Mostly autobiographical/opinion; “randomness hypothesis … structural model of nucleus” is not a testable claim in the posts; not scored. |
| 2026-02-24 internet-history thread (`3mflff...`) | Partially covered (audit 19 context) | Historical narrative; no clear technical error scored. |
| 2026-08-03 future-of-mathematics thread (`3ms6pi...`) | Audited 19 (`MA-07`, `MA-19`) | Confirmed; no new finding. |
| 2026-08-11 consciousness/anesthesia thread (`3msrs...`) | Not audited | Philosophical/opinion; no testable quantitative claim scored. |
| 2026-08-12 Moon/Earth numerology (`3msu57...`) | Related to `17-MP-23` | Numerology/approximate coincidences; not scored as new technical finding. |
| 2026-12-13 AI101/ML thread (`3n4j...`) | Audited 19/29 (`W3-AI-02/05`) | Confirmed; no new finding. |
| 2025-06-11/2025-06-29 retrocausality/Galileo | Audited 17/34 (`W4-MIR-03`, P-57) | Confirmed; no new finding. |

**Coverage note:** “Uncited” means no audit file cites that exact rkey; many uncited posts belong to a thread already audited under its root/representative rkeys. The 2024-09-02 vaccine and 2024-09-29 lactation threads had been explicitly left unaudited in audit 20; Wave 5 closes those gaps.

---

## 4. Limitations

- The full X timeline is login-walled; the mirror is a selective third-party republication; absence from the mirror is not absence from X.
- The mirror is text-majority; image-only/video posts were not systematically OCRed.
- Many threads contain identity-based, ideological, or political rhetoric that is out of scope; only testable technical/factual claims were scored.
- Web verification is based on authoritative public summaries and reviews; no new laboratory or clinical data were generated.
- No personal identity, protected-trait, private-location, mental-state, or intent inference is made.
