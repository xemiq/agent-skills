#!/usr/bin/env python3
"""Self-contained regression tests for the agentic-engineering-workflow skill."""

import pathlib
import re
import sys

SKILL_ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_REFS = [
    "agent-hard-rules.md",
    "security-and-gdpr-checklist.md",
    "code-review-rubric.md",
    "01-kickoff-harness-governance.md",
    "02-triage-clickup-odd-sdd.md",
    "03-implement-verify-pr.md",
    "04-release-and-compound.md",
]

REQUIRED_ASSETS = [
    "AGENTS.md",
    "CODEOWNERS",
    "adr-template.md",
    "compound-retro-note.md",
    "constitution.md",
    "feature-spec.md",
    "odd-brief.md",
    "pull-request-template.md",
]


def main() -> int:
    errors: list[str] = []
    checks = 0

    # 1. Required files exist and are non-empty
    for rel in ["SKILL.md", "CHANGELOG.md"]:
        p = SKILL_ROOT / rel
        checks += 1
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty file: {rel}")

    for ref in REQUIRED_REFS:
        p = SKILL_ROOT / "references" / ref
        checks += 1
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty reference: references/{ref}")

    for asset in REQUIRED_ASSETS:
        p = SKILL_ROOT / "assets" / asset
        checks += 1
        if not p.is_file() or p.stat().st_size == 0:
            errors.append(f"Missing or empty asset: assets/{asset}")

    # 2. SKILL.md line budget and CHANGELOG version match
    skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    changelog_text = (SKILL_ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    checks += 1
    if len(skill_text.splitlines()) > 500:
        errors.append("SKILL.md exceeds 500 lines")

    m_ver = re.search(r'^\s*version:\s*"([^"]+)"', skill_text, re.M)
    checks += 1
    if not m_ver:
        errors.append("SKILL.md missing quoted metadata.version")
    elif f"## {m_ver.group(1)}" not in changelog_text:
        errors.append(f"CHANGELOG.md missing '## {m_ver.group(1)}' entry")

    # 3. All relative links in SKILL.md and references/*.md resolve inside SKILL_ROOT
    md_files = [SKILL_ROOT / "SKILL.md"] + sorted((SKILL_ROOT / "references").glob("*.md"))
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"\[[^\]]+\]\(([^)#]+)\)", text):
            rel = m.group(1)
            if rel.startswith("http") or rel.startswith("file://"):
                continue
            checks += 1
            target = (f.parent / rel).resolve()
            if not target.exists():
                errors.append(f"Broken link in {f.relative_to(SKILL_ROOT)}: {rel}")
            elif not str(target).startswith(str(SKILL_ROOT.resolve())):
                errors.append(f"Link escapes skill root in {f.relative_to(SKILL_ROOT)}: {rel}")

    # 4. No external/private leaks inside skill files
    for f in SKILL_ROOT.rglob("*"):
        if not f.is_file() or f.name == "test_skill.py":
            continue
        text = f.read_text(encoding="utf-8")
        for pat in [r"\.\./sops", r"\.\./\.\.", r"xemiq-sop", r"SOP-"]:
            checks += 1
            if re.search(pat, text):
                errors.append(f"Disallowed external reference {pat!r} in {f.relative_to(SKILL_ROOT)}")

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1

    print(f"PASS: {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
