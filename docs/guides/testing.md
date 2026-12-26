# Testing — audit-korobochka-public

## Main test command

```bash
python -m pytest -q
```

`python -m pytest -q` runs `tests/test_repository_standard.py`, which checks the audit reports, standard docs, manuscript sections, and version metadata on disk.



## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

CI in `.github/workflows/` invokes this test in a `compliance` job alongside
version, manuscript, and API-doc checks.
