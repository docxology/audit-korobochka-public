"""Exercise the offline renderer on a private copy of the manuscript inputs."""

import json
import shutil
from pathlib import Path

import pytest
import yaml

from scripts import render_manuscript as renderer


@pytest.fixture
def rendered(tmp_path: Path) -> Path:
    source = Path(__file__).resolve().parents[1] / renderer.MANUSCRIPT_DIR
    shutil.copytree(source, tmp_path / renderer.MANUSCRIPT_DIR)
    renderer.render(tmp_path)
    assert renderer.main(["--root", str(tmp_path), "--check"]) == 0
    return tmp_path


@pytest.mark.parametrize("change", ["title", "version", "add", "remove", "reorder"])
def test_config_drift(rendered: Path, change: str) -> None:
    base = rendered / renderer.MANUSCRIPT_DIR
    config = base / "config.yaml"
    data = yaml.safe_load(config.read_text(encoding="utf-8"))
    if change in ("title", "version"):
        data["paper"][change] += " updated"
    elif change == "add":
        (base / "extra.md").write_text("# Additional section\n", encoding="utf-8")
        data["files"].append("extra.md")
    elif change == "remove":
        data["files"].pop()
    else:
        data["files"].reverse()
    config.write_text(yaml.safe_dump(data), encoding="utf-8")
    assert renderer.main(["--root", str(rendered), "--check"]) == 1
    renderer.render(rendered)
    assert renderer.main(["--root", str(rendered), "--check"]) == 0


def test_bibliography_drift(rendered: Path) -> None:
    bibliography = rendered / renderer.MANUSCRIPT_DIR / "references.bib"
    with bibliography.open("a", encoding="utf-8") as stream:
        stream.write("\n% changed after rendering\n")
    assert renderer.main(["--root", str(rendered), "--check"]) == 1


@pytest.mark.parametrize("field", ["config", "bibliography", "sources", "section", "extra"])
def test_incomplete_or_extra_manifest_inputs(rendered: Path, field: str) -> None:
    path = rendered / renderer.DEFAULT_OUTPUT_DIR / "render_manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if field == "section":
        manifest["sources"].popitem()
    elif field == "extra":
        manifest["sources"]["references.bib"] = manifest["bibliography"]
    else:
        del manifest[field]
    path.write_text(json.dumps(manifest), encoding="utf-8")
    assert renderer.main(["--root", str(rendered), "--check"]) == 1
