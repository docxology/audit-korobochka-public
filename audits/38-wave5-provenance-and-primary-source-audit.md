# 38 — Wave-5 Deep Provenance and Primary-Source Audit

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 5 — deep provenance/source completion)  
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025; Zenodo record 18109461; DOI `10.5281/zenodo.18109461`; 104 pp.), public claims C-01–C-22, and the 4,199-row third-party Bluesky mirror.  
**Scope:** Close the evidence gaps flagged `†` in audit 32 §6 and the remaining provenance gaps in audits 30/37: archive selected X captures, reopen primary documents where accessible, verify citation identities, and update the claim-register provenance record.  
**Evidence labels:** `[OBSERVED]` directly fetched/read; `[DERIVED]` independent arithmetic/logic; `[INFERENCE]` judgment; `[UNVERIFIED]` inaccessible.  
**Boundary:** artifact/claim-level only; no personal identity, protected-trait, location, mental-state, or intent inference; no operational weapons detail reproduced.

---

## 1. Bottom line

- **No Critical/Major finding changed.** The reopened primary documents confirm the prior directions of `17-MP-01`, `18-ME-09`, `18-ME-01`, `17-MP-07`, `18-ME-15`, `B-11`/`C-05`, and the citation identities for Pippard 1953, Soffer–Weinstein, Huntemann 2014, Marshall–Santos 1988, Wallstrom 1994, Drezet 2023, and Gomila 2025.
- **Archived eight additional X statuses** in `sources/` (direct FxTwitter captures), closing the missing-capture gap identified by `W3-PROV-04`: `1995011430429724895` (photons), `2127144336290979994` (RSA advice), `2001231538495861127` (pre-commitment), `2001235361352327336` and `2001235567531766130` (17 Dec morning thread), `2001238052916879571` (image reply), `2001897790176460855` (19 Dec 0.03% root), and `2006394514479730765` (31 Dec announcement).
- **No new W5 artifact finding** is assigned in this report. Record-level provenance/QA corrections are recorded in `REDTEAM_WAVE5_SYNTHESIS.md` and the claim register is corrected in place (see §4).
- **Remaining limits:** the full X timeline, X edit history, and selective mirror gaps remain inaccessible; the Pippard 1953 and Marshall–Santos 1988 full texts were not obtainable in full (paywall/blocked), only metadata/abstract/search snippets; X root video/images remain untranscribed.

---

## 2. Archived X captures

All files below were retrieved via `https://api.fxtwitter.com/status/<id>` on 2026-12-25 UTC; each JSON reports `code: 200`. They sit beside the existing `sources/x-2001336739877830780-fxtwitter.json`.

| Status ID | Original UTC date | Key text / role | File | SHA-256 |
|---|---|---|---|---|
| `1995011430429724895` | 2025-11-30 06:06:05 | “Photons do not exist. Only the field exists…”; source for `23-EX-01` | `sources/x-1995011430429724895-fxtwitter.json` | `e12ad04dc152d61fec06e4497ed2c781ca5709d22352e0ce54c9c20c7d3552d1` |
| `2127144336290979994` | 2026-11-29 20:55:04 | “If you have any 2048-bit RSA keys, switch to 4096-bits…”; source for `23-EX-02` | `sources/x-2127144336290979994-fxtwitter.json` | `bf3aa91ceb64181f67a6ffc71f99f4f94bacd83338edeef3230a553d9785367f` |
| `2001231538495861127` | 2025-12-17 10:02:34 | Pre-commitment post (`W4-PUB-01`) | `sources/x-2001231538495861127-fxtwitter.json` | `936d729a41965be3afe83d38572bb2123842b18e13c787e5439bbfa3f2bfc6ac` |
| `2001235361352327336` | 2025-12-17 10:17:45 | Morning “Literal apocalypse… Felt a slip in confidence…” (`W4-PUB-01`) | `sources/x-2001235361352327336-fxtwitter.json` | `28196ab9ed2f23c2e9a51176a0d99fe85690a6e9a4f3767d81e27342acbb7b4e` |
| `2001235567531766130` | 2025-12-17 10:18:35 | “Extremely close” | `sources/x-2001235567531766130-fxtwitter.json` | `ca7ecaffcb551957eb492f8c618c7c73e06c450b927b9ce84fd971b974287843` |
| `2001238052916879571` | 2025-12-17 10:28:27 | Image-only reply quoted by the 17:00 root; text empty (`[UNVERIFIED]` image content) | `sources/x-2001238052916879571-fxtwitter.json` | `c7c3f7e1793b291d6871b496ebf1f0f5177fcb649bc43b04ce8567447e166593` |
| `2001897790176460855` | 2025-12-19 06:10:01 | “Fine structure constant. How strange. Accurate to 0.03%…”; supports C-09 | `sources/x-2001897790176460855-fxtwitter.json` | `d09d82783f89957890eca34432a8375a242b8ca0034e9c43738a0a01694499e4` |
| `2006394514479730765` | 2025-12-31 15:58:23 | Paper announcement | `sources/x-2006394514479730765-fxtwitter.json` | `3d1dd06f53e9c4fdd0309395a93a52bb0c8f0978f66c35b6cda84d8c2b70e34f` |

**Check against prior reports (`[OBSERVED]`):** the archived created times match audit 37's live-fetch table (17 Dec 10:02/10:17/10:18/10:28 and 17:00; 19 Dec 06:10:01; 31 Dec 15:58:23; 29 Nov 2026; 30 Nov 2025). The 10:28:27 status is image-only; its text is empty, as audit 37 reported. No quote or date conflict was found.

---

## 3. Primary-source re-verification

`[OBSERVED]` = reopened directly (downloaded PDF/text or fetched page); `[SEARCH]` = search-result snippet/abstract only (the full document was not reopened); `[PRIOR]` = prior audit evidence not re-opened in Wave 5.

| Item / prior finding | Minimum evidence checked | Result | Confidence |
|---|---|---|---|
| **ASCE Pentagon report** (`17-MP-01`, `18-ME-09`) | Reopened `https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=860488` (ASCE, Jan 2003) and extracted text. | `[OBSERVED]` “181,520 lb,” “460 knots (780 ft/s),” “angle of approximately 42 degrees,” “310 ft” from impact, and “10 in. concrete.” Confirms the ASCE geometry/mass/speed used in the W3/W4 findings. | High |
| **NIST NCSTAR 1-3B / NCSTAR 1** (`18-ME-01`) | Reopened `https://nvlpubs.nist.gov/nistpubs/Legacy/NCSTAR/ncstar1-3b.pdf`; extracted text. | `[OBSERVED]` “roughly 0.25 percent to 0.5 percent of the 200,000 tons of steel”; NCSTAR 1 snippet: “Roughly 200,000 tons of steel were used in the construction of the two WTC towers.” Confirms the two-tower 200,000 short-ton nuance. | High |
| **Pippard 1953** (`C-01`) | Search-indexed Royal Society article page/abstract and full-text snippet. | `[SEARCH]` “It is suggested that this result throws doubt on the phenomenological theory of F. and H. London…” Confirms the contradiction; direct Royal Society PDF fetch returned an HTML block. | High on quote; full text not reopened |
| **Marshall & Santos 1988** (`[76]`, `15-CIT2-05`) | Search for *Stochastic optics: A reaffirmation of the wave nature of light*, Found. Phys. 18:185–223 (1988). | `[SEARCH]` Metadata/identity confirmed; full text remains paywalled. Prior note that content remains `[UNVERIFIED]` stands. | High metadata |
| **Soffer & Weinstein** (`C-02`) | Search result for *Resonances, radiation damping and instability in Hamiltonian nonlinear wave equations*, Invent. Math. 136:9–74 (1999). | `[SEARCH]` Confirms journal, volume, pages, year; no “indefinite Rabi oscillations” result. | High |
| **Huntemann et al. 2014** (`B-11`/`C-05`) | Search result arXiv:1407.4408, *Improved limit on a temporal variation of m_p/m_e from comparisons of Yb⁺ and Cs atomic clocks*. | `[SEARCH]` Confirms the Yb⁺/Cs comparison and m_p/m_e constraint; not a `10⁻¹⁸` electron-mass stability measurement. | High |
| **Wallstrom 1994** (`E-01` prior art) | Search result Phys. Rev. A 49, 1613, *Inequivalence between the Schrödinger equation and the Madelung hydrodynamic equations*. | `[SEARCH]` Confirms existence and title. | High |
| **Drezet 2023** (`E-01`) | Search result *Quantum Solitodynamics: Non-linear Wave Mechanics and Pilot-Wave Theory*, Found. Phys. (2023). | `[SEARCH]` Confirms journal/article. | High |
| **Gomila 2025** (`E-01`) | Search result Phys. Rev. Research 7, 033276 (2025), DOI `10.1103/l3xp-yrrv`. | `[SEARCH]` Confirms journal/volume/DOI. | High |
| **Dirac quotation** (`W4-PAPER-05`) | Search result arXiv:2301.13275 quoting a Dirac 1975 lecture published 1978: “Hence most physicists are very satisfied with the situation…”. | `[SEARCH]` Provides a likely primary venue (1975 lecture, published 1978) beyond Kragh 1990 p. 184; the paper still supplies no reference/page. The uncited-quote finding stands. | Medium–High |
| **Rydberg/Pickering history** (`W4-PAPER-01`) | Lund University scan of Rydberg's 1889/1890 memoir; Pickering 1896 history result. | `[SEARCH]` Rydberg's memoir is a neutral-element series study; Pickering reported “peculiar spectra” in 1896, later identified as ionized helium. Confirms the anachronism. | High |
| **Compton 1923 energy** (`W4-PAPER-03`) | Search result for Compton's 1923 *Physical Review* paper, molybdenum Kα. | `[SEARCH]` Mo Kα wavelength 0.0711 nm corresponds to ~17.44 keV, below 511 keV; confirms the modern-data attribution issue. | High |
| **Khrennikov 2010** (`C-03`) | Search results for PCSFT papers: Found. Phys. 41:317–329 (2011) and other records; no Found. Phys. 40:532–563 match. | `[SEARCH]` Supports the prior “no matching record for the cited 40:532–563” conclusion; PCSFT is real but the exact citation remains unmatched. | High on absence |
| **B61-13 fact sheet** (`17-MP-07`) | Official DoD fact sheet `https://media.defense.gov/2023/Oct/27/2003329624/-1/-1/1/B61-13-FACT-SHEET.PDF` via search snippet. | `[SEARCH]` “The B61-13 will replace some of the B61-7s…”; “yield similar to the B61-7” (public max figure for B61-7 is ~360 kt). Confirms the yield/role direction; not a dedicated earth-penetrator program. | High on role; High on public yield |
| **MOAB** (`18-ME-15`) | Search results for GBU-43/B. | `[SEARCH]` Total weight 21,715 lb (~9,850 kg); 18,739 lb (8,500 kg) H-6 fill. Confirms prior MOAB weight correction. | High |
| **US third atomic bomb** (Wave-5 mirror finding `W5-MIR-03`) | Search results: Los Alamos “A Tale of Two Bomb Designs” (a third bomb was forthcoming), National Geographic history article. | `[SEARCH]` Confirms the public claim “the US had no more nuclear bombs after Nagasaki” is false. | High |

**Items left inherited (`†`) and unchanged:** Urich WTC mass model (288,100 t) not reopened; ENDF MT458 table not re-queried directly (search corroborates 202.79 MeV total / ~6.6 MeV prompt γ); Swarm/IGRF surface-field 0.38% figure not reopened; OpenAI classifier withdrawal figures not re-fetched; sonoluminescence PRL full texts not reopened; Poincaré 1906/1908 original texts not reopened. These remain bounded as in audits 32/37.

---

## 4. Claim-register corrections applied in Wave 5

The evidence register `sources/cirnosad-claims.md` still contained stale pre-W4 caveats. Corrected in place (record correction, not a new artifact finding):

- **Mirror count caveat:** “198 rows” → **199 rows / 203 footer-date occurrences** (audit 30 recount).
- **Feed description:** “Full public author feed” → **mirror feed: 4,181 main rows + 18 context rows; selective relative to X (~1.3% of the X profile counter)**.
- **Date convention:** original footer/X dates where available; mirror `createdAt` shown in parentheses; the claim-register row dates updated accordingly.
- **C-07:** added the follow-up “So no one relies on the above incorrect formula” (`3makdpnlznk2w`) and noted the exact C-07/C-21 post mapping remains unresolved.
- **C-08:** “Contradicts C-06” → **later contradicted by C-06/Appendix C** (C-08 is 18 Dec 05:25; C-06 is 19 Dec 04:33).
- **C-09:** added source `3makfowjtwe2c` for the `8/e^7`/2-ppm remark; clarified absolute vs relative error.
- **C-10:** split the unexplained “7” from the standard Bohr identity `c/v₁ = 1/α`.
- **C-14:** “non-existence of photons” → **calls the photon mythical / argues non-ontic**; the antecedent of “I disprove this” is the Schrödinger non-derivability claim.
- **C-21:** added the numeric γ=1.615 disproof (mass ratio 0.64395; root α=0.012614; +72.86% vs α).
- **C-22:** corrected the “8 from ring geometry” note: the log's 8 is the Kelvin/Neumann thin-ring constant and is supported; the prefactor 8π = 2πγ² at fitted γ=2 (rejected p. 97); `2πγ² ≠ 8`; the “7” remains unexplained.
- **C-01/C-02/C-12/C-18:** source/rkey and quote-precision notes aligned with audit 37 (`3mai4ryerjr2o` for C-02; `3makfowjtwe2c` for C-09; announcement date; omitted C-18 sentence noted).

---

## 5. New findings in this report

**None.** No new artifact-level finding is raised by provenance/source work. The archive and source checks confirm existing findings and close `W3-PROV-04`'s missing-capture gap for the eight listed statuses. All remaining gaps are limits, not new defects.

---

## 6. Limitations

- The full X timeline, reply trees, and edit history remain login-walled; only selected public statuses and the permissioned Bluesky mirror were available.
- The mirror is selective and third-party; absence from the mirror is not absence from X.
- Pippard 1953, Marshall & Santos 1988, and some other full texts remain paywalled or blocked; findings relying on them use abstracts/search-indexed quotations and are marked accordingly.
- X images/video (including the 17 Dec image reply and the 19 Dec removed-image post) were not OCRed or transcribed.
- No personal identity, protected-trait, private-location, mental-state, or intent inference is made; no operational weapons design content is reproduced.
