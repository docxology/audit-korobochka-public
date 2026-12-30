"""Repository-standard conformance tests.

These tests read real tracked files (no mocks, no network) and enforce the
docxology public-repository standard surfaces: required documentation,
manuscript file contracts, version consistency, and API/verification surfaces.
"""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "README.md",
    "LICENSE",
    "CITATION.cff",
    "CHANGELOG.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "pyproject.toml",
    "docs/README.md",
    "docs/documentation-index.md",
    "docs/repository-standard.md",
    "docs/verification.md",
    "docs/manuscript/README.md",
    "docs/manuscript/config.yaml",
    "docs/manuscript/references.bib",
    "docs/api/README.md",
)

PLACEHOLDER = re.compile(r"\{\{[^{}]+\}\}|<<[A-Z][A-Z0-9_]+>>")
VERSION = re.compile(
    r"^(?:\d{4}\.\d{1,2}\.\d{1,2}(?:\.\d+)?|\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?)$"
)


def _read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def _manuscript_files(config_text: str) -> list[str]:
    files: list[str] = []
    in_files = False
    for line in config_text.splitlines():
        if re.match(r"^files:\s*$", line):
            in_files = True
            continue
        if in_files:
            if line.startswith((" ", "\t", "-")):
                match = re.match(r"^\s*-\s*[\"']?([^\"'\s#]+)[\"']?", line)
                if match:
                    files.append(match.group(1))
                continue
            if line.strip() and not line.lstrip().startswith("#"):
                break
    return files


def _paper_version(config_text: str) -> str | None:
    in_paper = False
    for line in config_text.splitlines():
        if re.match(r"^paper:\s*$", line):
            in_paper = True
            continue
        if in_paper:
            if line and not line.startswith((" ", "\t")):
                break
            match = re.match(r"^\s+version:\s*[\"']?([^\"'\s#]+)", line)
            if match:
                return match.group(1)
    return None


def test_required_files_exist() -> None:
    missing = [
        rel
        for rel in REQUIRED_FILES
        if not (ROOT / rel).is_file() or (ROOT / rel).stat().st_size == 0
    ]
    assert not missing, f"missing required standard files: {missing}"


def test_audit_31_public_links_resolve_from_report_directory() -> None:
    report = ROOT / "audits/31-final-critical-validation.md"
    public = {
        "VALIDATED_ISSUE_REGISTER.md",
        "FULL_ISSUE_REGISTER.md",
        "COMPREHENSIVE_AUDIT.md",
        "cirnosad-claims.md",
        "25-redteam-math-validation.md",
        "26-redteam-foundations-validation.md",
        "27-redteam-experimental-citation-validation.md",
        "28-redteam-mirror-validation.md",
        "30-redteam-provenance-validation.md",
    }
    links = re.findall(r"\]\(([^)]+)\)", report.read_text(encoding="utf-8"))
    targets = [Path(link) for link in links if Path(link).name in public]
    assert {target.name for target in targets} == public
    for target in targets:
        assert (report.parent / target).is_file(), target


def test_audit_links_resolve_in_the_public_copy() -> None:
    """Check report-relative paths without accessing any private captures."""
    for report in sorted((ROOT / "audits").glob("*.md")):
        text = report.read_text(encoding="utf-8")
        for href in re.findall(r"\]\(([^)]+)\)", text):
            link = urlsplit(href)
            if link.scheme or link.netloc or not link.path:
                continue
            path = unquote(link.path)
            # A local evidence checkout must not mask broken public references.
            if "sources" in Path(path).parts:
                filename = Path(path).name
                assert not re.fullmatch(
                    r"zenodo-18109461-(draft\.pdf|layout\.txt|metadata\.json)"
                    r"|cirnosad-bsky-posts\.jsonl|x-.*\.json",
                    filename,
                ), (report.name, href)
            target = (report.parent / path).resolve()
            assert target.is_relative_to(ROOT) and target.is_file(), (report.name, href)


def test_omitted_captures_point_to_the_public_copy_note() -> None:
    guide = "../sources/README.md#intentionally-omitted-from-this-public-copy"
    heading = "## Intentionally omitted from this public copy"
    assert heading in _read("sources/README.md").splitlines()
    for number in ("01", "31", "32", "35", "37"):
        (report,) = (ROOT / "audits").glob(f"{number}-*.md")
        text = report.read_text(encoding="utf-8")
        assert f"]({guide})" in text, report.name


def test_docs_layout_and_guides() -> None:
    for rel in (
        "docs",
        "docs/manuscript",
        "docs/api",
        "docs/guides",
        "tests",
        ".github/workflows",
    ):
        assert (ROOT / rel).is_dir(), rel
    guides = sorted((ROOT / "docs/guides").glob("*.md"))
    assert len(guides) >= 2, guides


def test_readme_mentions_standard_surfaces() -> None:
    text = _read("README.md").lower()
    for token in ("docs/", "test", "license", "citation"):
        assert token in text, f"README does not mention {token!r}"


def test_manuscript_contract() -> None:
    config = _read("docs/manuscript/config.yaml")
    assert "paper:" in config
    assert "title:" in config
    assert _paper_version(config), (
        "paper.version missing from docs/manuscript/config.yaml"
    )
    files = _manuscript_files(config)
    assert files, "config.yaml files list is empty"
    base = ROOT / "docs" / "manuscript"
    for name in files:
        path = (base / name).resolve()
        assert path.is_relative_to(base.resolve()), (
            f"section escapes manuscript dir: {name}"
        )
        assert path.is_file(), f"missing section: {name}"
        assert path.stat().st_size > 0, f"empty section: {name}"
        text = path.read_text(encoding="utf-8")
        assert not PLACEHOLDER.search(text), f"unresolved placeholder in {name}"


def test_version_consistency() -> None:
    project = tomllib.loads(_read("pyproject.toml")).get("project", {})
    version = project.get("version")
    assert isinstance(version, str), version
    assert VERSION.match(version), version
    citation = re.search(
        r'^version:\s*["\']?([^"\'\s#]+)', _read("CITATION.cff"), re.MULTILINE
    )
    assert citation is not None, "CITATION.cff version missing"
    assert citation.group(1) == version, f"CITATION.cff version != {version}"
    changelog = _read("CHANGELOG.md")
    headings = [
        m.group(1)
        for m in re.finditer(r"^##\s+\[?([^\]\s]+)\]?", changelog, re.MULTILINE)
    ]
    released = [h for h in headings if h.lower() != "unreleased"]
    assert released, "CHANGELOG has no released version heading"
    assert released[0] == version, (
        f"newest CHANGELOG heading {released[:1]} != {version}"
    )
    config = _read("docs/manuscript/config.yaml")
    assert _paper_version(config), "manuscript paper.version missing"
    package_json = ROOT / "package.json"
    if package_json.is_file():
        assert (
            json.loads(package_json.read_text(encoding="utf-8")).get("version")
            == version
        )
    cargo = ROOT / "Cargo.toml"
    if cargo.is_file():
        match = re.search(
            r'^version\s*=\s*"([^"]+)"', cargo.read_text(encoding="utf-8"), re.MULTILINE
        )
        assert match is not None, "Cargo workspace version missing"
        assert match.group(1) == version, "Cargo workspace version != package version"


def test_api_and_verification_surfaces() -> None:
    assert (ROOT / "docs/api/README.md").read_text(encoding="utf-8").strip()
    assert (ROOT / "docs/verification.md").read_text(encoding="utf-8").strip()
    workflow_dir = ROOT / ".github/workflows"
    workflows = list(workflow_dir.glob("*.yml")) + list(workflow_dir.glob("*.yaml"))
    assert workflows, "no CI workflow"
    assert any("test" in p.read_text(encoding="utf-8").lower() for p in workflows)
