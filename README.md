# audit-korobochka

Defensive audit of the technical claims in:

- Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record `18109461`, DOI [`10.5281/zenodo.18109461`](https://doi.org/10.5281/zenodo.18109461) — 104-page draft PDF.
- Public technical claims of `@cirnosad` on X (`https://x.com/cirnosad`) and its permissioned Bluesky mirror (`@cirnosad.bsky.social`).

**Audit date:** 2026-12-24. **Waves completed:** first, second, third (six-team validation, audits 25–30), fourth (final validation, audits 31–35 and 37; no audit 36 exists), fifth (deep provenance/equation/residual mirror audit, audits 38–40), sixth (exhaustive residual mirror/media/citation audit, audits 41–42), seventh (residual-gap/operator-basis audit, audit 43), eighth (source-closure and inner-consistency audit, audit 44), and ninth (source-closure and claim-completeness audit, audit 45).
**Overall verdict:** **NO-GO** unchanged on treating the artifact as an established derivation of quantum mechanics or the fine-structure constant, and **NO-GO** on amplifying the public “fine structure mystery solved / proven / no postulates” claims. The artifact is a conditional, heavily calibrated spinless reconstruction with no soliton solution and an unspecified nonlocal kernel; the headline public fine-structure claim is contradicted by the paper's own Appendix C. The second wave added a Critical field-normalization defect in the “unique Lagrangian” proof (`16-GAP-01`), full 256/256 equation coverage, 82/82 citation coverage, and mirror/external audits. The third wave revalidated load-bearing findings, found no new Critical/Major equation defect, and corrected inflated severities. Wave 4 revalidated all 16 Critical and 78 Major rows and added 24 findings; Wave 5 added 3 residual findings and deepened provenance/equation checks; Wave 6 screened all 242 technical mirror clusters, OCRed 66 paper-adjacent images, and added 4 residual findings; Wave 7 added 1 Minor operator-basis finding and logged remaining access limits. The current normalized register is **16 Critical / 78 Major / 138 Medium / 123 Minor** across **355 active rows**. See [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md), [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md), [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md), [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md), [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md), [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md), [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md), and [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md).

**Methodology:** [`METHODOLOGY.md`](METHODOLOGY.md) — scope, evidence labels, CogSecSkills application, severity rubric, wave workflow, and verification gates.

**Public-copy note:** This repository includes reports, checks, and curated source notes, but omits raw third-party captures (the Zenodo PDF/full-text extraction, raw X JSON, and the 4,199-row Bluesky mirror dataset). Links to those files refer to the private evidence set; see [`sources/README.md`](sources/README.md).

**Wave-7 status (2026-12-25):** residual-gap closure added 1 Minor finding (`W7-OP-01`); no new Critical/Major finding. Remaining access-limited items are tracked in [`OPEN_GAPS.md`](OPEN_GAPS.md). Normalized register: **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor** (raw row counts with overlap caveat); **NO-GO unchanged**.

**Wave-8 status (2026-12-25):** source-closure pass resolved Figure 5 provenance and identified the X root video as a third-party explainer (not author evidence); inner numeric cross-reference scan found no out-of-range or broken references. **No new findings.** Register remains **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor**; remaining gaps are in [`OPEN_GAPS.md`](OPEN_GAPS.md).

**Wave-9 status (2026-12-25):** closed Figure 4 source (Onnes Comm. Leiden 124c, 1911) and recovered the 3.6% formula image (classical vortex-ring energy; still unreproducible); verified Peacock `[38]` thesis and Bohm `[7]`; abstract-claim/equation/section completeness matrix added. **No new findings.** Register remains **355 active rows — 16 Critical / 78 Major / 138 Medium / 123 Minor**.

## Read in this order

1. [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) — canonical normalized register (Critical/Major/Medium/Minor), validation status, duplicates/false positives, W3 errata, and Wave-4/5/6/7/8/9 findings and errata; 355 active row-level issues.
2. [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md) — ninth-wave source-closure and claim-completeness pass; no new findings.
3. [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md) — eighth-wave source-closure pass; no new findings.
4. [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md) — seventh-wave residual-gap/operator-basis audit and 1 new `W7-*` finding.
5. [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md) — sixth-wave exhaustive mirror/media/citation audit and 4 new `W6-*` findings.
6. [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md) — fifth-wave deep audit results, provenance/source completion, equation checks, 3 new `W5-*` findings, and corrections.
7. [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md) — fourth-wave final validation results (all 16 Critical and 78 Major rows revalidated), 24 new `W4-*` findings, severity calibration, corrections, and residual limits.
8. [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md) — third-wave validation results, corrections, false positives, and remaining gaps.
9. [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md) — final synthesis, severity dashboard, top findings, residual uncertainty, correction priorities.
10. [`FULL_ISSUE_REGISTER.md`](FULL_ISSUE_REGISTER.md) — raw unified register: 90 canonical first-wave rows + 207 new second-wave findings + 26 confirmations/duplicates + 15 audit-QA corrections + 24 Wave-4 new findings + 3 Wave-5 new findings + 4 Wave-6 new findings + 1 Wave-7 new finding = 370 traceable IDs.
11. [`OPEN_GAPS.md`](OPEN_GAPS.md) — persistent ledger of remaining inaccessible/`[UNVERIFIED]` items and external access limits.
12. [`EQUATION_CROSSWALK.md`](EQUATION_CROSSWALK.md) — all 256/256 numbered equations with status, severity, assessment, and source report.
13. [`SECTION_CROSSWALK.md`](SECTION_CROSSWALK.md) — all 76/76 sections/subsections/appendices with page, audit coverage, finding IDs, and verdict.
14. [`RED_TEAM_AUDIT.md`](RED_TEAM_AUDIT.md) — first-wave synthesized red-team audit and canonical A/B/C/D/E master register.
15. [`sources/cirnosad-claims.md`](sources/cirnosad-claims.md) — public claim register C-01–C-22 with exact quotes, original-date caveats, and access limits.
16. Detailed audit reports:
   - [`audits/00-foundations-ontology.md`](audits/00-foundations-ontology.md) — §§1–5, 12, Appendices A–C; ontology, history, Bell/photon/alpha claims.
   - [`audits/01-kinematics-wavefunction.md`](audits/01-kinematics-wavefunction.md) — §§6–9; Planck/de Broglie, wavefunction, KG dispersion.
   - [`audits/02-lagrangian-qm.md`](audits/02-lagrangian-qm.md) — §10 and §11.2; Lagrangian, gauge coupling, Klein–Gordon/Schrödinger, London equation signs.
   - [`audits/03-experimental-claims.md`](audits/03-experimental-claims.md) — §11 and Appendices A/C; blackbody, superconductivity, hydrogen, Compton, tables.
   - [`audits/04-citation-integrity.md`](audits/04-citation-integrity.md) — reference existence, attribution, and claim-support review (42 claim comparisons).
   - [`audits/05-cirnosad-technical-claims.md`](audits/05-cirnosad-technical-claims.md) — @cirnosad public technical claims, numerical reproduction, contradiction timeline.
   - [`audits/06-red-team-cogsec.md`](audits/06-red-team-cogsec.md) — CogSecSkills Red-Team Review, Claim-Evidence Audit, Source Credibility Evaluation, vulnerability catalog, go/no-go.
   - [`audits/07-literature-replication.md`](audits/07-literature-replication.md) — prior art, no-go results, experimental bounds, replication record.
   - [`audits/08-adversarial-narrative.md`](audits/08-adversarial-narrative.md) — independent adversarial narrative and steelman/rebuttal.
   - [`audits/09-equations-001-067.md`](audits/09-equations-001-067.md) — all 67 equations 1–67 tabulated; 5 new Low findings.
   - [`audits/10-equations-068-135.md`](audits/10-equations-068-135.md) — all 68 equations 68–135 tabulated; sign audit and 5 new Low findings.
   - [`audits/11-equations-136-198.md`](audits/11-equations-136-198.md) — all 63 equations 136–198 tabulated; 2 new Low findings plus confirmations of Eq. 147/168/198.
   - [`audits/12-equations-199-299.md`](audits/12-equations-199-299.md) — all 58 equations 199–256 (filename retained from assignment) tabulated; 8 new findings including Eq. 213 missing `1/c`, Eq. 234 missing `2π`, Eq. 235 nonexistent pole.
   - [`audits/13-figures-tables-typography.md`](audits/13-figures-tables-typography.md) — 8 figures, 2 tables, 21 findings (published unfinished §11.3, Fig. 3 scale off 10¹⁸, Fig. 6 axis, Table 1 Tl-208 kinematic-bound violation).
   - [`audits/14-history-factual-claims.md`](audits/14-history-factual-claims.md) — 87-row historical checklist; 14 findings (Planck priority claim false, Feynman/Dirac epigraph, blackbody chronology, Compton priority).
   - [`audits/15-citation-gap-audit.md`](audits/15-citation-gap-audit.md) — closes 82/82 reference coverage; resolves `[7]`, `[38]`, `[71]`; `[76]` still inaccessible; CIT2-01 withdrawn after rendered-page check.
   - [`audits/16-second-pass-gap-hunter.md`](audits/16-second-pass-gap-hunter.md) — independent gap hunt; 24 findings including Critical GAP-01 normalization and High GAP-02–GAP-07.
   - [`audits/17-mirror-physics-claims.md`](audits/17-mirror-physics-claims.md) — full-feed mirror physics/science claims; 97-row claim table, 33 findings (8 High).
   - [`audits/18-mirror-engineering-claims.md`](audits/18-mirror-engineering-claims.md) — full-feed mirror engineering/WTC/Pentagon/ordnance claims; 22 findings (3 Critical, 9 High).
   - [`audits/19-mirror-ai-cs-claims.md`](audits/19-mirror-ai-cs-claims.md) — full-feed mirror AI/CS/semiconductor claims; 68-row checklist, 25 findings (7 High).
   - [`audits/20-mirror-inventory-timeline.md`](audits/20-mirror-inventory-timeline.md) — full 4,199-post categorization, 242-cluster index, paper-adjacent register, chronology; 18 findings.
   - [`audits/21-symbolic-numerical-verification.md`](audits/21-symbolic-numerical-verification.md) — 126-row symbolic/numerical verification, reproducible snippets; confirms first-wave errors and adds Eq. 102/136 minor defects.
   - [`audits/22-report-consistency-audit.md`](audits/22-report-consistency-audit.md) — audit-QA corrections RC-01–RC-15 (applied to first-wave reports; not artifact findings).
   - [`audits/23-external-x-claims.md`](audits/23-external-x-claims.md) — additional technical X clusters not in the mirror; 7 findings (photons/E=hf; RSA/sntrup761 migration advice; crypto/factoring; AI compression; transformer; Sahara geophysics).
   - [`audits/24-provenance-metadata.md`](audits/24-provenance-metadata.md) — record/file/metadata/versioning/citation provenance; 12 findings (no license, owner profile “Deleted user”, no peer review, downstream Zaiken misstatement, citation-count inconsistency).
   - [`audits/25-redteam-math-validation.md`](audits/25-redteam-math-validation.md) — third-wave math/equation validation across all 256 equations; 90 consolidated rows; no new Critical/Major/Medium equation defect; 4 Minor findings; Eq. 173/102 corrections.
   - [`audits/26-redteam-foundations-validation.md`](audits/26-redteam-foundations-validation.md) — foundations/ontology/literature validation; 56 required-tier IDs (48 validated, 3 partial, 5 duplicates); 5 new W3-FND findings (1 Major, 4 Medium).
   - [`audits/27-redteam-experimental-citation-validation.md`](audits/27-redteam-experimental-citation-validation.md) — 78 experimental/figure/history/citation rows + 10 C rows; 82-reference recheck; 3 new W3-EC Minor findings; citation tally 67 OK/11 minor.
   - [`audits/28-redteam-mirror-validation.md`](audits/28-redteam-mirror-validation.md) — 24 mirror Critical/High findings revalidated (22 validated, 2 partial, 0 false positives); MP/ME overlap map; 3 residual W3-MIR findings.
   - [`audits/29-redteam-aics-external-validation.md`](audits/29-redteam-aics-external-validation.md) — 25 AI/CS + 7 external-X findings revalidated; 5 W3-AI findings; CIRG/EX-03 correction; mirror crypto screen.
   - [`audits/30-redteam-provenance-validation.md`](audits/30-redteam-provenance-validation.md) — 12 PROV + 18 INV + 22 C rechecked; 6 W3-PROV findings; corrected counts/dates; severity normalization.
   - [`audits/31-final-critical-validation.md`](audits/31-final-critical-validation.md) — all 16 Critical rows revalidated (16/16 Validated); severity calibration and corrections.
   - [`audits/32-final-major-validation.md`](audits/32-final-major-validation.md) — all 78 Major rows revalidated (70 Validated, 5 Partially validated, 3 Duplicate); no new Major.
   - [`audits/33-final-paper-gap-hunt.md`](audits/33-final-paper-gap-hunt.md) — paper-wide gap hunt; 7 new Minor `W4-PAPER` findings; no new Critical/Major/Medium.
   - [`audits/34-final-mirror-gap-hunt.md`](audits/34-final-mirror-gap-hunt.md) — mirror/external gap hunt; 7 new `W4-MIR` findings (3 Medium, 4 Minor); two prior corrections.
   - [`audits/35-final-numeric-validation.md`](audits/35-final-numeric-validation.md) — numeric/factual validation; 1 new Minor (`W4-NUM-01`); known non-errors and errata confirmed.
   - [`audits/37-final-public-claim-audit.md`](audits/37-final-public-claim-audit.md) — C-01–C-22 recheck; 9 new `W4-PUB` findings (1 Major, 4 Medium, 4 Minor); 9 W4-COR corrections. (No audit 36 exists.)
   - [`audits/38-wave5-provenance-and-primary-source-audit.md`](audits/38-wave5-provenance-and-primary-source-audit.md) — X capture archive, primary-source re-verification, claim-register corrections.
   - [`audits/39-wave5-deep-equation-and-model-audit.md`](audits/39-wave5-deep-equation-and-model-audit.md) — deep equation/model checks via `checks/verify_wave5_deep.py`; no new equation defect.
   - [`audits/40-wave5-residual-mirror-and-history-audit.md`](audits/40-wave5-residual-mirror-and-history-audit.md) — residual mirror audit; `W5-MIR-01` (Medium), `W5-MIR-02`, `W5-MIR-03` (Minor).
   - [`audits/41-wave6-exhaustive-mirror-review.md`](audits/41-wave6-exhaustive-mirror-review.md) — all 242 technical mirror clusters screened; `W6-MIR-01`–`04`.
   - [`audits/42-wave6-media-and-citation-crosscheck.md`](audits/42-wave6-media-and-citation-crosscheck.md) — 66 paper-adjacent images OCRed; citations `[21]`/`[77]` resolved.
   - [`audits/43-wave7-residual-gaps-and-operator-basis.md`](audits/43-wave7-residual-gaps-and-operator-basis.md) — dimension-6 operator counterexample (`W7-OP-01`), Eq. (80) prefactor check, residual-gap ledger.
   - [`audits/44-wave8-source-closure-and-inner-consistency.md`](audits/44-wave8-source-closure-and-inner-consistency.md) — Figure 5 provenance, X root video identification, inner cross-reference scan.
   - [`audits/45-wave9-source-closure-and-claim-completeness.md`](audits/45-wave9-source-closure-and-claim-completeness.md) — Figure 4 exact source, 3.6% formula recovery, Peacock thesis, abstract-claim/equation/section completeness.
17. [`checks/verify_numeric_claims.py`](checks/verify_numeric_claims.py) — dependency-free reproduction of the key numerical claims.
18. [`checks/verify_wave5_deep.py`](checks/verify_wave5_deep.py) — Wave-5 deep checks (Eq. 147, couplings, dimensions, Appendix C, modes, Compton).
19. [`checks/verify_wave7_gaps.py`](checks/verify_wave7_gaps.py) — Wave-7 dimension-6 examples and residual-gap checks.
20. [`checks/verify_wave9_sources.py`](checks/verify_wave9_sources.py) — Wave-9 inventories (256 equations, 76 sections, 22 claims) and 8/e^7 check.

## Methods

CogSecSkills techniques applied (library at `/Volumes/GitVault/Username/docxology/Public/CogSecSkills`):

- `critical_review.red_team_review` — adversarial vulnerability catalog, exploitability×impact ranking, compounding chains, go/no-go.
- `critical_review.claim_evidence_audit` — claim-to-evidence mapping and overclaim findings.
- `critical_review.citation_integrity_review` — existence and claim-support verification of references.
- `cognitive_security.source_credibility_evaluation` — Admiralty/NATO source-reliability vs claim-credibility grading.
- Defensive indicator checks for cognitive-bias/manipulation patterns (LLM-agreement-as-evidence, retraction lag, conspiracy framing, numerology), treated as artifact-level observations only.

Supporting technical work: independent equation/sign/dimension checks across all 256 equations; SymPy/mpmath/Python checks (`audits/21`); numeric verification script in `checks/`; primary-literature checks; full-feed mirror categorization and claim inventory; provenance checks against Zenodo/DataCite/OpenAlex/Wayback; page-image verification where text extraction dropped symbols.

## Source provenance and limits

- `sources/zenodo-18109461-draft.pdf`: downloaded from the Zenodo record; MD5 `83816c73a6d4a33c58db719926e247f1` (matches Zenodo file metadata); SHA-256 `d28c5aaf0192283abae95780c69661d81620e322920ae2266ee18513dc9a8b2b`.
- `sources/zenodo-18109461-layout.txt`: `pdftotext -layout` extraction for line/page searches.
- `sources/zenodo-18109461-metadata.json`: Zenodo API record metadata (captured 2026-12-24).
- `sources/x-2001336739877830780-fxtwitter.json`: direct public capture of X status 2001336739877830780 (17 Dec 2025, fine-structure root claim) via FxTwitter; `sources/x-cirnosad-profile-fxtwitter.json`: public profile capture.
- `sources/cirnosad-bsky-posts.jsonl`: public feed of the Bluesky mirror `@cirnosad.bsky.social` (4,199 rows spanning 2024-09-01 to 2026-12-13; 4,181 mirror-account rows + 18 context rows). The mirror profile says it mirrors `cirnosad`'s posts/threads with permission and is run by a third party; it is a selective republication (~1.3% of the X counter), not independent corroboration. Mirror entries sometimes carry `[OUTDATED]` from the mirror. Audit 20/30 found 361 rows with `[UTC …]` footers (368 footer lines) and 203 footer-date occurrences across 199 rows differing from mirror `createdAt` (median 2 days; up to 1,291 days); dates/attribution require footer checks.
- `sources/zenodo-18129852-citation.md`: captured evidence of a downstream Zenodo preprint (Zaiken, 2 Jan 2026) misstating the paper's title and result.
- The full X timeline is login-walled; only the root status, profile, public mirrors, and search-indexed snippets were available. X edit history, deleted replies, and the removed equation image are unavailable. These limits are reflected in the report.
- No peer review, independent replication, or journal publication was located; Zenodo reports 20,545 views / 15,091 downloads (17,790 unique views / 11,662 unique downloads) at capture — reach, not validation. Zenodo broker citations 0, DataCite 4 (two Zaiken works via version/parent pairs), OpenAlex 2; no peer-reviewed citation located.
- PDF copies match across local, fresh Zenodo download, and Wayback (MD5/SHA-256); record metadata has no license, affiliation, ORCID, email, keywords, communities, related identifiers, or code/data; PDF has no `/Info`/XMP/tagging. See `audits/24`.
- All relative links, tables, and key page-image checks were validated after the second-wave merge; see `RED_TEAM_AUDIT.md`, `COMPREHENSIVE_AUDIT.md`, and `audits/22`.

## Reproduce the core numerical checks

```sh
python3 checks/verify_numeric_claims.py
python3 checks/verify_wave5_deep.py
python3 checks/verify_wave7_gaps.py
```

This prints the fine-structure equation roots, Eq. (254)/(255) mass ratio, `8/e^7` comparison, Compton rest frequency, Table 1 extraction and uncertainty, and the Rydberg Eq. (198) check. It performs no network access and writes no files.

## Defensive boundary

This repository documents review of public artifacts for assurance and evidence quality. It is not an attack recipe, does not provide operational disinformation guidance, and makes no inference about private identity, protected traits, location, or mental state. Quotes are included only as needed to bind claims to evidence.

## Documentation and verification

The docxology public-repository surfaces live under [docs/](docs/README.md), including the [documentation index](docs/documentation-index.md), [repository standard](docs/repository-standard.md), [verification notes](docs/verification.md), [manuscript sources](docs/manuscript/README.md), and [API/interface notes](docs/api/README.md). The original audit reports at the repository root remain the primary evidence.

Run the test suite with `python -m pytest -q` (see [docs/verification.md](docs/verification.md)); tests check that the audit documents, manuscript sources, and version metadata are present and consistent.
