# Interfaces — audit-korobochka-public

This repository publishes an audit report collection, not an installed package
or network service. The durable interfaces are the tracked report files, the
per-wave audit records, and the reproducible check scripts.

## Surfaces

| Interface | Location | Purpose |
| --- | --- | --- |
| Summary audit | `COMPREHENSIVE_AUDIT.md` | Consolidated findings and verdicts |
| Issue registers | `FULL_ISSUE_REGISTER.md`, `VALIDATED_ISSUE_REGISTER.md` | Full and validated finding inventories |
| Methodology | `METHODOLOGY.md` | Audit method and evidence rules |
| Crosswalks | `EQUATION_CROSSWALK.md`, `SECTION_CROSSWALK.md` | Equation and section mapping to findings |
| Wave records | `audits/00-*.md` … `audits/39-*.md` | Per-wave audit records (first through fifth waves) |
| Red-team syntheses | `REDTEAM_WAVE*_SYNTHESIS.md`, `RED_TEAM_AUDIT.md` | Multi-team validation narratives |
| Open gaps | `OPEN_GAPS.md` | Unresolved questions and missing evidence |
| Evidence | `sources/` | Primary source excerpts and records referenced by the audits |
| Checks | `checks/` | Reproducible check scripts and data supporting findings |

There is no Python package under `src/` and no console entry point; `pyproject.toml`
supplies the standard metadata manifest. See [index.md](index.md) for the linked index.
