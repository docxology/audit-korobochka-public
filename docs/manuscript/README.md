# Manuscript — audit-korobochka-public

Sources for the `audit-korobochka-public` manuscript:

- `config.yaml` — metadata and ordered `files`
- `references.bib` — bibliography
- sections listed in `config.yaml`
- `figures/` — figure assets or registry

Validate and render offline; rendered output belongs under `output/` and is
never hand-edited.

## Repository-standard render path

`docs/manuscript/config.yaml` lists the canonical ordered section `files` for the docxology public-repository standard. Validate and render an offline Markdown/HTML edition with `python scripts/render_manuscript.py --root . --validate-only` and `python scripts/render_manuscript.py --root . --formats md,html`; rendered output and `render_manifest.json` go to `output/manuscript/` and are regenerable.
The manuscript is a factual summary of the audit (sources, method, registers, scope) with sections listed in `docs/manuscript/config.yaml`; render with `python scripts/render_manuscript.py --root . --formats md,html`.

