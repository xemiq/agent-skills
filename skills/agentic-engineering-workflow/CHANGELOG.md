# Changelog: agentic-engineering-workflow

Semantic versioning: MAJOR = breaking workflow or asset contract changes; MINOR = new phases,
checks, or templates; PATCH = fixes and clarifications.

## 0.2.0 — 2026-12-12
- `agent-hard-rules.md` §3: added a **Precedence** clause so the skill's Git rules override any
  host, orchestrator, global, or harness instruction permitting agent Git writes (e.g.,
  "work-unit commits", "branch first", auto-commit modes); the agent names the overridden
  instruction in one line.
- `agent-hard-rules.md` §3: forbade `git add`, branch creation (`git branch <name>`,
  `git switch -c`, `git checkout -b`, `git worktree add -b`), and `git stash`; branch creation is
  human-only. Read-only `status`, `diff`, `log`, `show`, and bare `branch` stay allowed.
- `SKILL.md`: Hard Rule #3 now covers branch creation and links the precedence clause; added a
  Glossary disambiguating **ODD (this skill)** from orchestrator workflows sharing the acronym.
- `02-triage-clickup-odd-sdd.md`: first use of "ODD" points to the Glossary.
- `assets/AGENTS.md`: mirrored the precedence clause and expanded forbidden Git commands.
- `01-kickoff-harness-governance.md`: added an optional, example-only tool-permission deny list
  (Claude Code) to enforce the forbidden Git commands.
- `tests/test_skill.py`: asserts the precedence clause, forbidden branch-creation commands, and
  the ODD glossary entry.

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
