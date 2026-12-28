#!/usr/bin/env python3
"""Verify the claude-youtube skill's structure, budgets, and citations.

Phase 6 eval suite. Checks, in order:

  1. budget      -- SKILL.md <= 1200 tok; each sub-skill 800-1800 tok
  2. frontmatter -- parses as YAML; description <= 1024 chars
  3. routing     -- every sub-skill routed, no phantom routes
  4. paths       -- every references/ templates/ execution/ path cited in a
                    sub-skill exists on disk
  5. headings    -- every `## X` cited by a sub-skill matches a real heading
                    in the slice named on that line
  6. superseded  -- no sub-skill instructs loading an old guide/template
  7. concurrency -- no stale "spawn 4" / "simultaneously" language; the
                    max-2 rule is present
  8. data        -- both YAML data files parse
  9. scripts     -- every execution/ script compiles

Token counts use the bytes/4 heuristic, consistent with the refactor manifest.

Usage:
    python execution/verify_skill.py            # human-readable, exit 0/1
    python execution/verify_skill.py --json     # machine-readable summary
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

ROOT = pathlib.Path(__file__).resolve().parent.parent

SKILL_BUDGET = 1200
SUB_MIN, SUB_MAX = 800, 1800
DESC_BUDGET = 1024

# Guides and templates superseded by references/<domain>/ and channel_profiles.yaml.
SUPERSEDED_GUIDES = {
    "algorithm-guide.md", "seo-playbook.md", "retention-scripting-guide.md",
    "thumbnail-ctr-guide.md", "shorts-playbook.md", "analytics-guide.md",
    "monetization-guide.md", "repurposing-guide.md", "dataforseo-integration.md",
}
# Keys that are grep targets, not whole-file loads.
GREP_TARGETS = {
    "references/data/benchmarks.yaml",
    "templates/channel_profiles.yaml",
}
SLICE_DIRS = (
    "algorithm", "seo", "scripting", "thumbnail", "analytics",
    "monetization", "shorts", "strategy", "integrations",
)
NEGATION = re.compile(r"[Dd]o \*\*not\*\* (load|read|open)")
PATH_RE = re.compile(r"(?:references|templates|execution)/[A-Za-z0-9_./-]+\.(?:md|yaml|py)")
HEADING_RE = re.compile(r"`## ([^`]+)`")


def tokens(path: pathlib.Path) -> int:
    return (path.stat().st_size + 3) // 4


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def sub_skills() -> list[pathlib.Path]:
    return sorted((ROOT / "sub-skills").glob("*.md"))


def slice_headings() -> dict[str, set[str]]:
    """Real ## headings per atomic slice, keyed by repo-relative path."""
    out: dict[str, set[str]] = {}
    for directory in SLICE_DIRS:
        for path in (ROOT / "references" / directory).glob("*.md"):
            rel = path.relative_to(ROOT).as_posix()
            out[rel] = {
                line[3:].strip()
                for line in path.read_text().splitlines()
                if line.startswith("## ")
            }
    return out


def check_budgets(report: list) -> None:
    skill = ROOT / "SKILL.md"
    actual = tokens(skill)
    ok = actual <= SKILL_BUDGET
    report.append({
        "check": "budget", "ok": ok,
        "detail": f"SKILL.md {actual} tok (budget {SKILL_BUDGET})",
    })
    for path in sub_skills():
        n = tokens(path)
        report.append({
            "check": "budget", "ok": SUB_MIN <= n <= SUB_MAX,
            "detail": f"sub-skills/{path.name} {n} tok "
                      f"(band {SUB_MIN}-{SUB_MAX})",
        })


def check_frontmatter(report: list) -> None:
    text = (ROOT / "SKILL.md").read_text()
    match = re.search(r"^---\n(.*?)\n---", text, re.S)
    if not match:
        report.append({"check": "frontmatter", "ok": False,
                       "detail": "SKILL.md has no frontmatter block"})
        return
    if yaml is None:
        report.append({"check": "frontmatter", "ok": False,
                       "detail": "PyYAML unavailable; run under `uv run --with pyyaml`"})
        return
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as exc:
        report.append({"check": "frontmatter", "ok": False,
                       "detail": f"frontmatter does not parse: {exc}"})
        return
    desc = " ".join(str(meta.get("description", "")).split())
    report.append({
        "check": "frontmatter", "ok": len(desc) <= DESC_BUDGET,
        "detail": f"description {len(desc)} chars (budget {DESC_BUDGET})",
    })


def check_routing(report: list) -> None:
    text = (ROOT / "SKILL.md").read_text()
    routed = set(re.findall(r"`sub-skills/([a-z0-9-]+)\.md`", text))
    real = {p.stem for p in sub_skills()}
    missing, phantom = sorted(real - routed), sorted(routed - real)
    report.append({
        "check": "routing", "ok": not missing and not phantom,
        "detail": f"{len(routed)} routed / {len(real)} real"
                  + (f"; unrouted={missing}" if missing else "")
                  + (f"; phantom={phantom}" if phantom else ""),
    })


def check_paths(report: list) -> None:
    """Every cited path must exist. Do-not-load sentences are exempt.

    Those sentences wrap across lines, so negation is matched against the
    sentence containing the citation rather than a single line.
    """
    broken: list[str] = []
    for path in sub_skills():
        for chunk in re.split(r"\n\s*\n|(?<=\.)\s+", path.read_text()):
            if NEGATION.search(chunk):
                continue
            for cited in PATH_RE.findall(chunk):
                if not (ROOT / cited).exists():
                    broken.append(f"{path.name}: {cited}")
    report.append({
        "check": "paths", "ok": not broken,
        "detail": f"{len(broken)} broken path citations"
                  + (f": {broken}" if broken else ""),
    })


def check_headings(report: list) -> None:
    headings = slice_headings()
    checked = broken = 0
    problems: list[str] = []
    for path in sub_skills():
        for line in path.read_text().splitlines():
            named = [f for f in headings if f in line]
            if not named or NEGATION.search(line):
                continue
            target = named[0]
            available = [norm(h) for h in headings[target]]
            for cited in HEADING_RE.findall(line):
                checked += 1
                if not any(a.startswith(norm(cited)) for a in available):
                    broken += 1
                    problems.append(f"{path.name}: `## {cited}` not in {target}")
    report.append({
        "check": "headings", "ok": broken == 0,
        "detail": f"{checked} heading citations, {broken} unmatched"
                  + (f": {problems}" if problems else ""),
    })


def check_superseded(report: list) -> None:
    """A superseded file is fine only inside a do-not-load sentence.

    Those sentences wrap across lines, so negation is matched against the
    sentence containing the citation, not the single line.
    """
    offenders: list[str] = []
    for path in sub_skills():
        text = path.read_text()
        # Split into sentences on blank lines and terminal punctuation.
        for chunk in re.split(r"\n\s*\n|(?<=\.)\s+", text):
            flat = " ".join(chunk.split())
            negated = bool(NEGATION.search(flat))
            for name in SUPERSEDED_GUIDES:
                if name in flat and not negated:
                    offenders.append(f"{path.name}: {name} loaded outside a negation")
            for legacy in re.findall(r"`templates/[a-z-]+-channel\.md`", flat):
                offenders.append(f"{path.name}: {legacy}")
    report.append({
        "check": "superseded", "ok": not offenders,
        "detail": f"{len(offenders)} sub-skill citations still load a superseded file"
                  + (f": {offenders}" if offenders else ""),
    })


def check_concurrency(report: list) -> None:
    texts = {p.name: p.read_text() for p in sub_skills()}
    texts["SKILL.md"] = (ROOT / "SKILL.md").read_text()
    stale = [
        f"{name}:{i+1}"
        for name, text in texts.items()
        for i, line in enumerate(text.splitlines())
        if re.search(r"spawn 4|four parallel|simultaneously", line, re.I)
    ]
    has_rule = "2 agents at once" in texts["SKILL.md"] or "2 agents" in texts["SKILL.md"]
    report.append({
        "check": "concurrency", "ok": not stale and has_rule,
        "detail": f"{len(stale)} stale concurrency lines; "
                  f"max-2 rule present: {has_rule}"
                  + (f": {stale}" if stale else ""),
    })


def check_data(report: list) -> None:
    for rel in sorted(GREP_TARGETS):
        path = ROOT / rel
        if not path.exists():
            report.append({"check": "data", "ok": False, "detail": f"{rel} missing"})
            continue
        if yaml is None:
            report.append({"check": "data", "ok": False,
                           "detail": "PyYAML unavailable"})
            continue
        try:
            data = yaml.safe_load(path.read_text())
        except yaml.YAMLError as exc:
            report.append({"check": "data", "ok": False,
                           "detail": f"{rel} does not parse: {exc}"})
            continue
        count = len(data) if isinstance(data, dict) else 0
        report.append({"check": "data", "ok": count > 0,
                       "detail": f"{rel} parses, {count} top-level keys"})


def check_scripts(report: list) -> None:
    failures = []
    for path in sorted((ROOT / "execution").rglob("*.py")):
        try:
            compile(path.read_text(), str(path), "exec")
        except SyntaxError as exc:
            failures.append(f"{path.name}: {exc}")
    report.append({
        "check": "scripts", "ok": not failures,
        "detail": f"{len(failures)} scripts fail to compile"
                  + (f": {failures}" if failures else ""),
    })


CHECKS = (
    check_budgets, check_frontmatter, check_routing, check_paths,
    check_headings, check_superseded, check_concurrency, check_data,
    check_scripts,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="emit JSON summary")
    args = parser.parse_args()

    report: list = []
    for check in CHECKS:
        check(report)

    failed = [r for r in report if not r["ok"]]
    if args.json:
        print(json.dumps({
            "total": len(report),
            "passed": len(report) - len(failed),
            "failed": len(failed),
            "failures": failed,
        }, indent=2))
    else:
        groups: dict[str, list] = {}
        for row in report:
            groups.setdefault(row["check"], []).append(row)
        for name, rows in groups.items():
            bad = [r for r in rows if not r["ok"]]
            print(f"[{'FAIL' if bad else 'PASS'}] {name} ({len(rows) - len(bad)}/{len(rows)})")
            for row in bad:
                print(f"       {row['detail']}")
        print(f"\n{len(report) - len(failed)}/{len(report)} checks passed")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())