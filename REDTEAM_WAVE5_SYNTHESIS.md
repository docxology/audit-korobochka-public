# Fifth-Wave Deep Audit Synthesis — *Relativistic Soliton Mechanics*

**Audit ID:** `audit-korobochka-2026-12-24` (Wave 5 — deep residual/provenance audit)
**Audit date:** 2026-12-25. **Artifact:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461 (DOI `10.5281/zenodo.18109461`), 104-page PDF; public claims C-01–C-22 and the third-party Bluesky mirror (4,199 rows).
**Companion register:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) — canonical normalized register, duplicates, errata, and programmatic counts.
**Wave-5 reports:** [38](audits/38-wave5-provenance-and-primary-source-audit.md) (provenance & primary sources), [39](audits/39-wave5-deep-equation-and-model-audit.md) (deep equation/model checks), [40](audits/40-wave5-residual-mirror-and-history-audit.md) (residual mirror/biomedical/history).
**Overall verdict:** **NO-GO unchanged** (see [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md)).

---

## 1. Bottom line

Wave 5 is a deep residual pass rather than another re-scoring of the already-normalized register. It:

- **Archived eight missing X status captures** in `sources/` (direct FxTwitter JSON), closing the W3 `W3-PROV-04` missing-capture gap for the core fine-structure, morning-thread, photons, RSA, and announcement statuses.
- **Reopened primary documents** where accessible: ASCE *Pentagon Building Performance Report* (`181,520 lb`, `780 ft/s`, `42°`, `310 ft`, 10 in concrete) and NIST NCSTAR 1-3B (`0.25–0.5%` of `200,000 tons`); search-confirmed Pippard 1953, Soffer–Weinstein 1999, Huntemann 2014, Marshall–Santos 1988, Wallstrom 1994, Drezet 2023, Gomila 2025, Dirac 1975 quote context, Rydberg/Pickering history, Compton 1923 Mo Kα energy, and MOAB/B61-13 facts. **No prior direction changed.**
- **Ran a deep equation/model recheck** (`checks/verify_wave5_deep.py`): Eq. (147) expansion, coupling relations, `[ψ]=3/2` dimension bookkeeping, Appendix C parameter space, 1D-vs-3D mode spectrum, `8/e^7`, and Compton frequency. **No new equation defect.**
- **Screened the residual mirror** (4,199 rows; 158 technical-keyword clusters; previously unaudited 2024-09-02 vaccine and 2024-09-29 lactation clusters read in full) and recorded **3 new Wave-5 findings**: 0 Critical, 0 Major, 1 Medium, 2 Minor (`W5-MIR-01`–`03`).
- Corrected the stale claims register (`sources/cirnosad-claims.md`) and fixed two malformed pipe-escaping cells in the Wave-4 paper-gap report.
- **No new Critical or Major artifact finding; NO-GO unchanged.**

**Updated normalized total:** **350 active rows = 16 Critical / 78 Major / 135 Medium / 121 Minor** (base 347 + 3 W5 findings; raw row counts with overlap caveat).

---

## 2. New Wave-5 findings

| ID | Norm. sev. | Short finding | Location | Confidence |
|---|---|---|---|---|
| **W5-MIR-01** | **Medium** | 2024 vaccine thread: “mRNA entered the nucleus of many cells” and “deadly spike proteins” in neurons; IgG4-RD/“cytokinopathy”/organ-rejection leap; “30% saline” unsupported. | Mirror `3l37ihpojxz2q`, `3l37ihqrxjm2x`, `3l37ihquoi327`, `3l37ihqxfx22o` (2024-09-02) | High on nucleus/cytoplasm; medium-high on IgG4/clinical |
| **W5-MIR-02** | **Minor** | Lactation anatomy: “mammary glands consist of 20 alveolus” conflates lobes and alveoli; human breast has 15–20 **lobes**, each with many alveoli. | Mirror `3l5d5dfifzb2l` (2024-09-29) | High |
| **W5-MIR-03** | **Minor** | “US had no more nuclear bombs after Nagasaki” is false; a third bomb was forthcoming/being prepared. | Mirror `3l37jxj72ab2i` (2024-09-03) | High |

Details and sources are in [audit 40](audits/40-wave5-residual-mirror-and-history-audit.md).

---

## 3. Deep verification results

### 3.1 Provenance and source audit (audit 38)

- **X captures archived:** `1995011430429724895` (photons, 2025-11-30), `2127144336290979994` (RSA advice, 2026-11-29), `2001231538495861127` (pre-commitment), `2001235361352327336`/`2001235567531766130` (17 Dec morning thread), `2001238052916879571` (image reply), `2001897790176460855` (19 Dec 0.03% root), `2006394514479730765` (31 Dec announcement). All 8 returned `code: 200`; file hashes are recorded in audit 38 §2.
- **Primary-source confirmations:** ASCE report and NIST NCSTAR 1-3B reopened directly; other citations search-confirmed; no prior finding reversed. The Dirac quote is likely a 1975 lecture published in 1978 (quoted in arXiv:2301.13275), still uncited in the paper (`W4-PAPER-05` stands).
- **Claims register repaired:** 199 rows/203 footer dates; mirror selectivity; original dates; C-07 follow-up; C-08 chronology; C-09 `8/e^7`; C-14 photon wording; C-21 numeric disproof; C-22 corrected “8” explanation.

### 3.2 Deep equation/model checks (audit 39)

- Reproduction script: `python3 checks/verify_wave5_deep.py` → all checks ran; Eq. (147) residual `0.0`; coupling `κg1² = 2q²/m` and Eq. (168) `= q²/m`; `[ψ]=3/2` makes one-ψ monomials dimension 7/2; Eq. (254)/(256) root and sensitivity reproduced; 3D mode ratio `√14/3 ≈ 1.2472`; `8/e^7` relative error −0.031475% and absolute 2.30 ppm; Compton frequency `123.5589965 EHz`; ratio 2π.
- Appendix C: the no-real-root result for the geometric `γ=1/(2π)` is conditional on `β=κ=1` (Lambert argument −3.9489 < −1/e). Reaching CODATA α for that γ would require an absurdly small `βκ`, so the paper's rejection stands under its stated parameter path; this is a nuance, not a new defect.
- **No new equation/model finding**; all previously registered defects stand.

### 3.3 Residual mirror/history audit (audit 40)

- 4,199 rows parsed; 4,181 main + 18 context; 3,444 rows have no exact rkey citation in prior audits; 158 technical-keyword clusters screened; the previously unaudited 2024 vaccine and lactation clusters read in full. Full cluster dispositions are in audit 40 §3.
- New findings: the three W5-MIR rows above. No new Critical/Major. No prior finding withdrawn.

---

## 4. Corrections and audit-QA items

| # | Item | Correction | Source |
|---:|---|---|---|
| 1 | `sources/cirnosad-claims.md` | Stale “198 rows” caveat → **199 rows / 203 footer dates**; mirror description corrected to 4,181 main + 18 context (selective); original footer/X dates used; C-22 “8=2πγ²” corrected; C-14 photon wording; C-07 follow-up; C-08 chronology; C-21 numeric disproof. | audit 38 §4; audit 37 |
| 2 | `audits/33-final-paper-gap-hunt.md` | Two W4-PAPER table rows contain raw pipe characters in math cells; escaped to `\lvert...\rvert` so Markdown tables parse. | Wave-5 QA |
| 3 | Audit 32 inherited `†` list | Reopened ASCE and NIST NCSTAR 1-3B directly; search-confirmed other source identities; remaining paywalled items remain marked `†`. | audit 38 §3 |
| 4 | `W3-PROV-04` missing X captures | Eight captures added to `sources/`; remaining X limits unchanged. | audit 38 §2 |
| 5 | `W4-PAPER-05` Dirac quote | Source pointer improved (1975 lecture published 1978; quoted in arXiv:2301.13275; Kragh 1990 p. 184); the paper still lacks a citation. | audit 38 §3 |
| 6 | `W4-PAPER-01`/`W4-PAPER-03` | Rydberg/Pickering and Compton Mo Kα (~17.44 keV) checks confirmed. | audit 38 §3 |

No prior withdrawn/false-positive item was resurrected: `15-CIT2-01` stays withdrawn; Eq. (166) stays a false positive as an equation defect; the `g=1` subclaim caveat remains.

---

## 5. Residual limits

- Full X timeline, reply trees, and edit history remain login-walled; only selected statuses/captures and the permissioned mirror are available.
- Mirror: selective (~1.3% of the X counter), third-party, sometimes with capture-time `createdAt`; image/video posts were not exhaustively OCRed.
- Pippard 1953 and Marshall–Santos 1988 full texts remain paywalled/blocked; metadata/search abstracts used.
- The paper's nonlocal sector, soliton solution, dimension-6 enumeration, and future completion remain unconstructed/unverified.
- No personal identity, protected-trait, private-location, mental-state, or intent inference; no operational weapons/jailbreak detail.

---

## 6. Final verdict

**NO-GO unchanged.** Wave 5 confirms the W4 conclusions, closes the main provenance-capture gap, adds reproducible deep checks, and records three additional lower-severity public-claim errors without changing the critical picture. The updated normalized register is **350 active rows: 16 Critical / 78 Major / 135 Medium / 121 Minor** (raw row counts with overlap caveat). **GO-WITH-CONDITIONS** remains limited to critical study with the caveats pinned in [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md).

**Links:** [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) · [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md) · [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md) · [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md) · [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) · [audit 38](audits/38-wave5-provenance-and-primary-source-audit.md) · [audit 39](audits/39-wave5-deep-equation-and-model-audit.md) · [audit 40](audits/40-wave5-residual-mirror-and-history-audit.md).

*End of Wave-5 synthesis.*
