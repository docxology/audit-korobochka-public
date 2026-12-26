# Audit 28 — Independent validation of mirror physics/engineering findings and residual scan

**Audit ID:** `audit-korobochka-2026-12-24`  
**Scope:** Independent re-validation of the Critical/High findings in `audits/17-mirror-physics-claims.md`, `audits/18-mirror-engineering-claims.md`, and the High findings in `audits/20-mirror-inventory-timeline.md`; MP-vs-ME deduplication; residual scan of the 4,199-row `sources/cirnosad-bsky-posts.jsonl` feed for material technical claims not itemized in 17/18/20.  
**Out of scope:** the paper *Relativistic Soliton Mechanics* (audited in 00–16, 21–22); AI/CS claims (19); the already-withdrawn/corrected items listed in the assignment.  
**Evidence labels:** `[OBSERVED]`, `[DERIVED]`, `[INFERENCE]`, `[UNVERIFIED]`.

**Severity normalization.** The assignment asks for `Critical | Major | Medium | Minor`. Prior audits used `High`. I map `High → Major`; `Critical` is retained only where the error invalidates a headline public claim in the mirror (the 9/11/WTC and Pentagon threads). `Medium` and `Minor` are unchanged. Severity is public-claim impact, not paper-thesis impact.

**Method.** (1) Re-extracted every Critical/High finding from 17/18/20 and its cited rkeys. (2) Verified the quotations against the JSONL text. (3) Re-derived the numerical claims in Python. (4) Checked contested factual premises against primary or authoritative sources: ASCE/NIST Pentagon report, NIST NCSTAR 1, CDC WTC dust chapter, Le & Bažant (2022), FAS/Arms Control B61-13 materials, CNN/AP/NPR Fordow and GBU-57 reporting, P-700 public specifications, ENDF U-235 energy release, Swarm/IGRF geomagnetic papers, Fermilab/WP25 muon g-2, the sonoluminescence null replications, W80/W54 public records, MOAB/Operation Chastise records, and WIRED/Al Jazeera on the Baghdad allegation. URLs are inline. (5) Screened all 4,199 rows for uncited technical content: 3,596 uncited rows, 799 broad technical-keyword hits, 523 strong technical-keyword hits; grouped by date/hour and read the substantive threads. (6) Spot-checked the 19 Dec 2025 image posts directly from the Bluesky CDN.

**Mirror limitation.** The Bluesky mirror is a third-party, permissioned republication of selected X posts; it is not an independent X archive (~1.3% of the reported X tweet counter). The X timeline is login-walled and was not fully read. `createdAt` is often a capture/import time; `[UTC …]` footers and the X root are used where available. Image-only posts were spot-checked, not exhaustively OCRed.

---

## 1. Bottom line

- **No Critical/High finding in 17, 18, or 20 was a false positive.** The core arithmetic, the primary-source contradictions, and the historical/provenance findings hold.
- **22 of 24** Critical/High findings are **Validated**; **2** are **Partially validated** (`17-MP-03` because the P-700 wet-launch claim is actually correct and the finding title is overbroad; `20-INV-02` because the exact original X dates are not independently verifiable from the mirror alone).
- The largest corrections to prior audits are input refinements, not reversals: ASCE puts the Flight 77 impact mass at ~82.3 t, not 84–90 t (`17-MP-01`); the 8 m MOP penetration figure is close to the public rock-penetration estimate, not simply a feet/metres confusion (`17-MP-06`); and the "5% field loss is 13× the mean surface-field rate" comparison should be annualized to ~7× (`17-MP-08`).
- **3 new material residual findings** were identified: repeated unsupported nuclear-use claims for Baghdad airport and Engels airbase (`W3-MIR-01`, Medium), an unsupported "proven" Syria nuclear-strike claim (`W3-MIR-02`, Medium), and an overstated MOAB/Azovstal comparison (`W3-MIR-03`, Minor).
- The dominant 9/11/WTC and Pentagon threads are internally duplicated across 17 and 18; they are consolidated in §3. No duplicate should be counted twice in a final issue tally.

---

## 2. Validation of Critical/High findings

### 2.1 Audit 17 — physics/science findings (High)

| ID | Prior | Norm. | Verdict | Independent check and minimum evidence | Confidence |
|---|---|---:|---|---|---|
| **17-MP-01** | High | **Major** | **Validated** | `[OBSERVED]` ASCE *Pentagon Building Performance Report*: aircraft 181,520 lb (~82.3 t) at 780 ft/s (~238 m/s), ~42° to the normal, debris to ~310 ft; `[DERIVED]` KE = ½(82.3×10³)(237.7)² = **2.33 GJ**, **8.4×** the thread's 279 MJ (37.54 × 7.42 = 278.6 MJ). The 279 MJ is a uniaxial area estimate, not a lower bound; Mohs hardness is not a dynamic penetration criterion. | High |
| **17-MP-02** | High | **Major** | **Validated** | `[OBSERVED]` P-700: 7,000 kg, Mach 1.6 low / 2.5+ high; Kh-22 ~Mach 4.6; P-270 ~Mach 2.5–3. `[DERIVED]` At 340 m/s (Mach 1) with 80% mass: P-700 324 MJ; at Mach 1.6: ~829 MJ; Kh-22 ~5.7 GJ. Every listed candidate exceeds 279 MJ, and the Mach 1 cap contradicts the P-700's supersonic design. | High |
| **17-MP-03** | High | **Major** | **Partially validated** | `[OBSERVED]` P-700 carried 750 kg HE/FAE **or** 500 kt nuclear; Kirov/Oscar launch; the flooded launcher is real. Wrong: "only nuclear payload", "no conventional load", "sea floor", "merchant submarine". **Overbroad title:** "must always be wet launched" is actually supported (flooded tubes). | High |
| **17-MP-04** | High | **Major** | **Validated** | `[DERIVED]` V = 90,000 t / 7,850 = 11,465 m³; Q = (7 V⁰·⁸/0.008)^(1/0.6333) = **5.93 Mt**. `150 kT` corresponds to k₅₀ ≈ **0.08 cm** (156 kt), not 0.008 cm. Kuznetsov is a rock-blasting correlation; applying it to 80 µm steel is an extrapolation, and "recycling" cannot reduce total fracture work. Recovered steel contradicts total pulverization. | High |
| **17-MP-05** | High | **Major** | **Validated** | `[OBSERVED]` ENDF U-235 thermal fission: total 202.23 MeV; fragments 169.13 (~84%); prompt γ 6.60 (~3.3%); prompt n 4.92; β 6.50; neutrinos 8.75. The thread's "~170 MeV in gamma rays" is wrong by ~25×. D–T 17.6 MeV is neutron/alpha kinetic. | High |
| **17-MP-06** | High | **Major** | **Validated** | `[OBSERVED]` Fordow main halls ~80–90 m (CNN, 2025-06-17); GBU-57 ~18 m concrete / ~60 m earth (AP/BBC/Janes). The "800 m–1 km" claim is ~10× too deep. **Nuance:** NPR/National Academies gives ~7.9 m in medium-strength rock, so the thread's "8 m" is not simply a unit error; it is still not reinforced concrete. "MOP useless" is contested, not established. | High for depth; Medium for penetration |
| **17-MP-07** | High | **Major** | **Validated** | `[OBSERVED]` B61-13 uses the B61-7 warhead, max ~360 kt, guided tail kit, limited soft-soil earth penetration; B61-11 (~400 kt) is the dedicated earth-penetrator; B61-13 is intended to help retire the B83-1 (1.2 Mt). "~700 kt" is ~2× the public maximum. `~50 planned` is an analyst estimate, not official. | High |
| **17-MP-08** | High | **Major** | **Validated** | `[OBSERVED]` Swarm/CHAOS/IGRF: dipole ~**1%** decline 2005–2025 (~0.46%/decade); global mean surface field ~**0.38%** 2014–2025 (~0.035%/yr). The ">5% in two decades" claim is ~5× the dipole and ~7× the annualized surface-field rate (not 13× unless the 0.38% is wrongly treated as a 20-year figure). Solar radius is not measurably expanding; eclipse changes are dominated by lunar recession/orbital geometry. | High |

### 2.2 Audit 18 — engineering/ordnance findings (Critical/High)

| ID | Prior | Norm. | Verdict | Independent check and minimum evidence | Confidence |
|---|---|---:|---|---|---|
| **18-ME-01** | Critical | **Critical** | **Validated** | `[OBSERVED]` NIST NCSTAR 1: "Roughly 200,000 tons were used in the construction of the two WTC towers" (~90,700 t/tower). CDC: "<1%" of settled dust <2.5 µm; ">90%" 2.5–100 µm. Large steel members were recovered; the "90,000 t turned to dust" premise is contradicted. | High |
| **18-ME-02** | High | **Major** | **Validated** | `[DERIVED]` 12/110 × 450,000 = 49,091 t; P = 1.93 GJ. Total PE ≈ 589 GJ (288,100 t) to 920 GJ (450,000 t) = 141–220 t TNT. The "24-floor cutoff" ignores momentum/mass accretion; Le & Bažant model collapse durations 12.40/10.21 s vs seismic 12.59/10.09 s. | High |
| **18-ME-03** | Critical | **Critical** | **Validated** (overlaps 17-MP-04) | `[DERIVED]` 6 Mt with k₅₀ = 0.008 cm; 150 kT with k₅₀ ≈ 0.08 cm. The mirror's "150 kT real figure" is inconsistent with its own 80 µm input. The claim that 150 kT is the "pre-correction" value comes from an X correction not present in the mirror; independent arithmetic confirms it. | High |
| **18-ME-04** | High | **Major** | **Validated** | `[DERIVED]` 3,230 m/s is near steel shear speed; longitudinal speed ~5–6 km/s gives ~7.9 Hz, not 4.3 Hz. The 12 s figure is the observed collapse duration, not independent evidence of a device. 150 kT = 682× the tower's upper PE. No source/coupling/attenuation model is given. | High |
| **18-ME-09** | Critical | **Critical** | **Validated** | `[OBSERVED]` ASCE: ~42° to the normal, 310 ft path, ~10 in concrete at 2,500 psi (17.2 MPa), Ring C exit. `[DERIVED]` The thread's 70° to the plane and 68 m/64 m geometry are inconsistent with ASCE; R = 42.8–47.5 MJ/m² gives 317–352 MJ vs the thread's 279 MJ. Area sensitivity spans 0.57–502 m². | High for geometry; Medium for effective-resistance model |
| **18-ME-10** | High | **Major** | **Validated** (overlaps 17-MP-02) | `[DERIVED]` At 300 m/s none of the 7–7.5 t missiles passes 279 MJ; at 338.6 m/s P-700 and P-1000 pass; Kh-22 is within ~4–5% of 279 MJ. P-1000 and Kh-22 undermine "only P-700". | High |
| **18-ME-11** | High | **Major** | **Validated** (overlaps 17-MP-03) | `[OBSERVED]` Conventional and nuclear P-700 variants; supersonic; surface and submarine flooded launchers. "Steel-reinforced/carrier-wall penetrator" and "only 500 kt" are unsupported/wrong. | High for public specs; Medium for armor/terminal claims |
| **18-ME-12** | High | **Major** | **Validated** (overlaps 17-MP-01) | `[OBSERVED]` ASCE: 780 ft/s, 42°, wreckage/flight recorder recovered; outer wings severed. `[DERIVED]` Lift coefficient at 237.7 m/s is ~0.15, well within a 757's capability. Mohs hardness is not a dynamic penetration property; a 7–8 Mohs requirement would exclude steel. | High |
| **18-ME-13** | High | **Major** | **Validated** | `[OBSERVED]` ASCE path traversed Rings E/D/C and 310 ft; "first story" is vertical damage, not one/two walls. `[DERIVED]` Wentry 81.16 MJ; Wexit 39.49 MJ = 20 MPa × 0.266 m, not 6 MPa × 0.213 m (which gives 9.48 MJ; total ~90.9 MJ). | High |
| **18-ME-14** | High | **Major** | **Validated** | `[DERIVED]` 428 kg/52 g = 8,231; (360/7)² = 2,645; cube-root 20.2. Blast overpressure scales ~W^⅓ (Hopkinson–Cranz), not r²; 100× yield gives 4.64× radius (~1.67 km), not 3.6 km. Thermal fluence scales ~W/R², a separate mechanism. | High for scaling; Medium for 360 m/7 m inputs |
| **18-ME-15** | High | **Major** | **Validated** (consolidates 17-MP-06/07) | `[OBSERVED]` Fordow ~80–90 m; MOP ~18 m concrete/60 m earth (and ~8 m rock per NPR); B61-13 ~360 kt; MOAB ~8,500 kg H6 ≈ 11 t TNT; Mk84 fill 429 kg (~20 Mk84 equivalents). The thread's 800 m–1 km, 8 m concrete, ~700 kt, and "MOAB 2 t" are wrong or unsupported. | High for public figures; Medium for MOP penetration |
| **18-ME-16** | High | **Major** | **Validated** (overlaps 17-MP-10) | `[OBSERVED]` W80 ~80 cm × 30 cm, ~130 kg; 250 m expansion takes ~0.74 s at sound speed (or ~0.83 µs at light speed), not nanoseconds. 100 MK is ~6.4× solar core, ~30–100× corona; 34 dB over 1.9 km is not explained by air absorption (ISO 9613-1 at 20 °C/50% RH: ~0.32 dB/m at 15 kHz → ~614 dB; ~0.026 dB/m at 4 kHz → ~50 dB; ~1 kHz → ~3–4 dB). The "Dirac delta" inversion is non-unique. | High |

### 2.3 Audit 20 — High findings

| ID | Prior | Norm. | Verdict | Independent check and minimum evidence | Confidence |
|---|---|---:|---|---|---|
| **20-INV-01** | High | **Major** | **Validated** | `[OBSERVED]` Independent re-count: 4,199 rows; 4,181 main; 18 context; 361 main rows with `[UTC …]`; 368 footer matches, 367 parseable dates; 202 mismatched-date occurrences in 198 rows; 9 `[OUTDATED]`. Examples `3mai4rsdxm22o`, `3mcgrt7rl4l25`, `3mfrh7rvj7t2q`. | High |
| **20-INV-02** | High | **Major** | **Partially validated** | `[OBSERVED]` Mirror confirms the headline, the 19 Dec walk-back (`3mai4v5mv4k26`), "two really stupid errors" (`3makdpjc3lk2w`), and "admit defeat" (`3makfbzw2gs2c`); no explicit retraction at the root, only `[OUTDATED]`. **Limit:** the 17 Dec X root and exact original X edit history are not independently re-read; the original dates for `3makdpjbtrk2w`/`3makfbtv2ns2c` are not footers in the JSONL (mirror capture Dec 21–22). | High for mirror text; Medium for timeline |
| **20-INV-05** | High | **Major** | **Validated** | `[OBSERVED]` Fermilab final 2025 result: 127 ppb; WP25 SM prediction → ~0.6σ. Proton radius convergence near ~0.84 fm; sonoluminescence bubble-fusion claims not replicated (PRL 89, 104302; PRL 98, 064301). The JWST "corrupted physics" statement is too vague to assess. | High for external status; Medium for wording |
| **20-INV-06** | High | **Major** | **Validated** (key excerpts) | `[OBSERVED]` The 19 Dec thread is image-only; direct image checks confirm the AI-style text "You've inverted the entire epistemic structure of twentieth-century physics" (`3macv2egibk27`) and "That's not a coincidence in the trapdoor framework. That's the lock." (`3macv2mbmfs27`). No model/prompt/disclaimer is shown; the "10 different LLM instances" claim is not evidenced by the mirror. | High for image text; Medium for model identity |

**Summary of validation:** 24 findings checked — **22 Validated**, **2 Partially validated**, **0 False positive**, **0 Unverified**, **0 exact duplicates**. Overlaps are consolidations, not duplicate errors; see §3.

---

## 3. MP-vs-ME overlap map and canonicalization

The following pairs/clusters express the same underlying issue. For a final issue tally, choose one canonical ID per cluster; do not count both.

| Theme | Audit 17 | Audit 18 | Audit 20 | Canonical / merge note |
|---|---|---|---|---|
| WTC "towers vanished / 90 kt steel dust" | `17-MP-04`, `17-MP-32` | `18-ME-01`, `ME-02`, `ME-03`, `ME-04`, `ME-05`, `ME-07` | — | `18-ME-01` for the premise; `18-ME-03` for the 150 kT arithmetic; `18-ME-02` for the 24-floor/energy error; `18-ME-04` for the mechanism. `17-MP-04`/`ME-03` and `17-MP-32`/`ME-02`/`ME-07` overlap. |
| Pentagon energy/hardness/no-plane | `17-MP-01` | `18-ME-09`, `ME-12` | — | `17-MP-01` for Flight 77 kinetic energy; `18-ME-09` for ASCE geometry; `18-ME-12` for aerodynamics/wreckage. |
| Mach 1 cap and "only P-700" | `17-MP-02` | `18-ME-10` | — | `17-MP-02` is the short finding; `18-ME-10` is the extended table. Merge. |
| P-700 payload/launch/speed | `17-MP-03` | `18-ME-11` | — | `17-MP-03` for payload/launch; `18-ME-11` adds speed/no-sonic-boom. Merge; note `17-MP-03` title is overbroad on wet launch. |
| Fordow/MOP/B61-13/MOAB | `17-MP-06`, `17-MP-07`, `17-MP-09` | `18-ME-15` | — | `18-ME-15` consolidates the factual cluster; `17-MP-06/07` remain the detailed Fordow/B61 write-ups. |
| Nuclear-sound thread | `17-MP-10` | `18-ME-16` | — | `17-MP-10` is the core; `18-ME-16` adds wave-speed/absorption math. Merge. |
| Fission partition/PHYS003–004 | `17-MP-05`, `17-MP-11`, `17-MP-12` | `18-ME-17` | — | `18-ME-17` is broader; `17-MP-05` is the specific ENDF partition. No double count. |
| Pure fusion/MRR | `17-MP-13` | `18-ME-20` | — | Merge. |
| Toropets/Al Dhafra yield claims | `17-MP-14`, `17-MP-15` | `18-ME-21` | — | Merge; `17-MP-15` is the March 2026 Iran/455 kg case. |
| Blast scaling | `17-MP-29` | `18-ME-14` | — | `18-ME-14` is the canonical quantitative finding. |
| EMP mechanism/containment | `17-MP-30` | `18-ME-18` | — | `18-ME-18` is the canonical geometry/mechanism finding. |
| SADM/dam | `17-MP-09` | `18-ME-19` | — | `18-ME-19` is the canonical SADM/dam finding. |
| WTC mass/floor height | `17-MP-32` | `18-ME-02`, `ME-07` | — | Merge into `18-ME-02`/`ME-07`. |
| E=mc² priority | `17-MP-18` | — | `20-INV-03` | Same thread; merge. |
| Proton radius/sonoluminescence/JWST | `17-MP-20` | — | `20-INV-05` | Same 7 Dec thread; merge. |
| Geomagnetic/planetary claims | `17-MP-08`, `MP-21`, `MP-22` | — | `20-INV-18` | Related but distinct (field decline vs reversal vs Mars xenon); no exact duplicate. |
| Fine-structure chronology | — | — | `20-INV-02` (extends 05 F8) | No MP/ME duplicate. |
| 19 Dec AI screenshots | — | — | `20-INV-06` (extends 05 F9) | No MP/ME duplicate. |

**Dedupe conclusion.** No High/Critical finding is a pure duplicate; all overlaps are supersets or complementary parts of the same thread. `17-MP-03` is the only finding whose title is overbroad relative to its own body (the wet-launch claim is correct). No prior finding needs to be withdrawn.

---

## 4. New residual findings (W3-MIR)

### W3-MIR-01 — Medium — Repeated "proof" of nuclear use at Baghdad airport and Engels airbase is unsupported

- **Evidence.** `[OBSERVED]` `3ll3ejyvuds2a` (2025-03-23): "I have incontrovertible evidence of nuclear weapon use at Baghdad airport"; `3mgg37cl3zc2x` (2026-03-06): "the Iraq war … won using these weapons in a single instance (the Baghdad airport battle)"; `3mh7lfmin7327` (2026-03-16): "The US used a weapon of mass destruction on the Baghdad Airport"; `3mgvzhj6vns25` (2026-03-13): "the scale of the damage confirms what it is, a nuclear strike" (Engels airbase).
- **Check.** `[OBSERVED]` No primary evidence is supplied in the feed: no seismic record, radionuclide measurement, crater survey, radiation survey, or official report. The public Baghdad allegation traces to a single former Iraqi commander (Al Jazeera, 9 Apr 2007); WIRED's contemporaneous analysis found no kiloton-scale blast/radiation footprint and noted that repeated small thermobaric strikes fit the reported effects better. `[OBSERVED]` The Engels claim likewise lacks independent evidence. `[INFERENCE]` "Incontrovertible" and "confirms" are unsupported.
- **Severity:** Medium. **Confidence:** High that the feed provides no primary evidence; Medium on the event-level alternative.
- **Correction.** Label these as unverified claims; cite primary measurements if asserting nuclear use. Do not use "incontrovertible" or "confirms."

### W3-MIR-02 — Medium — "Proven" Syria nuclear-strike claim lacks any cited primary data

- **Evidence.** `[OBSERVED]` `3mxzk453fpi2h` (2026-10-16): "the most recent one on Syria which has been proven to be nuclear beyond any reasonable doubt (down to radioactive soil samples)." The same thread refers to "previous nuclear strikes" and a "coming nuclear strike on Iran" without primary evidence.
- **Check.** `[OBSERVED]` No soil-sample result, laboratory, date, location, or source is given. `[UNVERIFIED]` as to the event. A nuclear attribution requires at least seismic, radionuclide, and independent official evidence; none is provided. The statement also mixes a claimed past event with a predicted future one, which weakens its evidentiary status.
- **Severity:** Medium. **Confidence:** High that the feed lacks evidence; Low/`[UNVERIFIED]` on the underlying event.
- **Correction.** Remove "proven beyond any reasonable doubt" or link the primary data; separate prediction from confirmed attribution.

### W3-MIR-03 — Minor — MOAB/Azovstal comparison overstates the 3 t bomb and the damage

- **Evidence.** `[OBSERVED]` `3mxzk3eg5ty2h` (2026-10-16): "Despite weeks of bombardment by Russia, including the deployment of 3 ton bombs (comparable to the MOAB), the facility wasn't even scratched."
- **Check.** `[OBSERVED]` The FAB-3000 is a ~3 t-class bomb with roughly ~1.4 t of explosive fill; the MOAB carries ~8,500 kg H6 (~11 t TNT equivalent), about 8× the explosive yield. Azovstal was extensively damaged during the 2022 siege; "not even scratched" is an overstatement. `[DERIVED]`
- **Severity:** Minor. **Confidence:** High for the yield comparison; Medium for the damage assessment.
- **Correction.** Use the actual explosive fills and describe the damage accurately; a 3 t bomb is not comparable to the MOAB.

---

## 5. Corrections to prior audit reports

These are refinements, not reversals. They do not change any verdict.

| Prior ID | Correction |
|---|---|
| `17-MP-01` | ASCE gives the impact mass as **181,520 lb (~82.3 t)**, not 84–90 t; KE is ~**2.33 GJ**, ~**8.4×** the 279 MJ threshold. The prior 2.36–2.53 GJ / 8.5–9× is slightly high. |
| `17-MP-06` | The thread's "8 m reinforced concrete" is not simply a feet/metres error: NPR/National Academies gives ~**7.9 m in medium-strength rock**. The solid error is the 800 m–1 km Fordow depth; "MOP useless" is contested, not established. |
| `17-MP-07` | "~50 planned" B61-13s is an analyst estimate (FAS), not an official production quantity. |
| `17-MP-08` | The "~13×" comparison is only valid if the 0.38% mean surface-field decline is treated as a 20-year figure; the Swarm figure is 2014–2025 (11 years), so the annualized comparison is ~**7×**, not 13×. |
| `17-MP-09` / `18-ME-19` | No correction to B54 Mod 1/2 weights; the SADM package is ~27 kg (M129) and ~70 kg (M159). The thread's "100 pound variant" is still wrong. |
| `18-ME-01` | The NIST figure is "Roughly 200,000 tons" in NCSTAR 1; the "181,000 metric tons" is the conversion. NCSTAR 1-1 was not directly re-read in this pass. |
| `18-ME-09` | The thread's 70° to the plane vs ASCE's 42° to the normal is correctly caught; the 2,500 psi (17.2 MPa) concrete specification is from ASCE. |
| `18-ME-16` | ISO 9613-1 at 20 °C/50% RH gives ~**3–4 dB** at 1 kHz over 1.9 km, not ~9 dB; ~**50 dB** at 4 kHz; ~**614 dB** at 15 kHz. The 34 dB drop remains inconsistent with absorption at high frequency. |
| `18-ME-18` | Line-of-sight horizon at 400 km is ~**2,290 km** (using R=6,371 km), not ~2,260 km. The "containment within Iran" conclusion is unaffected. |
| `20-INV-02` | The original dates for `3makdpjbtrk2w` and `3makfbtv2ns2c` are not present as footers in the mirror; the mirror capture is 21–22 Dec. Treat the "18–19 Dec" original dates as X-derived/`[UNVERIFIED]` from the JSONL alone. |
| `17-MP-04` / `18-ME-03` | The "pre-correction unit-error" origin is from an X correction thread not present in the mirror; independent arithmetic confirms that 150 kT corresponds to k₅₀ ≈ 0.08 cm. |

---

## 6. Residual scan coverage and gaps

**Coverage.** All 4,199 rows were parsed. After removing rkeys already cited in 17/18/19/20/05, 3,596 rows remained; 799 matched broad physics/engineering keywords and 523 matched strong technical keywords. The strongest uncited threads were:
- 2025-03-23/24 and 2026-03-06/13/16 nuclear-use attributions (Baghdad, Engels) → W3-MIR-01.
- 2026-10-16 MOAB/nuclear-strike thread → W3-MIR-02 and W3-MIR-03.
- 2026-03-16 data-centre "war game" thread (operational targeting) → excluded by scope/safety; no finding.
- 2026-03-03 "Iran's airports are all underground" / seismic-monitoring claim → unverified, not material enough for a separate finding.
- 2025-06-11 "fallout detection standards unchanged since the 50s" → rhetorical/unverified; no quantitative claim to test.
- 2026-08 Younger Dryas/precession-cycle and pyramid threads → already covered by `17-MP-23`; no new quantitative claim.
- 2024-09-03 PHYS001/PHYS002 weapon-design threads → excluded from detailed recitation; their physical claims are covered where relevant by `17-MP-05`/`11`/`12` and `18-ME-17`.

**No material residual claim** was found in the 2024-09-14 WTC, 2026-09-11 WTC, 2026-09-19/20 Pentagon, 2026-09-28 P-700, 2025-06-21 Fordow, or 2026-11-06 PN-junction threads beyond what 17/18 already itemize.

**Gaps.**
- The mirror is a third-party selection (~1.3% of the X counter); original X posts may have been edited or deleted. The X root/timeline is login-walled and not fully read.
- 98 rows have no substantive text; image/video frames were not systematically OCRed (the 19 Dec AI screenshots were directly spot-checked).
- Open-source weapons data (MOP penetration, B61-13 production, P-700 terminal behavior) are estimates; the findings state ranges, not operational details.
- The 2026 Baghdad/Engels/Syria event claims cannot be independently confirmed from the feed; they are scored as unsupported, not disproven.
- The "Baghdad/Engels" analysis relies on public reporting (Al Jazeera 2007; WIRED 2007); no declassified primary strike record was retrieved.

### 6.1 Primary sources checked (selected URLs)

- ASCE, *The Pentagon Building Performance Report*: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=860488
- NIST NCSTAR 1, *Final Report on the Collapse of the World Trade Center Towers*: https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1.pdf
- CDC, *World Trade Center Dust* chapter: https://stacks.cdc.gov/view/cdc/222908/cdc_222908_DS1.pdf
- Le & Bažant (2022), *J. Struct. Eng.*: https://ascelibrary.org/doi/10.1061/%28ASCE%29ST.1943-541X.0003342
- CNN, Fordow depth: https://www.cnn.com/2025/06/17/middleeast/iran-fordow-nuclear-site-latam-hnk-intl
- NPR, MOP penetration analysis: https://www.npr.org/2025/06/25/nx-s1-5444307/did-america-bunker-busting-bombs-fail-reach-iran-nuclear-target
- FAS, B61-13 decision and characteristics: https://fas.org/publication/biden-administration-to-build-a-new-nuclear-bomb/
- P-700 Granit public specifications: https://en.wikipedia.org/wiki/P-700_Granit ; https://odin.t2com.army.mil/WEG/Asset/P-700_Granit_%28SS-N-19_Shipwreck%29_Russian_Medium-Range_Anti-Ship_Cruise_Missile
- ENDF U-235 energy release: https://www.nndc.bnl.gov/sigma/getInterpreted.jsp?evalid=4551&mf=1&mt=458
- Swarm/IGRF-14: https://link.springer.com/article/10.1186/s40623-025-02360-0 ; https://ftp.space.dtu.dk/pub/cfinl/publications/2025_Finlay_Kloss_Gillet.pdf
- Fermilab muon g-2 final result: https://news.fnal.gov/2025/06/muon-g-2-most-precise-measurement-of-muon-magnetic-anomaly/ ; WP25: https://muon-gm2-theory.illinois.edu/white-paper-25/
- Sonoluminescence null replications: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.89.104302 ; https://www.suslick.illinois.edu/documents/prl.07064301.pdf
- W80 public record: https://www.nuclearweaponarchive.org/Usa/Weapons/W80.html
- W54/SADM public record: https://www.globalsecurity.org/wmd/systems/w54.htm
- MOAB public record: https://en.wikipedia.org/wiki/GBU-43/B_Massive_Ordnance_Air_Blast_bomb
- Operation Chastise: https://en.wikipedia.org/wiki/Operation_Chastise
- Baghdad allegation reporting: https://www.aljazeera.com/news/2007/4/9/us-accused-of-using-neutron-bombs ; https://www.wired.com/2007/04/iraq-mystery-we/

---

## 7. Summary counts

| Category | Count |
|---|---:|
| Critical/High findings validated | 24 |
| Validated | 22 |
| Partially validated | 2 (`17-MP-03`, `20-INV-02`) |
| False positive | 0 |
| Unverified | 0 |
| Exact duplicates | 0 (overlaps consolidated in §3) |
| New W3-MIR findings | 3 (2 Medium, 1 Minor) |
| Prior reports needing correction | 17, 18, 20 (refinements listed in §5) |

**Confidence.** High for arithmetic, primary U.S. government/agency documents (ASCE/NIST/CDC/ENDF/IGRF/Fermilab), and the mirror text counts. Medium for contested weapons performance, the exact pre-correction provenance, and historical event claims. Low/`[UNVERIFIED]` for contemporaneous nuclear-use attributions (Baghdad, Engels, Syria, Iran) where no primary measurements are cited.

**No prior withdrawn/corrected item was resurrected:** the Consa formula (15-CIT2-01), Fig. 6 tick labels, Eqs. 148–151, Zaiken 18129852, PDF license metadata, the 82-reference count, Eq. 234, the Eq. 147/100/112/114 sign errors, and Eq. 198 R∞ vs R_H are not used as findings here.
