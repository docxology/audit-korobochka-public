# Getting started — audit-korobochka-public

Python >= 3.11 with `pytest` and `pyyaml` for the standard scripts/tests; the audit itself is read-only Markdown plus source evidence under `sources/`, `audits/`, and `checks/`.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`

## First checks

```bash
python -m pytest -q
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.
