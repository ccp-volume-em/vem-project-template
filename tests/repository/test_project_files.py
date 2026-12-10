"""Checks that project files agree with each other.

These catch common slips in a release: the version updated in one place but
not another, or the changelog losing its Unreleased section.
"""

import json
import re
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def _pyproject_version():
    return tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]


def test_version_is_semver():
    assert re.fullmatch(r"\d+\.\d+\.\d+", _pyproject_version())


def test_citation_version_matches_pyproject():
    citation = (ROOT / "CITATION.cff").read_text()
    match = re.search(r'^version:\s*"?([^"\n]+)"?', citation, re.MULTILINE)
    assert match, "CITATION.cff has no version field"
    assert match.group(1) == _pyproject_version()


def test_changelog_has_unreleased_section():
    assert "## [Unreleased]" in (ROOT / "CHANGELOG.md").read_text()


def test_guidance_source_points_at_existing_files():
    source = json.loads((ROOT / "guidance" / "source.json").read_text())
    for page, info in source["pages"].items():
        for target in info["used_in"]:
            assert (ROOT / target).is_file(), f"{page} is used in missing file {target}"


def test_guidance_pages_are_all_listed_in_agents_md():
    agents = (ROOT / "AGENTS.md").read_text()
    for page in (ROOT / "guidance").glob("*.md"):
        if page.name != "README.md":
            assert f"guidance/{page.name}" in agents, f"{page.name} is missing from AGENTS.md"


def test_skills_have_matching_names_and_descriptions():
    skills = sorted((ROOT / ".agents" / "skills").glob("*/SKILL.md"))
    assert skills
    for skill in skills:
        front = skill.read_text().split("---")[1]
        assert re.search(rf"^name: {skill.parent.name}$", front, re.MULTILINE), skill
        assert re.search(r"^description: .{20,}", front, re.MULTILINE), skill


def _slug(heading):
    # GitHub's anchor for a heading: lower case, punctuation dropped, spaces to hyphens.
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def _markdown_files():
    skip = {".venv", "site", ".git", "node_modules", ".tox"}
    return [p for p in ROOT.rglob("*.md") if not skip & set(p.relative_to(ROOT).parts)]


def test_relative_links_in_markdown_resolve():
    broken = []
    for page in _markdown_files():
        text = re.sub(r"```.*?```", "", page.read_text(encoding="utf-8"), flags=re.DOTALL)
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            dest = (page.parent / path).resolve() if path else page
            if not dest.exists():
                broken.append(f"{page.relative_to(ROOT)}: {target}")
            elif anchor and dest.suffix == ".md":
                headings = re.findall(
                    r"^#+\s+(.*)$", dest.read_text(encoding="utf-8"), re.MULTILINE
                )
                if anchor not in {_slug(h) for h in headings}:
                    broken.append(f"{page.relative_to(ROOT)}: {target}")
    assert not broken, "broken links:\n" + "\n".join(broken)


def test_ruleset_requires_checks_that_exist():
    # A required check that no workflow runs blocks every pull request.
    ruleset = json.loads((ROOT / ".github" / "rulesets" / "main.json").read_text())
    required = [
        check["context"]
        for rule in ruleset["rules"]
        if rule["type"] == "required_status_checks"
        for check in rule["parameters"]["required_status_checks"]
    ]
    jobs = set()
    for workflow in (ROOT / ".github" / "workflows").glob("*.yml"):
        jobs.update(re.findall(r"^  ([\w-]+):$", workflow.read_text(), re.MULTILINE))
    assert required
    for context in required:
        assert context in jobs, f"the ruleset requires {context!r}, which no workflow runs"


def test_example_addresses_are_explained():
    # In the template, visitors see links to the made-up example project;
    # each page that has one says so. In a set-up project neither remains.
    placeholder = re.compile(r"ccp-volume-em/vem-project(?!-template)")
    for page in [
        ROOT / "README.md",
        ROOT / ".github" / "CONTRIBUTING.md",
        *(ROOT / "docs").glob("*.md"),
    ]:
        text = page.read_text(encoding="utf-8")
        starts = text.count("<!-- template-example:start -->")
        assert starts == text.count("<!-- template-example:end -->"), page.name
        if placeholder.search(text):
            assert starts, f"{page.name} links to the example project without a note"


def test_zenodo_record_describes_the_template():
    # Zenodo prefers .zenodo.json to CITATION.cff, which in the template holds
    # the example project's placeholders. Setup deletes it from new projects.
    path = ROOT / ".zenodo.json"
    if not path.exists():
        pytest.skip("only the template archives itself with .zenodo.json")
    record = json.loads(path.read_text(encoding="utf-8"))
    assert "vem-project" not in record["title"]
    assert record["creators"]
    assert all(c.get("name") and "Surname" not in c["name"] for c in record["creators"])


# Pages a newcomer or an AI assistant reads to learn how the project is laid out.
GUIDE_PAGES = [
    "README.md",
    "START_HERE.md",
    "AGENTS.md",
    "data/README.md",
    ".github/CONTRIBUTING.md",
    ".github/REVIEWING.md",
]
CODE_EXTENSIONS = (".py", ".md", ".groovy", ".ijm", ".ipynb", ".yml", ".yaml", ".toml", ".sh")
# Folders that are never in git, so files named in them aren't leftovers.
NEVER_IN_GIT = ("data/", "results/", ".git/")
# Written by `check_template.py --init`, so it's in every project but not the template.
WRITTEN_AT_SETUP = {".github/template.json"}


def _parts():
    return tomllib.loads((ROOT / ".github" / "template-parts.toml").read_text())["parts"]


def _named_paths(text):
    """Repository paths written as inline code, e.g. `notebooks/` or `measure.py`."""
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    for number, line in enumerate(text.splitlines(), 1):
        for code in re.findall(r"`([^`\n]+)`", line):
            if re.fullmatch(r"\.?\w[\w-]*(?:/[\w.-]+)*/?|[\w.-]+\.\w+", code):
                yield number, code


def test_files_named_in_guide_pages_exist():
    # Setup leaves out optional parts and replaces the example code, and text
    # about them is easy to miss. An assistant reading AGENTS.md would then
    # follow rules for files the project doesn't have.
    part_folders = {f + "/" for part in _parts().values() for f in part["files"]}
    names = {p.name for p in ROOT.rglob("*") if not {".git", ".venv"} & set(p.parts)}
    missing = []
    for page in GUIDE_PAGES:
        if not (ROOT / page).exists():
            continue
        for number, path in _named_paths((ROOT / page).read_text(encoding="utf-8")):
            if path in WRITTEN_AT_SETUP or path.startswith(NEVER_IN_GIT):
                continue
            if "/" not in path:
                # A bare file name: the example code, e.g. `measure.py`, not
                # an extension such as `.ijm`.
                gone = (
                    not path.startswith(".")
                    and path.endswith(CODE_EXTENSIONS)
                    and path not in names
                )
            elif path.count("/") == 1 and path.endswith("/"):
                # A one-level folder could be a subfolder (`tools/`); check only
                # the optional parts' own folders.
                gone = path in part_folders and not (ROOT / path).exists()
            elif re.fullmatch(r"[\w-]+/[\w.-]+", path) and "." not in path:
                continue  # a GitHub owner/repo, e.g. `ccp-volume-em/vem-project`
            else:
                gone = not (ROOT / path).exists()
            if gone:
                missing.append(f"{page}:{number}: {path}")
    assert not missing, (
        "These pages name files the project doesn't have, probably text from the "
        "template about a part that was left out or example code that was replaced. "
        "Rewrite or remove the text:\n" + "\n".join(missing)
    )


def test_named_paths_picks_out_repository_paths():
    text = (
        "Edit `src/pkg/io.py` and `measure.py`, see `notebooks/` and `.github/x.md`.\n"
        "Run `pytest -m fiji` in `ccp-volume-em/vem-project`.\n"
        "```\n`ignored.py` in a code block\n```\n"
        "Version `1.2.0`, option `--help`.\n"
    )
    assert list(_named_paths(text)) == [
        (1, "src/pkg/io.py"),
        (1, "measure.py"),
        (1, "notebooks/"),
        (1, ".github/x.md"),
        (2, "ccp-volume-em/vem-project"),
        (4, "1.2.0"),
    ]
