"""Checks for the showcase READMEs: local links resolve, both languages stay
in step, and no private data slips into tracked files."""

import re
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
READMES = [ROOT / "README.md", ROOT / "README.fr.md"]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def tracked_text_files():
    out = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split()
    exts = {".md", ".yml", ".yaml", ".json", ".py", ".txt", ".svg"}
    # .claude/ holds session settings of the review branch, never merged to main.
    return [
        ROOT / p
        for p in out
        if Path(p).suffix in exts and not p.startswith(".claude/")
    ]


def links(path):
    return LINK_RE.findall(path.read_text(encoding="utf-8"))


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_local_links_resolve(readme):
    for target in links(readme):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        local = (readme.parent / target.split("#")[0]).resolve()
        assert local.exists(), f"{readme.name}: broken local link {target}"


@pytest.mark.parametrize("readme", READMES, ids=lambda p: p.name)
def test_external_links_use_https(readme):
    for target in links(readme):
        assert not target.startswith("http://"), f"{readme.name}: {target}"


def test_languages_have_same_structure():
    def shape(p):
        text = p.read_text(encoding="utf-8")
        headings = [len(h) for h in re.findall(r"^(#+) ", text, re.M)]
        images = [t for t in links(p) if t.startswith(("docs/", "./docs/"))]
        return headings, sorted(images)

    en, fr = (shape(p) for p in READMES)
    assert en[0] == fr[0], "EN and FR READMEs have different heading levels"
    assert en[1] == fr[1], "EN and FR READMEs use different images"


def test_readmes_link_to_each_other():
    assert "README.fr.md" in READMES[0].read_text(encoding="utf-8")
    assert "README.md" in READMES[1].read_text(encoding="utf-8")


PRIVATE_PATTERNS = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "ipv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "local path": re.compile(r"(?:[A-Z]:\\Users\\|/home/\w+|/Users/\w+)"),
    "secret": re.compile(r"(?:api[_-]?key|secret|token|password)\s*[:=]\s*\S+", re.I),
}
ALLOWED = {"noreply@anthropic.com", "noreply@github.com"}


@pytest.mark.parametrize("path", tracked_text_files(), ids=lambda p: p.name)
def test_no_private_data(path):
    if path.name == "test_readme.py":
        return
    text = path.read_text(encoding="utf-8")
    for kind, pattern in PRIVATE_PATTERNS.items():
        hits = [m for m in pattern.findall(text) if m not in ALLOWED]
        assert not hits, f"{path.relative_to(ROOT)}: {kind} found: {hits}"
