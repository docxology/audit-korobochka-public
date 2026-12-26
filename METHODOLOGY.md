# Methodology — audit-korobochka

**Audit ID:** `audit-korobochka-2026-12-24`
**Target:** Korobochka, *Relativistic Soliton Mechanics* (working paper, 31 Dec 2025), Zenodo record 18109461, DOI `10.5281/zenodo.18109461`, 104-page PDF; public claims of `@cirnosad` on X and the permissioned third-party Bluesky mirror.
**Repository:** `docxology/audit-korobochka-public` (public sanitized copy). **Overall verdict:** **NO-GO** (see [`COMPREHENSIVE_AUDIT.md`](COMPREHENSIVE_AUDIT.md)).

## 1. Question and boundaries

The audit asks whether the paper's headline technical claims — a soliton-derived quantum mechanics and a fine-structure constant derivation — are supported by the paper's own derivations, its cited literature, and its public presentation.

It is a **defensive, artifact-level review**. It does not:
- make personal, protected-trait, private-location, or mental-state/intent inferences;
- reproduce operational weapon or misuse detail;
- treat the Bluesky mirror as independent corroboration (it is a third-party, permissioned, selective republication; the full X timeline is login-walled and was not read);
- convert absence of evidence or inaccessible sources into proof of misconduct.

## 2. Evidence model and provenance

Every row carries an evidence label:

| Label | Meaning |
|---|---|
| `[OBSERVED]` | directly present in the rendered PDF, mirror JSONL, direct X capture, or a retrieved primary source |
| `[DERIVED]` | independent calculation or logical consequence |
| `[INFERENCE]` | calibrated analytic/historical judgment |
| `[UNVERIFIED]` | not independently confirmable from accessible evidence |

Primary artifacts and their SHA-256/MD5 hashes are recorded in [`README.md`](README.md#source-provenance-and-limits). The mirror's `createdAt` can differ from the row footer date, so both are retained where relevant. Reports preserve original wording; the normalized registers and synthesis documents supersede stale figures.

## 3. Analytic framework: CogSecSkills

The audit applies the CogSecSkills library at `/Volumes/GitVault/Username/docxology/Public/CogSecSkills`:

- `critical_review.red_team_review` — adversarial vulnerability catalog, exploitability × impact ranking, compounding chains, go/no-go verdict.
- `critical_review.claim_evidence_audit` — claim-to-evidence mapping and overclaim findings.
- `critical_review.citation_integrity_review` — reference existence, attribution, and claim-support verification.
- `cognitive_security.source_credibility_evaluation` — source-reliability vs claim-credibility grading (Admiralty/NATO).
- Defensive indicator checks for cognitive-bias/manipulation patterns (LLM-agreement-as-evidence, retraction lag, conspiracy framing, numerology), recorded as artifact-level observations only.

Supporting technical verification: independent sign/dimension/numeric checks across all 256 equations (`audits/09`–`12`, `21`), symbolic/numerical scripts, primary-literature retrieval, full-feed mirror categorization, and provenance checks against Zenodo/DataCite/OpenAlex/Wayback.

## 4. Severity rubric

| Level | Definition |
|---|---|
| **Critical** | Invalidates a headline thesis/public claim or directly reverses a load-bearing source. |
| **Major** | Material load-bearing error or overstatement that substantially weakens a central claim; does not by itself invalidate the entire headline. |
| **Medium** | Local error or gap that weakens a claim without overturning it. |
| **Minor** | Metadata, typography, notation, isolated citation gap, or illustrative overstatement. |

Prior-wave labels map: `Critical` → Critical; `High`/`High–Medium`/`Medium–High` → Major unless a validation report overrides; `Medium` → Medium; `Low` → Minor; `Low–Medium` → Medium. Withdrawn / false-positive items are excluded from severity totals; raw values stay in the register's Raw columns.

## 5. Workflow and validation gates

1. **First wave** (`audits/00`–`08`): foundations/ontology, kinematics, Lagrangian, experimental claims, citations, @cirnosad claims, red-team/CogSec, literature replication, adversarial narrative.
2. **Second wave** (`audits/09`–`24`): equation-by-equation checks, figures/tables, history, citation gaps, gap hunters, full mirror feeds, symbolic verification, consistency QA, external X, provenance.
3. **Validation waves** (`audits/25`–`45`): independent revalidation and residual gap hunts — Wave 3 (25–30), Wave 4 (31–35, 37; no audit 36), Wave 5 (38–40), Wave 6 (41–42), Wave 7 (43), Wave 8 (44), Wave 9 (45). In this public copy, raw third-party captures are omitted; see [`sources/README.md`](sources/README.md).
4. **Normalization:** findings are consolidated into [`VALIDATED_ISSUE_REGISTER.md`](VALIDATED_ISSUE_REGISTER.md) with normalized severity, validation status, duplicates, false positives, and errata. Raw counts are row counts, not unique independent issues; overlap caveats are documented there.
5. **Verification gates** (run after the last edit of any wave):

```sh
python3 checks/verify_numeric_claims.py
python3 checks/verify_wave5_deep.py
python3 checks/verify_wave7_gaps.py
python3 checks/verify_wave9_sources.py
```

Plus Markdown table consistency, relative-link resolution, and register/synthesis count equality. Wave syntheses record the exact gate results: [`REDTEAM_WAVE3_SYNTHESIS.md`](REDTEAM_WAVE3_SYNTHESIS.md), [`REDTEAM_WAVE4_SYNTHESIS.md`](REDTEAM_WAVE4_SYNTHESIS.md), [`REDTEAM_WAVE5_SYNTHESIS.md`](REDTEAM_WAVE5_SYNTHESIS.md), [`REDTEAM_WAVE6_SYNTHESIS.md`](REDTEAM_WAVE6_SYNTHESIS.md), [`REDTEAM_WAVE7_SYNTHESIS.md`](REDTEAM_WAVE7_SYNTHESIS.md), [`REDTEAM_WAVE8_SYNTHESIS.md`](REDTEAM_WAVE8_SYNTHESIS.md), [`REDTEAM_WAVE9_SYNTHESIS.md`](REDTEAM_WAVE9_SYNTHESIS.md).

## 6. Limits

- Full X timeline is login-walled; only saved captures, profile/mirror data, and public search snippets were available.
- The Bluesky mirror covers a small selective fraction of the account's posts; mirror dates require footer checks.
- No peer review, independent replication, or journal publication was located.
- External primary literature not retrievable at audit time is marked `[UNVERIFIED]` or verified through retrieved abstracts/metadata, as noted per report.
- Live Zenodo/DataCite/OpenAlex state is time-stamped at capture (2026-12-24/25).
