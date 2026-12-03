# Changelog: agentic-engineering-workflow

Semantic versioning: MAJOR = breaking workflow or asset contract changes; MINOR = new phases,
checks, or templates; PATCH = fixes and clarifications.

## 0.1.0 — 2026-12-03 (initial public pre-release)
- Published as `agentic-engineering-workflow` in https://github.com/xemiq/agent-skills under Apache-2.0.
- Added lightweight progressive-disclosure `SKILL.md` entrypoint and phase router.
- Added 7 executable references: `agent-hard-rules.md`, `security-and-gdpr-checklist.md`,
  `code-review-rubric.md`, `01-kickoff-harness-governance.md`, `02-triage-clickup-odd-sdd.md`,
  `03-implement-verify-pr.md`, and `04-release-and-compound.md`.
- Added 8 project templates in `assets/`: `AGENTS.md`, `CODEOWNERS`, `constitution.md`,
  `adr-template.md`, `feature-spec.md`, `odd-brief.md`, `pull-request-template.md`, and
  `compound-retro-note.md`.
- Added `tests/test_skill.py` validating self-containment, relative links, front matter, and
  absence of private/external path leaks.
