# Audit 17 — Non-paper physics/science claims in the @cirnosad Bluesky mirror

**Audit date:** 2026-12-24 (America/Los_Angeles)  
**Artifact:** Bluesky mirror `@cirnosad.bsky.social` (`https://bsky.app/profile/cirnosad.bsky.social`), captured feed `sources/cirnosad-bsky-posts.jsonl` (4,199 posts, 2024-09-01 through 2026-12-13).  
**Explicitly out of scope / not duplicated:** claims about *Relativistic Soliton Mechanics* already audited in `audits/05-cirnosad-technical-claims.md` (fine-structure model, `8/e^7`, Compton frequency, photons/Bell, Schrödinger/Klein–Gordon/Dirac scope, “all QM”, “zero new physics”, correction timeline, LLM validation). This audit covers the **non-paper physics/science claims** in the mirror feed.  
**Evidence labels:** `[OBSERVED]` directly quoted/seen in the captured post or a primary source; `[DERIVED]` independent calculation/logic; `[INFERENCE]` judgment; `[UNVERIFIED]` inaccessible or not independently checkable.  
**Dates:** UTC from the Bluesky JSON. Mirror URLs use the pattern `https://bsky.app/profile/cirnosad.bsky.social/post/<rkey>`.  
**Quote accuracy vs truth:** the item table separates “quote is accurately reproduced from the mirror” from “the technical content is correct.”  
**Editorial constraint:** posts in this feed contain political, religious, and identity-directed content. Only minimum technical excerpts are quoted; no identity, protected-trait, or mental-state inference is made, and no operational weapons-design guidance is supplied.

---

## 0. Source key

| Key | URL | Use |
|---|---|---|
| Bsky-feed | https://bsky.app/profile/cirnosad.bsky.social | mirror profile; third-party republication, not independent |
| JSONL | `sources/cirnosad-bsky-posts.jsonl` | 4,199 posts; fields `uri`, `createdAt`, `text`, `reply` |
| NIST-CODATA | https://physics.nist.gov/cuu/Constants/Table/allascii.txt | CODATA 2022 constants |
| NNDC-fission | https://www.nndc.bnl.gov/sigma/getInterpreted.jsp?evalid=4551&mf=1&mt=458 | ENDF energy partition for U-235 fission |
| Hyperphysics-U235 | https://hyperphysics.phy-astr.gsu.edu/hbase/NucEne/U235chn.html | fission energy partition table |
| Rutherford-1934 | https://royalsocietypublishing.org/rspa/article/144/853/692/3593/Transmutation-effects-observed-with-heavy-hydrogen | Oliphant, Harteck & Rutherford, *Proc. R. Soc. A* 144, 692 (1934) |
| Nature-1934 | https://www.nature.com/articles/133413a0 | preliminary D–D note |
| W80 | https://www.nuclearweaponarchive.org/Usa/Weapons/W80.html | W80 dimensions/yield |
| Fordow-CNN | https://www.cnn.com/2025/06/18/middleeast/us-iran-pandoras-box-intl | Fordow depth ~80–90 m |
| Fordow-CSIS | https://www.csis.org/analysis/options-targeting-irans-fordow-nuclear-facility | Fordow ~80 m |
| Fordow-NYT | https://www.nytimes.com/interactive/2025/06/20/world/middleeast/iran-nuclear-fordo-bunker-buster-bomb.html | estimates 80–110 m; “half mile” outlier |
| MOP-GlobalSecurity | https://www.globalsecurity.org/military/systems/munitions/mop-specs.htm | GBU-57 specs and unit caveat |
| MOP-Wikipedia | https://en.wikipedia.org/wiki/GBU-57A/B_MOP | 60 ft concrete / 200 ft earth figures |
| B61-FAS | https://fas.org/publication/biden-administration-to-build-a-new-nuclear-bomb/ | B61-13 = B61-7 warhead, 360 kt; not dedicated EPW |
| B61-AF | https://www.airandspaceforces.com/weapons/b61/ | B61 family, B61-11 EPW |
| P700-Wikipedia | https://en.wikipedia.org/wiki/P-700_Granit | 750 kg conventional or 500 kt nuclear; Mach 1.6–2.5 |
| P700-GlobalSecurity | https://www.globalsecurity.org/military/world/russia/ss-n-19.htm | flooded inclined launchers; surface/submarine |
| P700-ODIN | https://odin.t2com.army.mil/WEG/Asset/P-700_Granit_%28SS-N-19_Shipwreck%29_Russian_Medium-Range_Anti-Ship_Cruise_Missile | launch platforms |
| Flight77-NTSB | https://www.ntsb.gov/about/Documents/Flight_Path_Study_AA77.pdf | ~530 mph impact |
| Pentagon-BPR | https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-LPS112213/pdf/GOVPUB-D-PURL-LPS112213.pdf | ~780 ft/s; ~42° path; ~270 ft penetration; column damage |
| MOAB-GlobalSecurity | https://www.globalsecurity.org/military/systems/munitions/moab.htm | 8,500 kg H6; ~11 t TNT |
| SADM-Wikipedia | https://en.wikipedia.org/wiki/Special_Atomic_Demolition_Munition | W54 fission; 10 t–1 kt |
| W54-Wikipedia | https://en.wikipedia.org/wiki/W54 | B54 Mod 1/2; fission |
| Chastise-IWM | https://www.iwm.org.uk/history/second-world-war/bombing/dambusters | five aircraft dropped before Möhne breach |
| EarthField-ESA | https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/futureeo/swarm/swarm-probes-weakening-of-earth-s-magnetic-field | ~9% over 200 years |
| EarthField-Finlay2025 | https://backend.orbit.dtu.dk/ws/portalfiles/portal/415269010/1-s2.0-S0031920125001414-main.pdf | Swarm 2014–2025 |
| EarthField-GFZ | https://www.gfz.de/en/section/geomagnetism/topics/sources-of-the-earths-magnetic-field/core-field | up to 3.6% regional 2015–2025 |
| EarthField-FactCheck | https://factchecked.science/field-loss-projections/ | dipole −1.0% 2005–2025; surface −0.38% 2014–2025 |
| GreenFlash-SDSU | https://aty.sdsu.edu/explain/explain.html | standard refraction/dispersion/scattering account |
| GreenFlash-RS | https://royalsocietypublishing.org/rspa/article/126/801/311/2692/Normal-atmospheric-dispersion-as-the-cause-of-the | Rayleigh 1929 dispersion account |
| Tetrachromacy-Newcastle | https://research.ncl.ac.uk/tetrachromacy/thescience/ | 12% carriers; functional prevalence unknown |
| Tetrachromacy-Jordan | https://pubmed.ncbi.nlm.nih.gov/20884587/ | 1/24 carriers showed tetrachromatic behavior |
| Mars-Xe-Review | https://mdpi-res.com/d_attachment/geosciences/geosciences-10-00439/article_deploy/geosciences-10-00439-v2.pdf | 129Xe/132Xe ~2.5; radiogenic 129I + loss |
| Mars-Impact2024 | https://www.science.org/doi/10.1126/sciadv.adm9921 | impact-driven atmospheric loss |
| Mars-Brandenburg | https://arc.aiaa.org/doi/10.2514/6.2023-4772 | non-mainstream LPARE hypothesis |
| Sun-NASA | https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html | Sun radius 696,000 km / 432,690 mi; diameter 865,000 mi |
| Eclipse-Planetary | https://www.planetary.org/articles/an-exquisite-cosmic-coincidence | ~400:1 size/distance coincidence; not exact |
| Eclipse-NASA | https://spaceplace.nasa.gov/total-solar-eclipse/en/ | Moon recession ~3.8 cm/yr |
| PN-ChenmingHu | https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch4-1.pdf | φ_bi formula; not equal to E_g/q |
| Einstein-SEP | https://plato.stanford.edu/entries/equivME/ | 1905 derivation; circularity charge assessed |
| Poincare-arXiv | https://arxiv.org/abs/1204.6575 | Poincaré/ Einstein priority reconstruction |
| Sutcliffe-2005 | https://doi.org/10.1039/b509723c | molecular structure without clamped nuclei |
| BubbleFusion-PRL | https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.89.104302 | null replication of bubble fusion |
| ProtonRadius-CODATA | https://pml.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf | CODATA 2018 r_p = 0.8414 fm |
| DU-WHO | https://www.who.int/teams/environment-climate-change-and-health/radiation-and-health/environmental-exposure/depleted-uranium | DU weakly radioactive heavy metal; no convincing congenital-malformation association |
| G-Bounds | https://www.aanda.org/articles/aa/full_html/2021/03/aa39893-20/aa39893-20.html | \|Ġ/G\| ≲ 5×10⁻¹⁴ yr⁻¹ |
| WTC-Mass-Urich | https://www.journalof911studies.com/volume/200703/GUrich/MassAndPeWtc.pdf | WTC1 ~288,100 t calculated; popular 500,000 short tons |
| Challenger-DM63 | https://www.rheinmetall.com/en/products/tracked-armoured-vehicles/challenger | Challenger 2 L30A1 rifled; Challenger 3 L55A1 smoothbore |
| WMAP-CMB | https://wmap.gsfc.nasa.gov/universe/bb_tests_cmb.html | CMB predictions and discovery history |

---

## 1. Bottom line

**Overall verdict: the mirror’s non-paper physics content combines a largely sound introductory nuclear-weapons/explosions course (PHYS001–PHYS004B, 2024) with a recurring pattern of overconfident forensic physics, misapplied formulas, and fringe historical/numerological claims in 2025–2026. Several headline quantitative claims are wrong by factors of 2–10 or rest on an erroneous factual premise.**

1. **The Pentagon “only P-700 could have done it” calculation (Sep 2026) is physically reversed.** The claimed 279 MJ penetration threshold is ~8× *below* a Boeing 757’s kinetic energy at the officially reported 530 mph (~2.33 GJ, 8.4×; W3 correction using ASCE 181,520 lb / 780 ft/s), and the Mohs-hardness argument is not a valid penetration criterion. The result only exists because the thread arbitrarily caps missiles at Mach 1 (`P-104`), contradicting the P-700’s own supersonic speed, and because it misstates the P-700 payload and launch modes (`MP-01`–`MP-03`).
2. **The WTC “150 kT acoustic dust” thread (Sep 2024) contains correct arithmetic inside an invalid model.** The Kuznetsov blasting equation does yield ~6 MT for the stated inputs, and 1.94 GJ follows from a one-story 4 m drop, but applying a rock-blasting fragmentation formula to 80 µm steel dust is a multi-order extrapolation; the 150 kT “real figure” is an arbitrary ~40× reduction; and recovered steel debris contradicts the “90,000 t of steel turned to dust” premise (`MP-04`).
3. **Several core nuclear-physics teaching statements are wrong.** U-235 fission releases ~200 MeV, but only ~7 MeV (~3.5%) is prompt gamma; ~168 MeV (~84%) is fission-fragment kinetic energy, not “~170 MeV in the form of gamma rays” (`MP-05`). The fusion thread likewise contradicts itself on gamma-ray energy and calls Li-6/Li-7 neutron reactions “fission.”
4. **The Fordow/MOP/B61-13 thread (Jun 2025) rests on a 10× depth error.** Fordow’s enrichment halls are generally estimated at ~80–90 m below the mountain, not 800 m–1 km. GBU-57 public penetration figures include ~18 m of concrete or ~60 m of earth; the thread’s “8 m reinforced concrete” is not simply a unit error, because NPR/National Academies gives ~7.9 m in medium-strength rock — but that is still not reinforced concrete, and “MOP useless” is contested. B61-13 is a ~360 kt guided gravity bomb (FAS analyst estimate ~50 planned, not official), not a ~700 kt hardened earth-penetrator; that role belongs to B61-11 (`MP-06`, `MP-07`).
5. **Clear quantitative errors appear in widely repeated safety/astronomy claims.** MOAB is ~11 t TNT, not ~2 t; SADM/W54 is fission, not thermonuclear; Earth’s dipole has declined ~1% over two decades (~0.38% mean surface field 2014–2025), not “more than 5%”; annualized, the surface-field rate is ~7× the observed decline (not 13× unless the 0.38% is wrongly treated as a 20-year figure); the Sun’s *diameter* is ~864,000 mi, not its radius (`MP-08`–`MP-10`).
6. **Pseudophysical and historical-fringe claims recur without support:** G “neither constant nor independent”; Electric-Universe z-pinch stars/Birkeland dark matter; nuclear war on Mars; pyramid–c–Moon–Sun numerology; Einstein “clearly plagiarizing” with a circular 1905 derivation; Lemaitre inventing the CMB to fight quasi-steady-state; JWST “defeating” the Big Bang; sonoluminescence “breaking” the chemistry/nuclear boundary; “QM fails at the many-body stage.”
7. **Some errors are acknowledged and corrected in-thread.** The nuclear-sound thread corrects a Dirac-delta claim to boxcar/Sinc for conventional bombs; the March 2025 forensic thread explicitly retracts its plume-drift model. These corrections are noted as positive counter-evidence to a purely dogmatic pattern.

---

## 2. Coverage, method, and exclusions

**Method.** All 4,199 posts were keyword-screened with two broad physics/science filters (first 1,014 matches; second added 214 not already matched; union 1,228). Posts were sorted chronologically; 41 sub-clusters containing technical claims were identified (837 unique posts; grouped into 33 rows in the table below). Full text was read for 934 posts (including non-technical posts inside thread ranges). Claims were checked against standard textbooks, CODATA/ENDF/NIST data, primary historical papers, and agency/industry fact sheets. Arithmetic was independently recomputed in Python.

**What was excluded as non-technical.** The overwhelming majority of the feed is politics, war commentary, religion, identity polemic, and social commentary; none of that is evaluated here. Also excluded: biology/medicine/evolution/vaccine posts, AI/ML and cybernetics history (separate peer scope), most Galilean/Descartes history (history scope), and engineering/logistics threads without a physics claim. Within the 1,228 keyword matches, 391 posts fell outside the technical clusters; the remaining 2,971 posts never matched the broad science filters.

| Cluster | Date (UTC) | Posts | Technical content / key post |
|---|---:|---:|---|
| PHYS001 atomic physics/fission | 2024-09-03 | 22 | 13.6 eV; neutron decay; U-236 fission Q; P-01–P-07 |
| PHYS002 bomb design/thermo | 2024-09-03 | 30 | temperature; MOP; Sailor Hat; P-08–P-09 |
| Explosion scaling / Weber–Fechner | 2024-09-07 | 26 | 1/r²; dB; lethality scaling; P-10–P-12 |
| WTC dust / acoustic-wave model | 2024-09-14 | 49 | steel mass; P=mgh; Kuznetsov; 150 kT; P-13–P-19 |
| PHYS003 fission bomb design | 2024-09-18 | 25 | cross-sections; critical mass; plasma; P-20–P-23 |
| PHYS004A/B fusion/boost | 2024-09-20 | 43 | Fat Man; Pu phase; Item; Ivy Mike; LiD; P-24–P-29 |
| Nuclear sound / infrasound | 2024-09-23/27 | 40 | 100 M K; W80; Dirac delta; boxcar correction; P-30–P-33 |
| Toropets yield claim | 2024-10-02 | 11 | 11 kT; 1.4 kT TNT bound; P-34–P-35 |
| BLU-82 / Mohne / SADM | 2024-10-09 | 19 | BLU-82 masses; five Upkeep bombs; W54; P-36–P-37 |
| DU / EMP / G (Brandenburg) | 2024-10-19/29 | 23 | DU health; Challenger/DM63; EMP; G; P-38–P-42 |
| Battery/PETN speculation | 2024-11-24 | 4 | unsupported electronics claim; noted only |
| Oppenheimer/Szilard history | 2025-03-15 | 6 | nuclear history; excluded from physics findings |
| Tactical nukes / pure fusion / MRR | 2025-03-23–06-11 | 85 | pure fusion; MOAB yield; MRR; P-43–P-44 |
| Sol / plasma / Electric Universe | 2025-04-19 | 13 | coronal heating; z-pinch; dark matter; flips; P-45–P-46 |
| Green flash / CMY / tetrachromacy / magnetism | 2025-04-21 | 30 | optics; color; 12%; field decline; P-47–P-50 |
| GBU-57 MOP / Fordow / B61-13 | 2025-06-21–23 | 38 | depth; penetration; B61-13; fallout; P-51–P-56 |
| Galileo/Ptolemaic astronomy | 2025-06-29 | 31 | epicycles; phases; Dialogue; P-57 |
| Black-hole cosmology / Lemaitre–CMB | 2025-07-11 / 09-23 | 8 | EHT; Lemaitre; JWST; P-58–P-59 |
| Fermi/Hahn fission history | 2025-11-12 | 4 | history; broadly correct |
| E = mc² history/Poincaré–Einstein | 2025-11-18 | 30 | De Pretto; Poincaré; Einstein; aether; P-60–P-63 |
| QM notebook / Solvay / muon / JWST / sonoluminescence | 2025-12-07 | 16 | history and claims; P-64–P-67 |
| Multi-body QM / gravity / Earth flip | 2025-12-21 | 17 | Sutcliffe–Woolley; nonlocal gravity; P-68–P-70 |
| Orbital stability / Titius–Bode | 2026-02-21 | 9 | 3-body; stability; tilt; P-71–P-72 |
| Mars / Swift / xenon nuclear-war claim | 2026-02-26 | 17 | moons; Xe/Kr; Brandenburg; P-73–P-74 |
| Moon–Sun–Earth–Pyramid geometry | 2026-02-26 / 08-12 | 71 | 400 ratio; Sun radius; cubit; c; P-75–P-80 |
| “Nuclear” strikes/explosion forensics | 2026-03-09–13 | 22 | R-T; crater scaling; P-81–P-82 |
| Sound/light identity claim | 2026-08-12/13 | 2 | P-83 |
| 9/11 Pentagon missile physics | 2026-09-19–28 | 131 | KE; hardness; Mach limit; P-700; P-84–P-92 |
| Semiconductor PN junction | 2026-11-06 | 15 | depletion; band gap; P-93–P-94 |
| 9/11 structural note | 2026-09-11 | 1 | WTC towers not identical (correct) |

**Total unique posts in technical clusters: 837.** Of these, ~500 bear directly on technical claims; the rest are thread context, policy, or commentary.

---

## 3. Complete claim inventory (item table)

**Verdict key:** **Correct** = reproduces standard result; **Partly** = some correct content but material error/overstatement; **Incorrect** = contradicts standard physics/primary facts; **Unsupported** = speculation/anecdote with no adequate evidence; **Opinion** = value/historical judgment not testable as physics.

| ID | Cluster | Date (UTC) / mirror URL (rkey) | Minimum exact quote | Verdict and check |
|---|---|---|---|---|
| P-01 | PHYS001 | 2024-09-03 / `3l3bnjq3ceg26` | “The energy it takes to strip an electron from a Hydrogen atom ... is around 13.6 eV. That's around 1.3 megajoules per mol.” | **Correct.** 13.6 eV × N_A = 1.312 MJ/mol. |
| P-02 | PHYS001 | 2024-09-03 / `3l3bnjsz23r2u` | “n - (p+ + e-) = 939.6 - (938.3 + 0.511) = ~0.78 MeV That's more than 58,000 times...” | **Correct.** Qβ = 0.782 MeV; ratio 57,500. |
| P-03 | PHYS001 | 2024-09-03 / `3l3bnk2e72v2c` | “Mass defect=236.045568 - (140.914411 + 91.926156 + 3*1.008664)=0.179009 u This is equal to 166 MeV!!” | **Correct.** 166.75 MeV; 213× neutron β decay. |
| P-04 | PHYS001 | 2024-09-03 / `3l3bnk35qek2y` | “more than 10 million times more powerful than a chemical reaction” | **Correct order.** 166 MeV vs ~1–10 eV → ~10⁷–10⁸. |
| P-05 | PHYS001 | 2024-09-03 / `3l3bnjuptxm24`, `3l3bnjzfueg2o` | “Why atoms are unstable is sort of an open question.” / “The origin of the binding energy ... is an open problem” | **Partly.** Fission instability is described by liquid-drop/shell models; binding by the residual strong force/QCD. Quantitative *ab initio* calculation is hard, but the existence/mechanism is not an open question at this level. |
| P-06 | PHYS002 | 2024-09-03 / `3l3bs76z7sp2d`, `3l3bsfaxfkv2h` | “The temperature is the average kinetic energy in a state. Most of this would be in things like vibrational/rotational/excitement...” / “Temperature = stored energy.” | **Partly.** In a gas, T ∝ mean translational kinetic energy (3/2 kT); rotational/vibrational modes contribute to internal energy but T is intensive, not “stored energy.” |
| P-07 | PHYS002 | 2024-09-03 / `3l3btwulxkq2d`, `3l3bu2rytpe23` | “warhead on the M.O.P contains a 2,400kg explosive, but the bomb itself is 14,000kg.” / “500 short-ton explosive charges of TNT in a hemisphere” | **Correct.** GBU-57 ~13,600 kg with ~2.4–2.7 t explosive; Sailor Hat ~500 t TNT. |
| P-08 | Explosion scaling | 2024-09-07 / `3l3kujoewoy2q` | “the most common being the inverse-square law (1/r^2 law)... Light and energy, Sound, Gravity, Electricity, Contamination” | **Correct** for point-source flux/force in 3D; caveats for extended/confined sources. |
| P-09 | Explosion scaling | 2024-09-07 / `3l3kur62g6t27`, `3l3kurzl7wa2t` | “+40dB louder ... 10,000 more powerful!” / “5 millimeters ... compared to ... 5 meters ... 1,000,000 more powerful (+60dB)” | **Correct.** 10 dB = 10× power; 40 dB = 10⁴ power (100× amplitude); 5 mm vs 5 m = 1000× distance → 10⁶ intensity = 60 dB. |
| P-10 | Explosion scaling | 2024-09-07 / `3l3kv5jv4ly2f`, `3l3kv7ix45m2g` | “10,000 times more heavy ... only has 50x the lethality range. ... the r^2 law gets us to 2500, which is close to the ratio of weights!” | **Partly/incorrect arithmetic.** If radius ∝ Y^½, 10,000× yield predicts 100× radius, not 50×; 50² = 2,500 is not “close” to 10,000. Blast lethal radius scales closer to Y^(1/3) for overpressure, not r². |
| P-11 | WTC dust | 2024-09-14 / `3l43oblp72224`, `3l43ocfuphu25` | “Each of the two WTC towers were constructed out of steel, 90,000 metric tons of it.” / “12/110=11% ... 450,000 ton building, 49,500 tons” | **Partly/correct.** ~90,000 t steel per tower is a standard figure; 450,000–500,000 t total is the popular estimate; a detailed NIST-model-based calculation gives ~288,100 t. |
| P-12 | WTC dust | 2024-09-14 / `3l43oc3hx7g2g`, `3l43oc22mko2s` | “the 90,000 m. t steel was certainly pulverised along with the rest of the 450,000 mt tower” / “80um on average” | **Incorrect/unsupported.** Large steel columns/beams were recovered; the dust was dominated by gypsum/concrete/glass, not 90,000 t of steel at 80 µm. |
| P-13 | WTC dust | 2024-09-14 / `3l43ocfxfx52j`, `3l43ochlsbw2x` | “P=mgh to obtain 1.94GJ as the energy of this impact.” / “At 1.94GJ ... 464 kg of TNT ... across an area of ~4,000 m^2.” | **Arithmetic correct; ambiguous.** 49,500 t × g × 4 m = 1.94 GJ; 1.94 GJ = 464 kg TNT; 464 kg / 4,000 m² = 116 g/m². If the 12-floor block fell 48 m, energy is 23.3 GJ. |
| P-14 | WTC dust | 2024-09-14 / `3l43ocufbbs2j`, `3l43ocxo3dq2h` | “The Kuznetsov equation. k50 = A (V/Q)^0.8 Q^(1/6)” / “I obtained ... ~6MT of TNT.” | **Algebra correct; model misapplied.** With V = 11,465 m³, A=7, k50=0.008 cm, Q = 5.93×10⁹ kg ≈ 5.9 Mt. This is a rock-blast empirical formula extrapolated to steel dust at 80 µm. |
| P-15 | WTC dust | 2024-09-14 / `3l43odin4sa2l`, `3l43odl5kbm2n` | “The real figure is likely 150kT, taking into account recycling, grain etc.” / “156 kg of TNT for every 90 kg of steel construction.” | **Unsupported.** 150 kT is ~40× below 6 MT, asserted without derivation; 150 kT/90 kt = 1.67 kg TNT per kg steel = 150 kg per 90 kg, not 156. |
| P-16 | WTC dust | 2024-09-14 / `3l43od6e54a2c`, `3l43od72kp626` | “speed of sound of 3230 through metal ... 4.3 cycles each second” / “energy ... recycled around 50 times ... duration: ~12s.” | **Partly.** 3230 m/s is closer to shear-wave speed; longitudinal steel ~5–6 km/s gives ~6–8 Hz. 4.3 Hz × 12 s ≈ 52 cycles; assuming lossless recycling is unsupported. |
| P-17 | PHYS003 | 2024-09-18 / `3l4fm2lxbqd2n` | “there is no physics model that predicts cross-sections. They MUST be measured experimentally” | **Incorrect/overstated.** Optical-model, Hauser–Feshbach, R-matrix and ab initio nuclear models predict cross-sections; evaluated libraries combine theory and measurement. |
| P-18 | PHYS003 | 2024-09-18 / `3l4fmq7d2re2n`, `3l4fn26m4ba2x` | “You need ~5 times more Uranium than Plutonium.” / “Fat Man used 6.4kg, not the 10kg required at normal pressures” | **Correct.** Bare critical masses ~52 kg U-235 vs ~10 kg Pu-239; Fat Man pit ~6.2–6.4 kg δ-Pu. |
| P-19 | PHYS003 | 2024-09-18 / `3l4fnbqhgzs25`, `3l4fndl7oau2n` | “x-rays (same thing as heat but higher energy/frequency)” / “a chemical explosion can never do this, the energy produced can only ionise a small percentage of atoms.” | **Partly.** X-rays are EM radiation, not “heat”; chemical detonations (~3,000–5,000 K) are weakly ionized, but “never” is too strong (shaped-charge jets, plasma-forming explosives). |
| P-20 | PHYS004A | 2024-09-20 / `3l4khfgg65c2v`, `3l4khk2d2c22v` | “32-point high-explosive lens ... 6.2kg δ-phase plutonium-gallium (4%)... 10kg” / “a-phase ... about 25% denser” | **Correct.** δ-Pu stabilized with Ga; α-Pu ~19.86 vs δ ~15.9 g/cm³ (~25% denser). |
| P-21 | PHYS004A | 2024-09-20 / `3l4kipnyjuc2e`, `3l4kisqoli22d` | “Mark 5 ... yield up-to 120kT ... 1.2 tons.” / “Mk 18 ... 500kT ... 60kg HEU pit” / “Orange Herald ... 720kT” | **Broadly correct** as public historical figures. |
| P-22 | PHYS004B | 2024-09-20 / `3l4kk6ravfs2o` | “first demonstrated by Lord Rutherford ... utilising 400,000 Volts” | **Partly.** Oliphant, Harteck & Rutherford (1934) demonstrated D–D reactions; the 400 kV was total generator capability; yields were measured down to 20 kV, and at 100 kV were too large for the amplifier. |
| P-23 | PHYS004B | 2024-09-20 / `3l4kk7jd4uk2z` | “minimum energy required ... obtain a required voltage of 721,000 Volts, well above what Rutherford used.” | **Partly.** Classical Coulomb-barrier estimate ~0.72 MeV for two deuterons at ~2 fm; it is not the true “minimum” because quantum tunneling permits fusion at far lower energies. |
| P-24 | PHYS004B | 2024-09-20 / `3l4kkb2kpss2z` | “No experiment has successfully measured a neutron's radius.” | **Incorrect/outdated.** Neutron mean-square charge radius has been measured by scattering (~−0.116 fm²; magnitude 0.116 fm²); magnetic radius also constrained. Proton charge-radius puzzle is largely resolved (r_p ≈ 0.841 fm). |
| P-25 | PHYS004B | 2024-09-20 / `3l4kkce2d7k2o`, `3l4kkdyu7f224`, `3l4kkjwoehz2a` | “most of the energy ... ~17MeV kinetic energy: in the motion of the neutron and the resultant product (helium). It doesn't just emit gamma rays like fission” / “U-235 ... ~170MeV ... in the form of gamma rays” | **Incorrect on fission; partly on fusion.** D–T 17.6 MeV is indeed mainly 14.1 MeV neutron + 3.5 MeV α. U-235 fission ~202 MeV: ~169 MeV fragments (~84%), ~6.6 MeV prompt gamma (~3.3%), not 170 MeV gamma. Later P-26 says fusion energy is “gamma rays,” contradicting this post. |
| P-26 | PHYS004B | 2024-09-20 / `3l4kkjwoehz2a` | “fusion ... generates far more energy: ~Five times the amount! Just not in the most convenient form (gamma rays, i.e. photons).” | **Partly.** D–T ~3.5 MeV/nucleon vs U-235 ~0.85 MeV/nucleon → ~4.1× per nucleon (≈4–5× per mass). D–T energy is mainly kinetic, not gamma. |
| P-27 | PHYS004B | 2024-09-20 / `3l4kkygwf2u2t`, `3l4kl3bk5y22j` | “Li-6 readily undergoes fission, producing the tritium atoms with a total of 4.8MeV of energy.” / “Lithium-7 can *also* undergo fission if a fast enough neutron collides” | **Incorrect terminology.** Li-6(n,α)T is a neutron-capture/transmutation reaction (Q ≈ 4.78 MeV), not fission; Li-7(n,n′α)T is endothermic above threshold, not fission. |
| P-28 | PHYS004B | 2024-09-20 / `3l4kkomsjur2a`, `3l4kkpmel5r2u`, `3l4kkudlaz224` | “Greenhouse ... Item ... additional energy released by fusion ... only 1% ... 45kT overall” / “Ivy Mike ... 10.4MT” | **Broadly correct.** Item 45.5 kt with ~1% fusion; Ivy Mike 10.4 Mt. |
| P-29 | PHYS004B | 2024-09-20 / `3l4kklq4jps2o` | “Once this energy is available though, the reaction is self-sustaining” | **Partly.** Needs confinement (inertial/magnetic/gravitational) and temperature/density; a beam-target collision is not self-sustaining. |
| P-30 | Nuclear sound | 2024-09-23 / `3l4s4y6wnrl23` | “a 8000Hz sound is absorbed 100x more over a distance than 100Hz.” | **Roughly correct order** for atmospheric absorption at moderate humidity; depends strongly on T/RH. |
| P-31 | Nuclear sound | 2024-09-23 / `3l4s5ehokbp2k` | “initial plasma ... extremely hot, 100 million Kelvin -- 4-5 times hotter than the atmosphere of the sun.” | **Incorrect.** 100 MK is ~6.7× the solar core (15 MK), ~30–100× the corona (1–3 MK), ~17,000× the photosphere (5,800 K). |
| P-32 | Nuclear sound | 2024-09-23 / `3l4s5omxxyy26`, `3l4s5qmjsza26` | “W80-Mod4 ... less than 50 centimeters.” / “In a matter of nanoseconds, this will expand to 250 meters or more” | **Incorrect.** W80: ~80 cm long × 30 cm diameter. Fireball expansion to 250 m occurs on ~0.1–1 s (shock/thermal timescales), not nanoseconds. |
| P-33 | Nuclear sound | 2024-09-23 / `3l4s6atywtq2j` | “34dB drop in power ... 1.9km ... reconstruct the source: Fairly flat across frequencies! A Dirac Delta!” | **Unsupported.** Atmospheric absorption, microphone response and nonlinear shock evolution must be modeled; a flat reconstructed source is not established. The later correction (`3l53whdjobu2s`, `3l53xcrb2432x`) to boxcar/Sinc for conventional bombs is sound and is credited. |
| P-34 | Toropets | 2024-10-02 / `3l5irty6awi2x`, `3l5iry6j6gl2e` | “initial estimates of 11kT. Fireball radius of 180 meters ... height of 130 meters ... damage matches at 550 meters.” | **Unsupported.** No independent evidence of a nuclear burst; fireball/blast radii are consistent with a conventional mass explosion of ~1 kt scale, not uniquely 11 kT. |
| P-35 | Toropets | 2024-10-02 / `3l5ishqqh572l`, `3l5iskzhxnq2l` | “50*17*1*1.65=1.4 kiloton from this house.” / “NATO likely used a stealth tactical nuclear cruise missile” | **Arithmetic correct; inference unsupported.** 1,402 t TNT if filled to 1 m with TNT; if 3 m, ~4.2 kt. Claimed 11 kT exceeds this upper bound. |
| P-36 | BLU-82/Dam | 2024-10-09 / `3l63fetydq32x`, `3l63fbj6zhg2g` | “total weight is 6800kg ... slurry filling weight is 5700kg ... Mk84 ... 500kg of casing for the 429kg filling” / “shock wave reaching about ~100 meters” | **Correct** (rounded). BLU-82 ~6.8 t with ~5.7 t GSX; Mk84 ~907 kg total, ~429 kg fill; lethal blast radius ~100 m. |
| P-37 | BLU-82/Dam | 2024-10-09 / `3l63kkzqfka2l`, `3l63klaifwa2u`, `3l63lvlnwd322` | “it took 5 bombing raids ... total of 10 tons” / “SADM ... small thermonuclear warhead with a dial a yield between 10 ton to 100 ton in the 100 pound variant.” | **Partly/incorrect.** Möhne: single night 16/17 May 1943; five Upkeep bombs (~4.2 t each, ~21 t) before breach; 10 t understates. SADM/W54: implosion *fission*, 10 t–1 kt; B54 Mod 2 ~70 lb, not thermonuclear. |
| P-38 | DU | 2024-10-29 / `3l7nvpqexlf2s`, `3l7nvpyd5lr2y`, `3l7nvq2w55q2m`, `3l7nvq5itws2b` | “impending ... depleted-uranium nuclear attack” / “horrific cycle of deformed birth and destroyed bloodlines” / “DM63 ... compatible with the Challenger-2's 120mm cannon” | **Incorrect/misleading.** DU is a weakly radioactive heavy metal; WHO/UNSCEAR found no convincing association with congenital malformations, and contamination is localized. DU is not a nuclear/dirty weapon. DM63 is 120 mm *smoothbore*; Challenger 2’s L30A1 is rifled and cannot fire it (Challenger 3 uses L55A1). |
| P-39 | DU | 2024-10-29 / `3l7nvq2w55q2m` | “Tungsten is a superior penetrator” | **Opinion/contested.** DU’s adiabatic shear and self-sharpening give advantages; tungsten alloys can be comparable. Categorical claim unsupported. |
| P-40 | Gravity | 2024-10-19 / `3l6vbdrzw5o2q` | “the 'gravitational constant' ... neither constant nor is it independent. John Brandenburg proved this decisively” | **Unsupported.** G is a constant in GR; experimental bounds \|Ġ/G\| ≲ 5×10⁻¹⁴ yr⁻¹ (3σ). Brandenburg’s alternative-gravity claims are non-mainstream. |
| P-41 | EMP | 2024-10-29 / `3l7nyo3kjuy2m`, `3l7nyodudl22a`, `3l7nyorm3ow2p` | “Most people think *any* nuclear weapon produces a massive EMP ... not true! ... must detonate a high yield thermonuclear bomb at high altitudes.” / “gamma rays ... ionise ... free electrons ... spin due to the earth's magnetic field, producing INTENSE synchrotron radiation” / “6MT/T rule and 50% efficiency ... around 700kg” | **Partly.** High-altitude EMP mechanism (Compton electrons/geomagnetic field) is right in outline. But high-altitude EMP can be produced by fission devices; ground bursts produce localized EMP; “must ... thermonuclear” is too strong. 2 Mt at 6 kt/kg × 50% = 667 kg (arithmetic correct). |
| P-42 | EMP | 2024-10-29 / `3l7nyoavfdo2p`, `3l7nyp6ghkj2y` | “well into the ionosphere (60km+)” / “effect of EMPs has not been studied thoroughly since above atmospheric has been terminated.” | **Partly.** Ionosphere extends ~60–1,000 km; extensive HEMP research/simulation continued after 1963, though open testing ended. |
| P-43 | Tactical/MRR | 2025-03-23 / `3ll3ejyuke22a` | “The yield was pathetic at around 2 tons. Basically, 4 Mk84s ... same devastating power.” | **Incorrect.** MOAB carries ~8,500 kg H6 (~11 t TNT equivalent), ~25× a Mk84 fill (429 kg). “2 tons” understates by ~5.5×. |
| P-44 | Tactical/MRR | 2025-03-24 / `3ll5wanmafw26`, `3ll5wanmbf626` | “no one has ever made a pure fusion weapon. The latter is actually false ... at best they have the same weight-to-yield ratio as TNT.” | **Unsupported.** No pure-fusion weapon has been demonstrated; hypothetical pure-fusion designs have poor yield-to-weight; “possible, always have been” (also `3lrchwod5622y`) is speculation, not established fact. |
| P-45 | Sol/plasma | 2025-04-19 / `3ln77iabt3k25` | “Why is the atmosphere of the sun much hotter than its surface? We know nothing about the core.” | **Partly.** Corona is ~1–3 MK vs photosphere ~5,800 K; coronal heating is an active problem (waves/reconnection). The solar core is well constrained by helioseismology and neutrinos (~15.7 MK); “know nothing” is false. |
| P-46 | Sol/plasma | 2025-04-19 / `3ln77imfbjk25` | “Can z-pinches form and even power stars? Is the clown-tier 'dark matter/dark energy' just Birkeland currents flowing across the entire universe?” | **Unsupported/opinion.** Stars are powered by nuclear fusion; dark matter/energy evidence (CMB, lensing, rotation curves, BAO) is not explained by Birkeland currents. |
| P-47 | Green flash | 2025-04-21 / `3lnbyqz43ck2p` | “What if it isn't an optical refraction/dispersion effect ... What if it's a plasma flow around the sun...” | **Unsupported.** Green flash is explained by refraction/dispersion + scattering/extinction (and often mirage magnification). No quantitative plasma model is offered. |
| P-48 | CMY | 2025-04-21 / `3lnc46eiyxc2p`, `3lnc46ekqmk2p`, `3lnc6dms5jc2p` | “Did you know that this was a lie?” / “The actual subtractive primary colors were: Cyan Yellow Magenta” / “A magnet pigment will kill the light reflected into the green cone.” | **Mostly correct.** CMY are the standard subtractive primaries; RGB additive correct; “magenta” typo “magnet.” RYB is a traditional/artistic approximation, not a “lie”; its gamut is smaller. |
| P-49 | CMY | 2025-04-21 / `3lncdgzc2xk2k` | “12% of women have an additional cone in their eye ... Tetrachromatic vision” | **Partly.** ~12% of women carry an anomalous L/M opsin gene and *may* have four cone types; functional tetrachromacy is rare (1/24 carriers in one study) and prevalence is unknown. |
| P-50 | Magnetism | 2025-04-21 / `3lncdndnvjk2k` | “The earth has lost more than 5% of its mean magnetic field strength over the last two decades. This is a conservative estimate.” / “diameter of the sun has expanded making total eclipse strips/areas 'thinner'.” | **Incorrect/unsupported.** Dipole declined ~1.0% from 2005–2025; mean surface field −0.38% from 2014–2025; regional changes up to ~3.6%. Solar radius is essentially stable; eclipse path changes are driven mainly by lunar recession/geometry (~3.8 cm/yr). |
| P-51 | MOP | 2025-06-21 / `3ls5cmcohus2b` | “6.2m ... >60 meters of soil but only around 8 meters of reinforced concrete. Payload of 2,700kg*” | **Partly.** Length ~6.2 m; payload ~2.4–2.7 t; “60 m” is for earth/soft rock. Concrete figures are unit-confused in public sources: ~60 ft (18 m) into 5,000 psi concrete and ~8 ft (2.4 m) into 10,000 psi; “8 m” is not a standard 5,000 psi figure. |
| P-52 | MOP | 2025-06-21 / `3ls5cmjmgg22b` | “Fordow ... buried under 800m-1km of mountain granite.” | **Incorrect.** Mainstream estimates cluster at ~80–100 m (260–360 ft); one official has said “half a mile” (~800 m), an outlier. |
| P-53 | MOP | 2025-06-21 / `3ls5cnn7z7k2b` | “This payload and penetration would make it completely useless in this mission.” | **Partly; rests on P-52.** At ~80–100 m the MOP is near its public penetration limits; at the claimed 800–1,000 m it is impossible for any conventional penetrator. |
| P-54 | MOP | 2025-06-21 / `3ls5cnylurc2b`, `3ls5co7dyrs2b` | “The B61 Mod 13 is an Earth Penetrating Weapon (bunker buster)!” / “Something like ~700kT is plausible” | **Incorrect.** B61-13 is a guided gravity bomb using the B61-7 warhead, ~360 kt max; it is not a hardened earth-penetrator (limited soft-soil coupling only). The dedicated EPW is B61-11 (~400 kt). |
| P-55 | MOP | 2025-06-21 / `3ls5f54a5ds2b`, `3ls5gb7pgdc2y` | “Uranium, whether enriched or not, cannot create fallout without fission.” / “A destruction of Fordow should not create any kind of nuclear fallout” | **Mostly correct with nuance.** Fission-product fallout requires fission; a conventional strike can disperse uranium/UF6 as radioactive heavy-metal dust, which is contamination, not fission fallout. |
| P-56 | MOP | 2025-06-23 / `3lsamp4uwq22u` | “larger crater size to be 6 meters, smallest 3 meters ... EXACTLY consistent with a 1000 pound warhead” | **Unsupported.** Crater size alone cannot identify a 1,000 lb warhead; the June 2025 Fordow strike used GBU-57s. |
| P-57 | Galileo | 2025-06-29 / `3lsrgkgm7jc2n`, `3lsrgkizbdk2n`, `3lsrgz3ik6s2n` | “They all went through epicycles ... compensating for the motion of the Earth around the sun.” / “Copernicus ... doing away with the epicycles altogether” / “advocating for the geocentric model.” | **Incorrect/oversimplified.** Ptolemaic epicycles explained retrograde motion in a geocentric model, not Earth’s motion; Copernicus retained epicycles; the *Dialogue* argued for Copernican heliocentrism. Phases of Venus (1610) supported heliocentrism. |
| P-58 | Cosmology | 2025-07-11 / `3lto35agmbv2c` | “all cosmic models are centred on black holes, as a SOURCE of everything ... This image they made up? It's not an actual photograph but a machine learning model” | **Unsupported/misleading.** EHT images are reconstructed from VLBI data via algorithms, not “made up”; black holes are supported by stellar dynamics, accretion/X-ray observations, and gravitational-wave mergers. |
| P-59 | Cosmology | 2025-09-23 / `3lzjd2su7ec2t` | “the CMBR/Big Bungus model that was created by a ... Jesuit priest (Georges Lemaitre) to argue against the quasi-steady state theory” | **Incorrect history.** Lemaitre proposed the “primeval atom” in 1927/1931, before Hoyle’s steady-state theory (1948). The CMB was predicted by Gamow/Alpher/Herman (1948) and discovered by Penzias & Wilson (1964); JWST has not defeated ΛCDM. |
| P-60 | E=mc² | 2025-11-18 / `3m5vyqgrous2p`, `3m5vyqgs4kc2p` | “Olinto De Pretto ... derived the E/m=c^2 relation ... 1903” / “he used the vis viva (E=mv^2) and argued that matter is made of light ... v=c, so E=mc^2.” | **Broadly correct historical precursor.** De Pretto’s heuristic was known and flawed; later priority claims are contested. |
| P-61 | E=mc² | 2025-11-18 / `3m5vyqgseee2p`, `3m5vyqgsfdm2p` | “Einstein was clearly plagiarizing someone else's work by giving a circular argument” / “Poincaré ... proof ... (4/3)mc^2 ... corrects for necessarily internal pressure” | **Incorrect on Einstein; broadly correct on Poincaré.** Einstein’s 1905 derivation from Lorentz-transformed light energy is not circular under standard reconstruction; Poincaré independently derived electromagnetic inertia and stress corrections. “Plagiarizing” is unsupported. |
| P-62 | E=mc² | 2025-11-18 / `3m5vyqgsgcx2p` | “E/m=c^2 is built into the aether concept if you identify mu0 with density.” | **Incorrect dimensionally.** μ₀ (N/A² = kg·m/(A²·s²)) is not a mass density; c² = 1/(ε₀μ₀) requires both ε₀ and μ₀. |
| P-63 | E=mc² | 2025-11-18 / `3m5vyqgsibl2p` | “[Special relativity] does not compel us to deny the ether... space is endowed with physical qualities” | **Quotes accurate.** Einstein 1920 Leiden address; “ether” in GR is a rhetorical label for the metric/fields, not a mechanical medium. |
| P-64 | QM notebook | 2025-12-07 / `3m7fte5w4ck2e`, `3m7fte5wd5c2e` | “In 1927, Max Born and Werner Heisenberg declared that Quantum Mechanics was a 'closed subject'.” / “Von Neumann ... impossibility proofs ... Bell himself was shocked at Born” | **Unverified/oversimplified history.** No captured source for the “closed subject” quote; von Neumann (1932) ruled out hidden variables under his assumptions (Bell 1966 criticized those assumptions); Bell (1964/1966) ruled out local HV and explicitly cited Bohm’s nonlocal model. Cross-ref 05 Bell section. |
| P-65 | QM notebook | 2025-12-07 / `3m7fte5wlwk2e`, `3m7fte5wnv22e` | “Muon experiments ... forcing scientists to literally change old results (such as the proton radius, changed in CODATA)” / “James Webb ... breaking similarly corrupted physics ... ignores sonoluminescence” | **Partly unsupported/misleading.** Muon g−2 has a live tension; the proton-radius puzzle was largely resolved (CODATA 2018 adopted ~0.841 fm); JWST tensions are model challenges, not a refutation of physics; sonoluminescence is not evidence of nuclear fusion. |
| P-66 | QM notebook | 2025-12-07 / `3m7fte5wnv22e` | “sonoluminescence ... fundamentally breaks the artificial split between chemistry and nuclear physics.” | **Incorrect.** Bubble-fusion claims were not replicated; upper bounds ~10⁴ below claimed neutron signals; energy budget far below fusion temperatures. |
| P-67 | QM notebook | 2025-12-07 / `3m7fte5wjy22e` | “The derivation (or lack thereof) the Schrödinger equation. The random appearance of many disconnected rules, Born rule...” | **Partly/opinion.** Schrödinger’s equation is a quantization postulate/hypothesis, not a derivation from classical physics; standard QM is explicit about postulates. Overlaps 05 F5/F6; not re-audited. |
| P-68 | Multi-body | 2025-12-21 / `3mahxioiw4c2u` | “quantum formalism fails so hard at the mutli-body stage that it's not funny.” | **Misleading.** Exact many-body solutions are computationally hard (exponential scaling), but QM successfully describes atoms, molecules, solids, chemistry. Sutcliffe & Woolley (2005) argue molecular *structure* is not rigorously defined without clamped nuclei/Born–Oppenheimer, not that QM fails. |
| P-69 | Gravity | 2025-12-21 / `3mahyyef5zc23` | “Gravity is inherently non-linear and also non-local, which also means non-causal” | **Partly/unsupported.** GR is nonlinear and locally causal (Lorentz-invariant); nonlocal quantum-gravity proposals exist but nonlocality/non-causality is not established. |
| P-70 | Earth flip | 2025-12-21 / `3majplozjvs2w` | “the magnetic field flip doesn't come from within the Earth but because of the periodicity of the plasma in our region of the galaxy.” | **Unsupported.** Geomagnetic reversals are produced by the geodynamo; no established galactic-plasma periodicity drives them. |
| P-71 | Orbit | 2026-02-21 / `3mfftbxagml2k`, `3mfftbxahlt2k` | “even in 1 dimension, this equation cannot be solved analytically. The best mathematicians ... proved it cannot be done.” / “essentially no orbits, they all collapse or scatter away” | **Partly/incorrect.** 3-body problem is non-integrable in general (Poincaré); special solutions exist. Hierarchical systems (Sun–Earth–Jupiter, Moon–Earth) are dynamically stable for billions of years; chaos does not mean “no orbits.” |
| P-72 | Orbit | 2026-02-21 / `3mfftbxahlv2k`, `3mfftbxail52k`, `3mfftbxail62k` | “why the Earth-Sun-Jupiter orbit is stable (it shouldn't be). This, and the Titus-Bode law ... It cannot be purely gravitational” / “some kind of resonance condition (implying electromagnetism)” / “inclination ... aligned to ... Saturn” | **Unsupported.** Stability follows from hierarchy, mass ratios and resonances; Titius–Bode is an empirical spacing pattern, not evidence of electromagnetism; Earth’s obliquity is not evidence of Saturn alignment. |
| P-73 | Mars | 2026-02-26 / `3mfraji6x6m2i`, `3mfraji6x6n2i` | “Jonathan Swift ... claimed that Mars had two moons ... 10 and 21.5 hours ... actual 7.6 and 30 hours.” | **Correct coincidence** (with rounding). Phobos 7.65 h, Deimos 30.3 h. |
| P-74 | Mars | 2026-02-26 / `3mfraji6y5w2i`, `3mfraji6y5x2i`, `3mfraji6y5y2i` | “Xenon-129 to Xenon-132 and Krypton-80 ... not replicated anywhere else ... except Earth and only for one reason ... Atmospheric nuclear testing.” / “only one mechanism: A nuclear war on Mars.” | **Incorrect/misleading.** Mars ¹²⁹Xe/¹³²Xe ≈ 2.5 is real, but mainstream explanation is radiogenic ¹²⁹I decay plus early atmospheric escape/fractionation (impact/hydrodynamic loss). Brandenburg’s nuclear-war hypothesis is minority; “only explanation” is false. |
| P-75 | Pyramid | 2026-08-12 / `3msu57gtyrc2v`, `3msu57hz7722v` | “0.5236 meters ... exactly Pi/6 meters.” | **Partly.** Petrie’s cubit 523.5–523.7 mm brackets π/6 m = 523.599 mm; the exact equality is post-hoc and the meter is a modern definition. |
| P-76 | Pyramid | 2026-08-12 / `3msu57hze3m2v`, `3msu57hze3n2v` | “60 * 60 * 24 * 10 miles = 864,000 miles is the radius of the sun.” / “ratio of the diameter of the moon to the diameter of the sun is exactly 400” | **Incorrect factor 2.** Sun *diameter* ≈ 865,000 mi; radius ≈ 432,700 mi. Diameter ratio ≈ 400.8; not exact. |
| P-77 | Pyramid | 2026-08-12 / `3msu57hze3o2v`, `3msu57hze3p2v` | “Earth to Moon distance to Earth to Sun distance ... exactly 400 as well. It has to be” / “~108 * the diameter of the Moon ... ~108 * the diameter of the sun.” | **Partly/incorrect.** Sun/Moon angular sizes match to ~400–410 at totality; mean distance ratio is ~389 (varies ~363–419). 108× diameters are rough approximations (~107–111). |
| P-78 | Pyramid | 2026-08-12 / `3msu57hze3q2v` | “diameter of the Sun? It's equal 109* the diameter of the Earth. Off by 1, but close.” | **Correct.** 1,392,700/12,742 = 109.3. |
| P-79 | Pyramid | 2026-08-12 / `3msu57rvzv52v`, `3msu57wh2j52v`, `3msu5addpln2v` | “~29.979245 * [10^7 m/second] swap the measure for degrees. You now have the latitude” / “subtracting one from the other ... 299.796 meters ... off by 0.004 meters.” | **Arithmetic/coincidence, not derivation.** Base 440×π/6 m gives circumference difference πa(√2−1) = 299.80 m; this is built from the assumed π/6 cubit. Latitude = c digits is a well-known coincidence. No physical mechanism or intent follows. |
| P-80 | Pyramid | 2026-08-12 / `3msufyzx33q2v` | “surrounded by a plasma sheath that would absorb such signals.” | **Incorrect as blanket.** The ionosphere reflects low-frequency radio (<~10–30 MHz) but is transparent to much of the radio window used by SETI/radio astronomy. |
| P-81 | March 2026 | 2026-03-11 / `3mgt3jmwx2k2e`, `3mgt3jmx4w22e` | “US used what appears to be ... a nuclear weapon on Iran delivered by a cruise missile” / “audio matches a nuclear explosion perfectly” | **Unsupported.** No primary evidence; audio/Rayleigh–Taylor/cloud shapes are not nuclear-specific. |
| P-82 | March 2026 | 2026-03-13 / `3mgw36b265c25` | “k = ~0.65 m/kg^(1/3) ... estimate of the yield for a 5 meter radius using Hopkinson-Cranz scaling: 455 kg.” | **Arithmetic correct; method approximate.** (5/0.65)³ = 455 kg TNT. Hopkinson–Cranz is blast-overpressure scaling; crater-radius scaling uses different empirical constants. Candidate not unique. |
| P-83 | Sound/light | 2026-08-12 / `3mstz2lmvs22v` | “if you understand light, you'd understand it's just sound on a quintessential medium.” | **Incorrect category error.** Light is a transverse electromagnetic wave requiring no medium; sound is longitudinal mechanical compression. Maxwell/Michelson–Morley/relativity. |
| P-84 | Pentagon | 2026-09-19 / `3mvuxzo5hin22`, `3mvuxzo5ihv22`, `3mvuxzo5ihx22` | “distance travelled ... 64 meters ... 130mm of limestone ... 1580mm of bricks” / “divide the above by sin 70deg: 68 meters ... 138mm ... 1680mm” | **Geometry/arithmetic plausible.** 64/sin70° = 68.1 m; ring spacing ~15.24 m + 9.1 m gaps gives ~64 m to C ring; official path ~270 ft (~82 m) at ~42°. Angle/thickness assumptions are approximate. |
| P-85 | Pentagon | 2026-09-19 / `3mvuy5njcay22`, `3mvuy5nje7i22` | “why was there only one centred impact, rather than two holes, 13 meters apart” / “single hole 3.5 meters wide and 2.7 meters high.” | **Premise contradicted.** Flight 77’s wings/engines struck the facade; the E-ring opening was ~95 ft wide after collapse, with ~270 ft penetration and ~30 columns destroyed; a single 3.5×2.7 m hole is not the reported damage. |
| P-86 | Pentagon | 2026-09-19 / `3mvuyzflg5c22`, `3mvuyzflh4k22` | “plane hitting the Pentagon at 600mph is the same as the Pentagon travelling at 600mph hitting the plane... What determines what gets destroyed? Hardness.” / “aluminium ... Mohs 2.75-3 ... brick 5-7 ... need hardness 7-8.” | **Incorrect.** Mohs is a mineral scratch scale, not a dynamic-penetration criterion; ductility, density, mass, velocity, structural geometry matter. Flight 77 at 530 mph with ~84–90 t has KE ≈ 2.4–2.5 GJ, ~8–9× the thread’s 279 MJ threshold. |
| P-87 | Pentagon | 2026-09-19 / `3mvvaz4iwng22` | “cruise missile ... could not pass Mach 1. Why? Because no sonic boom ... was observed” | **Unsupported/self-contradictory.** Absence of reported boom is not proof of <Mach 1; the P-700 is Mach 1.6–2.5. The thread later makes P-700 the only solution. |
| P-88 | Pentagon | 2026-09-20 / `3mvwdkxkofx22`, `3mvwdkxkofy22` | “5 * 20 MPa * 0.266m + 6 MPa * 0.213m + 70 MPa * 0.138” = “37.6 ... MegaJoules/m^2” / “Area ... 7.42 m^2 ... 279 MegaJoules” | **Arithmetic correct.** 37.54 MJ/m² × 7.42 m² = 278.6 MJ. The model treats uniaxial compressive strength × volume as penetration energy; ignores shear/plugging, obliquity, internal objects, and dynamic strength. |
| P-89 | Pentagon | 2026-09-20 / `3mvwdkxkngm22`, `3mvwdkxkofz22` | “k = rho* Cd * A / m = 8.48*10^-5 m^-1 ... e^-.00577 = 0.9942” / “279 MegaJoules ... 9mm ... 500 joules ... half a million times” | **Arithmetic correct.** 0.58% drag loss; 279 MJ/500 J ≈ 558,000. |
| P-90 | Pentagon | 2026-09-20 / `3mvwdm3plvk22` | “only one single missile had the energy to penetrate 6 walls ... The P700 Granit” | **Unsupported; sensitive to the Mach cap.** At Mach 1, 80% mass: P-700 (7 t) ≈ 324 MJ (barely passes); Kh-22 (5.8 t) ≈ 268 MJ (fails); P-270/P-35 (4 t) ≈ 185 MJ. At actual supersonic speeds: Kh-22 Mach 4.6 ≈ 5.7 GJ; P-270 Mach 2.5 ≈ 1.2 GJ; P-35 Mach 1.5 ≈ 0.4 GJ; P-700 Mach 1.6 ≈ 0.83 GJ. The uniqueness is an artifact of capping at Mach 1. |
| P-91 | Pentagon | 2026-09-20 / `3mvwhjmdpan22`, `3mvwhsddgqp22` | “KE = 0.5*0.8m(300^2) = 36000m” / “mass of the missile had to be around 7 tons.” | **Arithmetic partly wrong.** 0.5×0.8×300² = 36,000 J per kg → 7,000 kg gives 252 MJ, below 279 MJ; 7.75 t is needed at 300 m/s (or 7 t at 316 m/s). |
| P-92 | Pentagon | 2026-09-20 / `3mvwdm6djh222`, `3mvwdm6djh322` | “P700 Granit was steel reinforced. It was designed to penetrate ... aircraft carrier. For that purpose, the Granit did not carry a conventional load.” / “carried only one payload: A 500 kiloton thermonuclear warhead.” | **Incorrect.** P-700 carried a 750 kg conventional warhead or a 500 kt nuclear warhead; it was an anti-ship missile, not a bunker-penetrating carrier-wall weapon. |
| P-93 | Pentagon | 2026-09-28 / `3mwmik36tfi2v`, `3mwmik36tfg2v` | “only one missile ... capable of it. The P-700 Granit. In fact, the P-700 must always be wet launched, even on surface ships using a flood tube.” / “remain on the sea floor ... Poseidon ... merchant submarine” | **Incorrect/unsupported.** P-700 uses inclined launch tubes on surface ships (flooded before launch) and inclined hull tubes on Oscar submarines; not “must always” submerged, not a seabed/merchant-submarine weapon. |
| P-94 | Semiconductor | 2026-11-06 / `3mzoir4obud2k`, `3mzoir4octl2k` | “flow, from the region rich in electrons, to fill the region rich in holes... every hole is filled... only permits one type of charged flow: the electron flowing into the hole.” | **Oversimplified/partly wrong.** Depletion region has ionized dopants and no mobile carriers; both electrons and holes contribute to forward current (and reverse leakage exists); the diode is not literally one-way at the carrier level. |
| P-95 | Semiconductor | 2026-11-06 / `3mzoiranvtu2k` | “depletion region will create a barrier of energy equal to this band gap ... overcome this band gap by putting a forward-biased voltage” | **Incorrect.** Built-in potential φ_bi is ~0.6–1.1 V for Si (doping/temperature dependent), not E_g/q = 1.12 V; φ_bi = (kT/q) ln(N_aN_d/n_i²). Forward bias lowers the barrier; it does not “overcome the band gap.” |
| P-96 | 9/11 structural | 2026-09-11 / `3mvav73bilf2m` | “The two world trade centres were not identical. The north tower had a very large antenna. The south tower did not.” | **Correct.** |
| P-97 | WTC mass | 2024-09-14 / `3l43oc3hx7g2g` | “the rest of the 450,000 mt tower” | **Popular estimate, not verified.** NIST-model-based calculation gives ~288,100 t; 450–500 kt popular figure is disputed. |

---

## 4. Itemized findings

### MP-01 — High — The Pentagon “missile” energy comparison is backwards: Flight 77 had ~8× more kinetic energy than the claimed threshold

- **Evidence:** `[OBSERVED]` P-86 (`3mvuyzflg5c22`, `3mvuyzflh4k22`): “What determines what gets destroyed? Hardness.” and “aerospace aluminium has a Mohs hardness of 2.75-3. Limestone is between 3-4. A brick wall? 5-7 ... you need something with hardness 7-8.” P-88 (`3mvwdkxkofx22`, `3mvwdkxkofy22`): “total energy required ... 279 MegaJoules.” P-85 (`3mvuy5njcay22`): “only one centred impact, rather than two holes, 13 meters apart.”
- **Check:** `[OBSERVED]` NTSB Flight Path Study gives ~530 mph (~237 m/s) at impact; the Pentagon Building Performance Report gives ~780 ft/s (~238 m/s), ~42° to the normal, debris to ~310 ft, and ~30 destroyed/20 impaired first-floor columns, with an E-ring opening ~95 ft wide after collapse. `[DERIVED]` ASCE lists the impact mass as 181,520 lb (~82.3 t); KE = ½mv² ≈ **2.33 GJ**, **8.4×** the thread’s 279 MJ (W3 correction to the earlier 84–90 t / 2.36–2.53 GJ estimate). The 279 MJ calculation itself is arithmetically correct (37.54 MJ/m² × 7.42 m² = 278.6 MJ), but the threshold is a uniaxial-compression estimate, not a lower bound for an aircraft; thin aluminum structures crush, fold and transfer momentum over a large area.
- **Correction:** Remove the hardness/one-hole argument and the 279 MJ exclusion. The aircraft’s energy and momentum are sufficient; the observed damage (wing/engine impacts, broad facade opening, column destruction, fire) is consistent with a large airliner. A “single 3.5×2.7 m hole” is not the reported damage geometry.
- **Cross-check:** The thread’s own official figures conflict: it says “single hole 3.5 m wide and 2.7 m high” (P-85) while the building-performance report describes much broader damage and collapse.

### MP-02 — High — The “only P-700” conclusion is an artifact of an imposed Mach 1 cap that contradicts the P-700’s supersonic speed

- **Evidence:** `[OBSERVED]` P-87 (`3mvvaz4iwng22`): “The cruise missile ... could not pass Mach 1. Why? Because no sonic boom ... was observed.” P-90 (`3mvwdkxkli422`/`3mvwdkxkngm22`): “we will not calculate any velocity that exceeds the speed of sound, i.e. Mach 1.” P-90 conclusion: “only one single missile had the energy ... The P700 Granit.”
- **Check:** `[OBSERVED]` P-700 is Mach 1.6 at low altitude / Mach 2.5+ at high altitude; Kh-22 is Mach ~4.6; P-270 ~Mach 2.5–3. `[DERIVED]` At Mach 1 with 80% mass remaining: P-700 (7 t) 324 MJ; Kh-22 (5.8 t) 268 MJ; P-270/P-35 (4 t) 185 MJ. At real supersonic speeds: Kh-22 ≈ 5.7 GJ; P-270 ≈ 1.2 GJ; P-35 ≈ 0.42 GJ; P-700 ≈ 0.83 GJ. Every one exceeds 279 MJ. The P-700 is also supersonic, so the no-sonic-boom premise would exclude it too.
- **Correction:** Either include a sonic boom for a supersonic missile or abandon the Mach 1 ceiling. With actual speeds, the energy argument does not isolate a single missile. The 7 t back-of-napkin mass at 300 m/s gives 252 MJ for 7 t, below threshold; 7.75 t is needed at 300 m/s, and 7 t requires ~316 m/s (P-91).

### MP-03 — High — P-700 Granit payload and launch claims are factually wrong

- **Evidence:** `[OBSERVED]` P-92 (`3mvwdm6djh222`): “the Granit did not carry a conventional load”; P-92 (`3mvwdm6djh322`): “carried only one payload: A 500 kiloton thermonuclear warhead.” P-93 (`3mwmik36tfi2v`): “the P-700 must always be wet launched, even on surface ships using a flood tube”; P-93 (`3mwmik36tfg2v`): “remain on the sea floor ... merchant submarine.”
- **Check:** `[OBSERVED]` P-700 carried a 750 kg conventional warhead or a 500 kt nuclear warhead. It was deployed on Kirov-class surface ships (inclined launchers) and Oscar-class submarines (paired inclined hull tubes, launched submerged); its launcher is flooded with seawater before launch. It is not a seabed weapon and cannot be carried by a “merchant submarine.” The “steel reinforced, designed to penetrate carrier walls” description is overstated: it is a supersonic anti-ship missile with a 750 kg warhead, not a kinetic bunker-penetrator.
- **Correction:** Describe P-700 as a 7 t, Mach 1.6–2.5, 750 kg-conventional/500 kt-nuclear anti-ship missile with surface and submarine inclined flooded launchers. The claimed 9/11 scenario requires evidence (launch platform, trajectory, debris), not just an energy threshold.

### MP-04 — High — The WTC “150 kT acoustic dust” model is arithmetically neat but physically unsupported

- **Evidence:** `[OBSERVED]` P-14 (`3l43ocufbbs2j`, `3l43ocxo3dq2h`): Kuznetsov equation and “~6MT of TNT.” P-15 (`3l43odin4sa2l`): “The real figure is likely 150kT, taking into account recycling, grain etc.” P-12 (`3l43oc3hx7g2g`): “the 90,000 m. t steel was certainly pulverised”; P-16 (`3l43od6e54a2c`, `3l43od72kp626`): “speed of sound of 3230 through metal ... 4.3 cycles each second ... recycled around 50 times ... ~12s.”
- **Check:** `[DERIVED]` V = 90,000 t / 7,850 kg/m³ = 11,465 m³. With A = 7, k50 = 0.008 cm, Q = (A V^0.8/k50)^(1/0.6333) = 5.93×10⁹ kg = 5.9 Mt. The arithmetic is correct. But: (i) Kuznetsov is an empirical rock-blasting formula, not a steel-pulverization law; extrapolating to 80 µm steel is many orders of magnitude outside its calibration; (ii) 150 kT is an arbitrary ~40× reduction of 6 MT; (iii) 3,230 m/s is near shear-wave speed (longitudinal steel ~5–6 km/s); (iv) 50 lossless cycles over 12 s assumes no attenuation, coupling loss, or fracture; (v) no device or mechanism for coupling 150 kT of mechanical energy into the tower is specified; (vi) large steel members were recovered, so “90,000 t steel turned to dust” is false.
- **Correction:** Treat the 6 MT figure as an illustrative extrapolation only; do not present 150 kT as a physical estimate. The dust was dominated by gypsum wallboard, concrete, glass and other building materials, not 90,000 t of steel.
- **Note on P-13:** 1.94 GJ is correct for 49,500 t dropping 4 m; if the 12-floor block fell its full 48 m, the released energy is 23.3 GJ. The thread does not state the 4 m height, making the number ambiguous.

### MP-05 — High — U-235 fission energy is not “~170 MeV in gamma rays”; fusion/fission energy partitions are conflated

- **Evidence:** `[OBSERVED]` P-25 (`3l4kkdyu7f224`): “the fission reaction of Uranium-235 liberates something around ~170MeV of energy in the form of gamma rays.” P-25 (`3l4kkce2d7k2o`): fusion energy “~17MeV kinetic energy ... It doesn't just emit gamma rays like fission.” P-26 (`3l4kkjwoehz2a`): fusion energy “not in the most convenient form (gamma rays, i.e. photons).”
- **Check:** `[OBSERVED]` ENDF/Hyperphysics: U-235 thermal fission ~202 MeV total; fission fragments ~169 MeV (~84%); prompt gamma ~6.6–7 MeV (~3.3–3.5%); prompt neutrons ~5 MeV (~2.5%); beta/delayed ~15 MeV; neutrinos ~12 MeV. D–T fusion 17.6 MeV = 14.1 MeV neutron + 3.5 MeV alpha (kinetic). The thread’s fission statement is wrong by ~25× for gamma; its later fusion statement (“gamma rays”) contradicts its earlier correct kinetic partition.
- **Correction:** Fission energy is predominantly fission-fragment kinetic energy, not gamma rays; fusion D–T energy is neutron/alpha kinetic energy. Photons are a minority channel in both.

### MP-06 — High — Fordow depth is overstated by ~10×; the MOP “useless” conclusion rests on that error

- **Evidence:** `[OBSERVED]` P-52 (`3ls5cmjmgg22b`): “Fordow ... buried under 800m-1km of mountain granite.” P-53 (`3ls5cnn7z7k2b`): “This payload and penetration would make it completely useless in this mission.”
- **Check:** `[OBSERVED]` CNN, CSIS, NYT, New Civil Engineer: main halls ~80–90 m (260–300 ft) underground; one official’s “half a mile” (~800 m) is an outlier. `[OBSERVED]` MOP public penetration: ~18 m of concrete or ~60 m of earth; NPR/National Academies gives ~7.9 m in medium-strength rock. Thus the thread’s “8 m” is close to a rock-penetration estimate, not merely a feet/metres confusion, but it is not reinforced concrete; the solid error is the 800 m–1 km Fordow depth and the claimed “MOP useless” (contested, not established).
- **Correction:** At ~80–100 m the GBU-57 is near the edge of its public capability and depends on geology/aim point; at the claimed 800–1,000 m no conventional penetrator works. The conclusion “MOP is useless” is not established. Also, the MOP was first used in combat on 22 June 2025 (14 MOPs: 12 on Fordow, 2 on Natanz), one day after the thread’s “never used” claim (`3ls5cmco5522b`).

### MP-07 — High — B61-13 is ~360 kt and not a hardened earth-penetrator; the B61-11 is

- **Evidence:** `[OBSERVED]` P-54 (`3ls5cnylurc2b`): “The B61 Mod 13 is an Earth Penetrating Weapon (bunker buster)!” P-54 (`3ls5co7dyrs2b`): “Something like ~700kT is plausible.” P-54 (`3ls5cnylurc2b`): “same physics package as the Mod 7.”
- **Check:** `[OBSERVED]` FAS/Air & Space Forces: B61-13 uses the B61-7 warhead, max ~360 kt, guided tail kit, limited soft-soil coupling, not the reinforced case of the B61-11 (~400 kt, dedicated ground-penetrator). The “~50 planned” figure is a FAS analyst estimate, not an official production quantity. B61-13 is intended to help retire the B83-1 (1.2 Mt), not to replace B61-11.
- **Correction:** B61-13 ≈ 360 kt, B61-7 warhead + B61-12 guidance; B61-11 is the hardened EPW. The “700 kt” and “~342 kg booster payload = B61-13” inference (P-54/P-55 context) is unsupported.

### MP-08 — High — Earth’s magnetic field decline is overstated by ~5–10×; solar-expansion claim is unsupported

- **Evidence:** `[OBSERVED]` P-50 (`3lncdndnvjk2k`): “The earth has lost more than 5% of its mean magnetic field strength over the last two decades. This is a conservative estimate.” and “diameter of the sun has expanded making total eclipse strips/areas 'thinner'.”
- **Check:** `[OBSERVED]` Swarm/CHAOS/IGRF: dipole −1.0% over 2005–2025 (~0.46%/decade); mean surface field −0.38% 2014–2025; regional changes up to ~3.6%. Long-term ~9% over 200 years. The 5%/20 yr claim is ~5× too high for the dipole and, annualized, ~7× the observed global mean surface-field rate (the earlier 13× compares 5% with 0.38% as if the latter were a 20-year figure). Solar radius is not measurably expanding on relevant timescales; eclipse path changes are dominated by lunar recession (~3.8 cm/yr) and orbital geometry.
- **Correction:** Use ~1% dipole over two decades (or ~0.4% mean surface 2014–2025); regional variation is larger but not global. Do not invoke solar expansion.

### MP-09 — Medium — Nuclear-weapons facts: MOAB ~11 t not 2 t; SADM is fission not thermonuclear; Möhne five bombs ~21 t

- **Evidence:** `[OBSERVED]` P-43 (`3ll3ejyuke22a`): “yield was pathetic at around 2 tons. Basically, 4 Mk84s ... same devastating power.” P-37 (`3l63klaifwa2u`, `3l63lvlnwd322`): “SADM ... small thermonuclear warhead ... 10 ton to 100 ton in the 100 pound variant”; “B54 Mod 2 weighing 70 pounds with 0.01-1kT yield.” P-37 (`3l63kkzqfka2l`): “it took 5 bombing raids ... total of 10 tons.”
- **Check:** `[OBSERVED]` MOAB: 8,500 kg H6 × 1.35 ≈ 11.5 t TNT (GlobalSecurity/Reuters). Mk84 fill 429 kg; ~20+ fills. SADM/W54: implosion fission, 10 t–1 kt, B54 Mod 1 58.5 lb, Mod 2 70 lb; not thermonuclear. Möhne: five Upkeep bombs (~4.2 t each, ~21 t) dropped on the night of 16/17 May 1943 before breach; “10 tons” and “5 bombing raids” understate/garble.
- **Correction:** MOAB ≈ 11 t TNT; SADM/W54 = fission, 0.01–1 kt, ~26–32 kg; Möhne = single night, five ~4.2 t bombs.

### MP-10 — Medium — Nuclear-sound thread: solar-temperature comparison, W80 dimensions, nanosecond fireball, and Dirac inference are wrong

- **Evidence:** `[OBSERVED]` P-31 (`3l4s5ehokbp2k`): “100 million Kelvin -- 4-5 times hotter than the atmosphere of the sun.” P-32 (`3l4s5omxxyy26`, `3l4s5qmjsza26`): “W80-Mod4 ... less than 50 centimeters.” / “In a matter of nanoseconds, this will expand to 250 meters or more.” P-33 (`3l4s6atywtq2j`): “34dB drop ... reconstruct the source: ... A Dirac Delta!”
- **Check:** `[OBSERVED]/[DERIVED]` 100 MK is ~6.7× solar core, ~30–100× corona, ~17,000× photosphere. W80 is ~80 cm long × 30 cm diameter; “less than 50 cm” is false for length (true for diameter). A 250 m fireball expansion takes ~0.1–1 s (shock/thermal timescale), not 10⁻⁹ s. A 34 dB drop over 1.9 km cannot be inverted to a flat source without modeling frequency-dependent absorption, microphone response, and shock evolution; the later boxcar/Sinc correction for conventional bombs is sound (`3l53whdjobu2s`, `3l53xcrb2432x`).
- **Correction:** W80 length ~80 cm; use ms–s fireball timescales; state the absorption/microphone model before inferring a source spectrum.

### MP-11 — Medium — Fusion/particle teaching errors: Rutherford voltage, Coulomb-barrier “minimum,” neutron radius, cross-sections

- **Evidence:** `[OBSERVED]` P-22 (`3l4kk6ravfs2o`): “first demonstrated by Lord Rutherford ... utilising 400,000 Volts.” P-23 (`3l4kk7jd4uk2z`): “minimum energy required ... 721,000 Volts.” P-24 (`3l4kkb2kpss2z`): “No experiment has successfully measured a neutron's radius.” P-17 (`3l4fm2lxbqd2n`): “no physics model that predicts cross-sections.”
- **Check:** `[OBSERVED]` Oliphant, Harteck & Rutherford (1934): 400 kV was the generator’s total capability after adding a 100 kV stage; D–D yields were measured down to 20 kV and were too large to measure at 100 kV. The 0.72 MeV Coulomb barrier is a classical contact estimate; tunneling gives nonzero D–D cross-section at keV energies (stellar fusion). Neutron mean-square charge radius is measured (~−0.116 fm²). Nuclear cross-sections are predicted by optical/Hauser–Feshbach/R-matrix/ab initio models and evaluated libraries; “must be measured” is false.
- **Correction:** Credit Oliphant/Rutherford/Harteck; call 721 kV a classical estimate, not a minimum; distinguish measured vs modeled cross-sections.

### MP-12 — Medium — “Li-6/Li-7 fission” and “U-238 fissile” are terminology errors

- **Evidence:** `[OBSERVED]` P-27 (`3l4kkygwf2u2t`): “Li-6 readily undergoes fission, producing the tritium atoms with a total of 4.8MeV.” P-27 (`3l4kl3bk5y22j`): “Lithium-7 can *also* undergo fission if a fast enough neutron collides.” P-27 (`3l4kknqnook2u`): “U-238 ... becomes as fissile as U-233, U-235 and Pu-239 for fast neutrons.”
- **Check:** Li-6(n,α)T is a transmutation/neutron-capture reaction (Q ≈ 4.78 MeV); Li-7(n,n′α)T is endothermic above ~2.8 MeV; neither is fission. U-238 is *fissionable* by fast neutrons, not *fissile* (it cannot sustain a thermal chain reaction). Fast fission cross-sections are comparable (~1 barn), so the physical point is right; terminology is wrong.
- **Correction:** Use “Li-6 neutron capture/transmutation,” “Li-7 neutron-induced breakup,” and “U-238 fast-fissionable.”

### MP-13 — Medium — Pure-fusion and MRR claims are unsupported; MOAB/MRR thread mixes policy with physics

- **Evidence:** `[OBSERVED]` P-44 (`3ll5wanmafw26`, `3ll5wanmbf626`): “pure fusion 'weapons' have existed in a hypothetical extent ... at best they have the same weight-to-yield ratio as TNT.” Also `3lrchwod5622y`: “Pure fusion nukes ... They're possible, they always have been.” Tactical/MRR thread (`3ll3ejlcesc2a`): “US revealed that it has successfully tested a minimal residual radiation weapon.”
- **Check:** No pure-fusion weapon has been demonstrated; inertial-confinement fusion targets require large drivers, and yield-to-weight is far below conventional explosives. “Hypothetical extent before fission was weaponised” is not an established weapon. The 1999 DoE “MRR test” claim is not supported by the cited quote/primary document in the feed; no open evidence of a deployed MRR weapon was found. Treat as `[UNVERIFIED]`/speculation.
- **Correction:** Separate hypothetical pure-fusion concepts from demonstrated weapons; require a primary source for MRR tests.

### MP-14 — Medium — Toropets 11 kT nuclear attribution is unsupported; the TNT bound is arithmetically right

- **Evidence:** `[OBSERVED]` P-34 (`3l5irty6awi2x`): “initial estimates of 11kT. Fireball radius of 180 meters ... height of 130 meters ... Heavy blast damage matches at 550 meters.” P-35 (`3l5ishqqh572l`, `3l5iskzhxnq2l`): “50*17*1*1.65=1.4 kiloton from this house.” / “NATO likely used a stealth tactical nuclear cruise missile.”
- **Check:** `[DERIVED]` 50×17×1 m × 1.65 t/m³ = 1,402 t TNT = 1.4 kt; if stacked 3 m, ~4.2 kt. 11 kT is ~8–26× this upper bound. `[INFERENCE]` The observed fireball/damage can be consistent with a large conventional ammunition explosion; a nuclear burst is not established by fireball radius alone. No independent nuclear-test signature (seismic/radionuclide) is cited.
- **Correction:** Present 11 kT as an unsupported hypothesis, not an estimate; the warehouse calculation bounds a TNT-equivalent fill, not the weapon yield.

### MP-15 — Medium — March 2026 “nuclear strike” claims rely on non-specific signatures; crater scaling is approximate

- **Evidence:** `[OBSERVED]` P-81 (`3mgt3jmwx2k2e`, `3mgt3jmx4w22e`): “US used ... a nuclear weapon on Iran delivered by a cruise missile” / “audio matches a nuclear explosion perfectly.” P-82 (`3mgw36b265c25`): “k = ~0.65 m/kg^(1/3) ... 5 meter radius using Hopkinson-Cranz scaling: 455 kg.”
- **Check:** `[DERIVED]` (5/0.65)³ = 455 kg TNT; correct arithmetic. Hopkinson–Cranz is a blast-overpressure scaling law, not a crater-radius formula; crater radius depends on soil, depth of burst, and explosive type. Rayleigh–Taylor/mushroom-cloud morphology occurs in large conventional and nuclear explosions; audio is not a nuclear-specific discriminant. No primary evidence (seismic, radionuclide, official statement) is provided.
- **Correction:** Treat 455 kg as an order-of-magnitude crater estimate and the nuclear attribution as unverified.

### MP-16 — Medium — Solar/plasma “Electric Universe” claims are unsupported; one coronal-heating point is fair

- **Evidence:** `[OBSERVED]` P-45 (`3ln77iabt3k25`): “atmosphere of the sun much hotter than its surface? We know nothing about the core.” P-46 (`3ln77imfbjk25`): “z-pinches form and even power stars? Is the clown-tier 'dark matter/dark energy' just Birkeland currents...”
- **Check:** `[OBSERVED]` Coronal heating (~1–3 MK vs 5,800 K photosphere) is an open research problem (Alfvén waves, reconnection); the core is constrained by helioseismology and solar neutrinos (~15.7 MK, standard solar model). Stellar energy is nuclear fusion; z-pinch is a laboratory plasma configuration, not a stellar power source. Dark matter/energy evidence (CMB, BAO, lensing, rotation curves, cluster dynamics) is not replaced by Birkeland currents; no quantitative model is offered.
- **Correction:** Keep the coronal-heating question; drop “we know nothing about the core” and the alternative cosmology as established claims.

### MP-17 — Medium — Green flash is standard atmospheric optics; the plasma-flow alternative is unsupported

- **Evidence:** `[OBSERVED]` P-47 (`3lnbyqz43ck2p`): “What if it isn't an optical refraction/dispersion effect ... What if it's a plasma flow around the sun...”
- **Check:** `[OBSERVED]` SDSU/Royal Society: refraction lifts the solar image, dispersion separates colors, scattering/ozone extinction removes blue/violet (and often orange), and mirages magnify the green rim; green flashes occur at sunrise and sunset. A solar plasma flow at 1 AU would not produce a localized seconds-long green flash; no model is given.
- **Correction:** The standard refraction/dispersion/scattering explanation is well established; treat the plasma idea as speculation.

### MP-18 — Medium — E = mc² history: Einstein’s 1905 derivation is not circular or plagiarized; precursors are real

- **Evidence:** `[OBSERVED]` P-61 (`3m5vyqgseee2p`): “in his 1905 paper, Einstein was clearly plagiarizing someone else's work by giving a circular argument.” P-61 (`3m5vyqgsfdm2p`): “Poincaré ... (4/3)mc^2 ... corrects for ... internal pressure.” P-62 (`3m5vyqgsgcx2p`): “E/m=c^2 is built into the aether concept if you identify mu0 with density.”
- **Check:** `[OBSERVED]` SEP/arXiv reconstruction: Einstein’s 1905 paper derives Δm = L/c² from emission of two opposite light pulses, Lorentz transformation of light energy, and energy conservation in two frames; it does not assume the result. The circularity charge (Jammer 1961) was answered by Stachel & Torretti (1982). Poincaré independently developed field momentum and the Poincaré stress (1900; 1905/06) and derived electromagnetic inertia; priority is shared/overlapping, not plagiarism. De Pretto (1903), Umov (1873), Preston (1875) are real precursors of varying rigor. μ₀ is not a mass density; c² = 1/(ε₀μ₀).
- **Correction:** Present the priority dispute as a historical nuance, not a plagiarism finding; remove the “circular” characterization.

### MP-19 — Medium — Cosmology history/claims: Lemaitre/CMB and JWST/Big Bang are misstated; EHT imaging is not “made up”

- **Evidence:** `[OBSERVED]` P-59 (`3lzjd2su7ec2t`): “CMBR/Big Bungus model ... created by ... Georges Lemaitre to argue against the quasi-steady state theory.” P-58 (`3lto35agmbv2c`): “This image they made up? It's not an actual photograph but a machine learning model.”
- **Check:** `[OBSERVED]` Lemaitre proposed the primeval atom (1927/1931), before Hoyle’s steady-state theory (1948); the CMB was predicted by Gamow/Alpher/Herman (1948) and discovered by Penzias & Wilson (1964). JWST has found early galaxies that challenge some formation models but does not “defeat” the CMB/Big Bang. EHT images are maximum-likelihood/regularized reconstructions from VLBI visibilities, not photographs or arbitrary ML fabrications; black holes are supported by stellar orbits (Sgr A*), M87 jet/accretion, and LIGO–Virgo mergers.
- **Correction:** State the standard history and the interpretive status of JWST/black-hole imaging accurately.

### MP-20 — Medium — QM history/claims: Solvay “closed subject,” proton-radius “conspiracy,” sonoluminescence, and “QM fails multi-body” are overstated

- **Evidence:** `[OBSERVED]` P-64 (`3m7fte5w4ck2e`, `3m7fte5wd5c2e`): “Born and Heisenberg declared ... 'closed subject'”; “Von Neumann ... impossibility proofs”; “Bell himself was shocked at Born.” P-65 (`3m7fte5wlwk2e`, `3m7fte5wnv22e`): “proton radius, changed in CODATA”; “JWST ... breaking ... physics”; P-66 (`3m7fte5wnv22e`): “sonoluminescence ... fundamentally breaks the artificial split between chemistry and nuclear physics.” P-68 (`3mahxioiw4c2u`): “quantum formalism fails so hard at the mutli-body stage.”
- **Check:** `[OBSERVED]` No captured source for the 1927 “closed subject” quote; Born/Heisenberg did present QM at Solvay, but “closed” is an embellishment. Von Neumann (1932) ruled out hidden variables under his assumptions; Bell (1966) criticized those assumptions, and Bell (1964/1966) showed local HV cannot reproduce QM while nonlocal HV (Bohm 1952) remain possible. The proton-radius puzzle was largely resolved (CODATA 2018 r_p = 0.8414 fm; muonic 0.8409 fm). Sonoluminescence bubble-fusion claims were not replicated (PRL 89, 104302) and upper bounds are far below claimed signals. Sutcliffe & Woolley (2005) argue molecular *structure* is not rigorously defined without clamped nuclei/Born–Oppenheimer; they do not say QM fails for many-body systems. Cross-ref 05 for Bell/Appendix B.
- **Correction:** Distinguish historical claims from sources; describe the proton-radius and bubble-fusion status accurately; frame the many-body issue as computational/molecular-structure definition, not failure of QM.

### MP-21 — Medium — Orbital stability/Titius–Bode claims: chaos is not “no orbits,” and no electromagnetic/Saturn evidence is given

- **Evidence:** `[OBSERVED]` P-71 (`3mfftbxahlt2k`): “There are essentially no orbits, they all collapse or scatter away over a long enough period of time.” P-72 (`3mfftbxahlv2k`): “why the Earth-Sun-Jupiter orbit is stable (it shouldn't be). This, and the Titus-Bode law ... It cannot be purely gravitational”; “some kind of resonance condition (implying electromagnetism at play)”; “inclination ... aligned to ... Saturn.”
- **Check:** `[OBSERVED]` The general 3-body problem is non-integrable (Poincaré), but hierarchical systems can be stable for billions of years (KAM tori, Hill stability, resonances); Earth–Sun–Jupiter and Moon–Earth are examples. Titius–Bode is an empirical spacing pattern without an accepted physical law; it is not evidence for a fifth force. Earth’s 23.4° obliquity arises from formation/impacts; the Sun’s equator is tilted ~7.25° to the ecliptic, and planetary obliquities are not evidence of Saturn control.
- **Correction:** Replace “no orbits” with “chaotic sensitivity in some regions; hierarchical stability is well understood.” Treat Titius–Bode and Saturn alignment as numerology/opinion.

### MP-22 — Medium — Mars xenon excess has a mainstream radiogenic/loss explanation; “nuclear war only” is non-mainstream

- **Evidence:** `[OBSERVED]` P-74 (`3mfraji6y5w2i`, `3mfraji6y5x2i`, `3mfraji6y5y2i`): “Xenon-129 to Xenon-132 and Krypton-80 ... not replicated ... except Earth and only ... Atmospheric nuclear testing”; “only one mechanism: A nuclear war on Mars”; “ion bombardment and atmospheric loss, neither of which could produce the ratios.”
- **Check:** `[OBSERVED]` Mars ¹²⁹Xe/¹³²Xe ≈ 2.5 is measured (Viking/Curiosity); mainstream explanation: radiogenic ¹²⁹Xe from extinct ¹²⁹I (t½ ≈ 15.7 Myr) plus early atmospheric escape/fractionation (hydrodynamic and impact-driven loss; Science Advances 2024). Brandenburg’s LPARE hypothesis (2023) is a minority proposal; “only explanation” is false. Earth’s atmospheric ¹²⁹Xe excess includes natural ¹²⁹I decay as well as anthropogenic contributions; ⁸⁰Kr anomalies are not unique to nuclear tests.
- **Correction:** Present the xenon data and the mainstream fractionation/radiogenic model; label Brandenburg’s nuclear-war hypothesis as speculative/non-mainstream.

### MP-23 — Medium — Moon–Sun–Pyramid numerology: one factor-of-2 error plus several “exact” claims that are approximate or post-hoc

- **Evidence:** `[OBSERVED]` P-76 (`3msu57hze3m2v`, `3msu57hze3n2v`): “864,000 miles is the radius of the sun”; “exactly 400.” P-77 (`3msu57hze3o2v`): “exactly 400 as well. It has to be.” P-75 (`3msu57gtyrc2v`): “0.5236 meters ... exactly Pi/6 meters.” P-79 (`3msu57rvzv52v`, `3msu57wh2j52v`): latitude = c digits; 299.796 m. P-80 (`3msufyzx33q2v`): “plasma sheath ... would absorb such signals.”
- **Check:** `[OBSERVED]/[DERIVED]` Sun diameter ≈ 865,000 mi, radius ≈ 432,700 mi; 864,000 mi is diameter. Moon/Sun diameter ratio ≈ 400.8, not exact; mean Earth–Moon/Earth–Sun distance ratio ≈ 389 (varies ~363–419); ~108 diameters is approximate (107–111). Petrie’s cubit 523.5–523.7 mm brackets π/6 = 523.599 mm; exactness is post-hoc. The circumference difference πa(√2−1) = 299.80 m follows from assuming the π/6 cubit; it is not independent evidence for c. The ionosphere is transparent above ~10–30 MHz; a “plasma sheath” does not absorb all radio signals.
- **Correction:** Fix the radius/diameter error; describe the 400 and 108 ratios as approximate; classify the remaining coincidences as numerology, not evidence of design or physics.

### MP-24 — Medium — PN-junction explanation confuses band gap with built-in potential and “one-way” flow

- **Evidence:** `[OBSERVED]` P-94 (`3mzoir4octl2k`): “every hole is filled ... only permits one type of charged flow: the electron flowing into the hole.” P-95 (`3mzoiranvtu2k`): “barrier of energy equal to this band gap ... overcome this band gap by putting a forward-biased voltage.”
- **Check:** `[OBSERVED]` In equilibrium, diffusion creates a depletion region of ionized dopants; both electrons and holes contribute to current; reverse leakage/breakdown exist. Built-in potential φ_bi = (kT/q) ln(N_aN_d/n_i²) ≈ 0.6–1.1 V for Si (doping-dependent), not E_g/q = 1.12 V; the barrier is qφ_bi, and forward bias lowers it. The band gap enters indirectly via n_i² ∝ exp(−E_g/kT).
- **Correction:** Distinguish band gap (material property) from built-in potential (junction/doping property); describe bidirectional carrier flow and rectifying barrier.

### MP-25 — Medium — DU claims are misleading; DM63/Challenger 2 compatibility is wrong

- **Evidence:** `[OBSERVED]` P-38 (`3l7nvpqexlf2s`, `3l7nvq2w55q2m`, `3l7nvq5itws2b`): “depleted-uranium nuclear attack”; “horrific cycle of deformed birth”; “DM63 ... compatible with the Challenger-2's 120mm cannon.”
- **Check:** `[OBSERVED]` WHO/UNSCEAR: DU is ~99.8% U-238, weakly radioactive (~60% of natural U per mass), primarily a chemical heavy-metal hazard; contamination is localized; no convincing evidence of congenital malformations or cancer in exposed populations. Calling DU a nuclear/dirty weapon is incorrect. DM63 is a 120 mm smoothbore round; Challenger 2’s L30A1 is rifled and cannot fire it; Challenger 3 uses L55A1 smoothbore.
- **Correction:** Describe DU as a dense, weakly radioactive heavy metal with localized contamination and chemical/radiological risk; correct the tank-gun compatibility.

### MP-26 — Medium — “G neither constant nor independent” is unsupported; experimental limits are tight

- **Evidence:** `[OBSERVED]` P-40 (`3l6vbdrzw5o2q`): “it's neither constant nor is it independent. John Brandenburg proved this decisively.”
- **Check:** `[OBSERVED]` In GR, G is a constant; |Ġ/G| ≲ 5×10⁻¹⁴ yr⁻¹ (3σ) from planetary ephemerides, with pulsar/LLR/CMB bounds at 10⁻¹³–10⁻¹¹ yr⁻¹. Brandenburg’s alternative-gravity work is not accepted as a proof. “Not independent” conflates G with dimensionless ratios (e.g., α, m_p/m_e) and with theories where G varies.
- **Correction:** Treat varying-G claims as speculative extensions constrained by data; do not state Brandenburg’s result as established.

### MP-27 — Medium — “Light is just sound on a medium” is a category error

- **Evidence:** `[OBSERVED]` P-83 (`3mstz2lmvs22v`): “if you understand light, you'd understand it's just sound on a quintessential medium.”
- **Check:** `[OBSERVED]` Light is a transverse electromagnetic wave; sound is a longitudinal mechanical compression wave requiring a medium. Maxwell’s equations give c = 1/√(ε₀μ₀) with no medium; Michelson–Morley and relativity rule out a preferred mechanical aether.
- **Correction:** Both are waves, but not the same phenomenon; analogies must not be presented as identity.

### MP-28 — Medium — Green/CMY/tetrachromacy: CMY is right, RYB “lie” and 12% functional tetrachromacy are overstated

- **Evidence:** `[OBSERVED]` P-48 (`3lnc46eiyxc2p`): “Did you know that this was a lie?” P-49 (`3lncdgzc2xk2k`): “12% of women have ... Tetrachromatic vision.”
- **Check:** `[OBSERVED]` CMY is the standard subtractive primaries; RYB is a traditional approximation with smaller gamut, not a deliberate “lie.” ~12% of women carry an anomalous opsin gene and *may* have four cone types; functional tetrachromacy is rare (1/24 carriers in Jordan et al. 2010) and population prevalence is unknown. The statement “not all of them have a distinct wavelength” partly acknowledges this, but the headline overstates.
- **Correction:** Say “12% are carriers; functional tetrachromacy is rare/uncertain.”

### MP-29 — Low — Explosion scaling and thermodynamics oversimplifications

- **Evidence:** `[OBSERVED]` P-10 (`3l3kv7ix45m2g`): “the r^2 law gets us to 2500, which is close to the ratio of weights!” P-06 (`3l3bs76z7sp2d`): “Temperature = stored energy.”
- **Check:** `[DERIVED]` If lethal radius ∝ Y^½, 10,000× yield gives 100× radius; 50² = 2,500 vs 10,000 is not “close.” Blast overpressure scales closer to Y^(1/3). Temperature is intensive; average translational KE per molecule is (3/2)kT in a monatomic gas, and internal energy includes rotational/vibrational modes.
- **Correction:** Use cube-root blast scaling for yield; distinguish temperature from internal energy.

### MP-30 — Low — EMP claims: outline right, absolutes wrong

- **Evidence:** `[OBSERVED]` P-41 (`3l7nyo3kjuy2m`): “Most people think *any* nuclear weapon produces a massive EMP ... not true! ... must detonate a high yield thermonuclear bomb at high altitudes”; P-41 (`3l7nyodudl22a`): “synchrotron radiation”; P-42 (`3l7nyp6ghkj2y`): “not been studied thoroughly since above atmospheric has been terminated.”
- **Check:** `[OBSERVED]` High-altitude EMP (HEMP) is produced by gamma rays ionizing air (~20–40 km and above), Compton electrons gyrating in the geomagnetic field, and magneto-bremsstrahlung/synchrotron-like emission. Fission devices can produce HEMP; ground/surface bursts produce localized source-region EMP. Atmospheric testing ended in 1963, but HEMP research and simulation continued. 400 km is in the ionosphere/thermosphere, not the dense atmosphere.
- **Correction:** Remove “must be thermonuclear” and “ground bursts produce no EMP”; note continued research.

### MP-31 — Low — Nuclear explosion/atomic teaching oversimplifications

- **Evidence:** `[OBSERVED]` P-19 (`3l4fnbqhgzs25`): “x-rays (same thing as heat but higher energy/frequency)”; P-19 (`3l4fndl7oau2n`): “a chemical explosion can never do this”; P-05: “Why atoms are unstable is sort of an open question”; “origin of binding energy ... open problem.”
- **Check:** X-rays are EM radiation; heat is energy transfer/internal energy. Chemical detonations are weakly ionized at ~3,000–5,000 K, but shaped-charge jets and some explosives can produce plasma; “never” is too strong. Fission instability and nuclear binding are understood via the liquid-drop/shell model and residual strong force/QCD, though ab initio precision is hard.
- **Correction:** Use precise language; distinguish “not quantitatively ab initio” from “open question.”

### MP-32 — Low — WTC mass, 1.94 GJ height, and “granite strongest” details

- **Evidence:** `[OBSERVED]` P-11/P-97: “450,000 mt tower”; P-13: “P=mgh to obtain 1.94GJ”; P-12 context: “granite (the strongest material we have, but brittle vs steel).”
- **Check:** `[OBSERVED]/[DERIVED]` Popular 450–500 kt total mass; Urich/NIST-model estimate ~288,100 t. 1.94 GJ = 49,500 t × g × 4 m; a 48 m drop would be 23.3 GJ. Granite is not the strongest material; steel has much higher tensile strength, and granite is brittle (compressive ~200 MPa vs steel ~250–550 MPa yield).
- **Correction:** State the 4 m assumption and the mass uncertainty; replace “granite strongest” with “hard brittle rock.”

### MP-33 — Low — Battery/PETN speculation, unfulfilled PHYS402, and miscellaneous

- **Evidence:** `[OBSERVED]` Battery thread (`3lbpdbtoz622i`): “They exchanged the separators with a PETN-based charge ... decoder IC ... StarLink.” PHYS402 announcement (`3m47yahz7cs2f`): “coming soon!”; no PHYS402 thread appears in the captured feed through 2026-12-13.
- **Check:** The battery claim is unsupported speculation (no teardown, explosive-residue data, or device evidence); explosives in a battery would require a detonator and power source, and the claimed “decoder IC/StarLink” link is not demonstrated. The PHYS402 thread was never posted in the captured feed; no claims to audit.
- **Correction:** Treat the battery claim as `[UNVERIFIED]/speculation`; note the unfulfilled thread as a coverage fact, not a physics finding.

---

## 5. Already covered by first wave (not re-audited)

The following mirror posts/claims are already addressed in `audits/05-cirnosad-technical-claims.md` and are **not** counted as new findings here:

- **Fine-structure “solution”** (`1 = 8π α(ln(8/α) − 1.615)`, robustness, `8/e^7`, fitted 7): 05 F1–F3, C-01–C-10, C-21–C-22. Posts `3mai4rsdxm22o`, `3mai4ryerjr2o`, `3mai4ryerjs2o`, `3makfbtv2ns2c`, `3makfbzw4fd2c`, etc.
- **Compton rest-frequency extraction** and “independent of ℏ”: 05 F4, N-01, P-10. Posts `3mbexzh6j4k2r` and related.
- **“Derives KG/Dirac/gravity/all QM,” “zero new physics,” “pedagogy proven wrong”:** 05 F5–F6, C-12–C-19, P-01–P-08. Posts `3mcgrt7rl4l25`, `3mcgrtjytrp25`, `3mcgrtjyuqx25`, `3mfrh7rvj7t2q`, `3mfrh7rwx4l2q`, `3mfrhc6bk7d2q`.
- **Photons/Bell/nonlocality/antibunching:** 05 F7, C-14, C-15, P-09, P-11. Includes the Dec 7, 2025 Solvay/von Neumann/Bell historical remarks (P-64), which overlap 05’s Bell section; the new audit only flags the historical overstatements.
- **Correction timeline/LLM validation:** 05 F8–F9, C-04, C-06, C-07.
- **Paper’s Eq. (247) `E=mc²` typo / experimental-claims audit:** `audits/03-experimental-claims.md`; the paper-related E=mc² discussion is not repeated here. The 2025-11-18 public history thread (P-60–P-63) is separate.
- **Schrödinger “not derived/guessed” (2024-09-07, `3l3lbn66byk27`)** is the same thesis as 05 F5; not re-audited.

---

## 6. Coverage statement, confidence, and gaps

**Coverage.** All 4,199 posts were screened; 1,228 matched broad physics/science filters. 41 clusters containing technical claims (837 unique posts) were reviewed; 934 posts were read in full text, including non-technical context inside threads. The item table covers ~97 representative claims across every technical cluster; every substantive quantitative claim identified in the technical posts was checked or explicitly labeled unsupported/opinion. Clusters with no independent technical claim (Oppenheimer/Szilard history, Fermi/Hahn history, structural 9/11 note, AI/cybernetics history, biology/medicine, politics) are listed as excluded or context only.

**Confidence.**
- **High** confidence in arithmetic and standard-physics checks (Q values, fission partition, KE calculations, Earth field, Sun/Earth ratios, PN junction, Rutherford/apparatus, MOP/B61/P-700/MOAB/SADM public facts).
- **Medium** confidence in contested historical details (Solvay “closed subject,” priority disputes) and in open-source weapons estimates (MOP penetration, Fordow exact depth, P-700 operational details).
- **Low/Unverified** for contemporaneous event claims (Toropets, March 2026 Iran strikes) where no primary evidence is supplied; these are labeled `[UNSUPPORTED]` rather than “false” where the physical alternative is possible.
- Confidence that the item table is exhaustive for *physics-bearing* posts is **medium-high**; media/images/video frames not extracted could contain additional technical claims (e.g., charts, equations). Keyword screening can miss purely visual or highly technical posts with no keywords.

**Gaps / next checks.**
- The mirror is a third-party republication; original X posts may have been edited; some quoted-post roots and images are absent from the JSONL.
- Classified/limited-distribution weapons data (MOP penetration, B61-13 details, P-700 launch procedures) are necessarily open-source estimates; findings state public ranges and avoid operational specifics.
- Several claims are video/audio-based (nuclear sound, explosion forensics); only text claims and reported numbers were audited.
- No independent nuclear-test, seismic, or radionuclide data were available for the Toropets/March 2026 claims; those are scored as unsupported, not disproven.
- Biology/medicine/AI/engineering and most historical/political material were intentionally excluded; separate audits cover those domains.

---

## 7. Source list (primary external checks)

- CODATA 2022: https://physics.nist.gov/cuu/Constants/Table/allascii.txt
- ENDF U-235 energy release: https://www.nndc.bnl.gov/sigma/getInterpreted.jsp?evalid=4551&mf=1&mt=458
- Hyperphysics U-235: https://hyperphysics.phy-astr.gsu.edu/hbase/NucEne/U235chn.html
- Oliphant, Harteck & Rutherford 1934: https://royalsocietypublishing.org/rspa/article/144/853/692/3593/Transmutation-effects-observed-with-heavy-hydrogen
- Nature 1934 D–D note: https://www.nature.com/articles/133413a0
- W80: https://www.nuclearweaponarchive.org/Usa/Weapons/W80.html
- Fordow depth: https://www.cnn.com/2025/06/18/middleeast/us-iran-pandoras-box-intl ; https://www.csis.org/analysis/options-targeting-irans-fordow-nuclear-facility ; https://www.nytimes.com/interactive/2025/06/20/world/middleeast/iran-nuclear-fordo-bunker-buster-bomb.html
- GBU-57: https://www.globalsecurity.org/military/systems/munitions/mop-specs.htm ; https://en.wikipedia.org/wiki/GBU-57A/B_MOP
- B61 family/B61-13: https://fas.org/publication/biden-administration-to-build-a-new-nuclear-bomb/ ; https://www.airandspaceforces.com/weapons/b61/
- P-700: https://en.wikipedia.org/wiki/P-700_Granit ; https://www.globalsecurity.org/military/world/russia/ss-n-19.htm ; https://odin.t2com.army.mil/WEG/Asset/P-700_Granit_%28SS-N-19_Shipwreck%29_Russian_Medium-Range_Anti-Ship_Cruise_Missile
- Flight 77/Pentagon: https://www.ntsb.gov/about/Documents/Flight_Path_Study_AA77.pdf ; https://www.govinfo.gov/content/pkg/GOVPUB-D-PURL-LPS112213/pdf/GOVPUB-D-PURL-LPS112213.pdf
- MOAB: https://www.globalsecurity.org/military/systems/munitions/moab.htm ; https://www.reuters.com/article/us-usa-afghanistan-bomb-factbox-idUSKBN17G0W0/
- SADM/W54: https://en.wikipedia.org/wiki/Special_Atomic_Demolition_Munition ; https://en.wikipedia.org/wiki/W54
- Operation Chastise: https://www.iwm.org.uk/history/second-world-war/bombing/dambusters
- Earth magnetic field: https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/futureeo/swarm/swarm-probes-weakening-of-earth-s-magnetic-field ; https://backend.orbit.dtu.dk/ws/portalfiles/portal/415269010/1-s2.0-S0031920125001414-main.pdf ; https://www.gfz.de/en/section/geomagnetism/topics/sources-of-the-earths-magnetic-field/core-field ; https://factchecked.science/field-loss-projections/
- Green flash: https://aty.sdsu.edu/explain/explain.html ; https://royalsocietypublishing.org/rspa/article/126/801/311/2692/Normal-atmospheric-dispersion-as-the-cause-of-the
- Tetrachromacy: https://research.ncl.ac.uk/tetrachromacy/thescience/ ; https://pubmed.ncbi.nlm.nih.gov/20884587/
- Mars xenon: https://mdpi-res.com/d_attachment/geosciences/geosciences-10-00439/article_deploy/geosciences-10-00439-v2.pdf ; https://www.science.org/doi/10.1126/sciadv.adm9921 ; https://arc.aiaa.org/doi/10.2514/6.2023-4772
- Sun/eclipses: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html ; https://www.planetary.org/articles/an-exquisite-cosmic-coincidence ; https://spaceplace.nasa.gov/total-solar-eclipse/en/
- PN junction: https://www.chu.berkeley.edu/wp-content/uploads/2020/01/Chenming-Hu_ch4-1.pdf
- Einstein/Poincaré: https://plato.stanford.edu/entries/equivME/ ; https://arxiv.org/abs/1204.6575
- Sutcliffe & Woolley 2005: https://doi.org/10.1039/b509723c
- Bubble fusion null: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.89.104302
- Proton radius: https://pml.nist.gov/cuu/pdf/RevModPhys.93.025010.pdf
- DU: https://www.who.int/teams/environment-climate-change-and-health/radiation-and-health/environmental-exposure/depleted-uranium
- G bounds: https://www.aanda.org/articles/aa/full_html/2021/03/aa39893-20/aa39893-20.html
- WTC mass: https://www.journalof911studies.com/volume/200703/GUrich/MassAndPeWtc.pdf
- Challenger 2/3 guns: https://www.rheinmetall.com/en/products/tracked-armoured-vehicles/challenger
- CMB history: https://wmap.gsfc.nasa.gov/universe/bb_tests_cmb.html

---

**Bottom-line confidence:** High that the identified quantitative errors (MP-01, MP-05, MP-06, MP-07, MP-08, MP-09, MP-10, MP-24, MP-25) are errors against standard physics/public records; medium-high that the item table captures the substantive non-paper physics claims in this mirror feed; low/unsupported on the contemporaneous-event claims (MP-14, MP-15, P-81) where no primary evidence exists.
