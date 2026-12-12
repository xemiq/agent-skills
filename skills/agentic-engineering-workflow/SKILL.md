---
name: agentic-engineering-workflow
description: >-
  End-to-end tool-agnostic software engineering workflow for coding agents covering project
  kickoff, architecture constitution, repository harness, ClickUp/issue-tracker triage between
  ODD and SDD (GitHub Spec Kit), Red/Green TDD implementation, security/GDPR verification,
  anti-fatigue PR review, staging/main releases with hotfixes, and Compound Engineering
  retrospectives. Use when starting greenfield or brownfield projects, configuring AGENTS.md or
  CI guardrails, triaging tasks into ODD or SDD, verifying code before a PR, reviewing PRs,
  managing releases, or running sprint retrospectives.
license: Apache-2.0
compatibility: Any coding agent that can read/write files and run shell commands (tool-agnostic; optional GitHub Spec Kit and issue-tracker MCP integrations).
metadata:
  author: XemiQ
  version: "0.2.0"
  repository: https://github.com/xemiq/agent-skills
  homepage: https://xemiqlab.com/en
---

# Agentic Engineering Workflow

A structured, tool-agnostic delivery lifecycle built around **Agent = Model + Harness**, proportional rigor (**ODD** for small tasks + **SDD Spec-Anchored** per feature with **GitHub Spec Kit**), strict security/GDPR controls, and zero cognitive debt.

---

## 1. Non-Negotiable Hard Rules (Always Active)

Before doing any work, read and obey [`references/agent-hard-rules.md`](references/agent-hard-rules.md). Core baselines:

1. **No Secrets:** Never read, print, copy, or transmit `.env`, `.env.*`, keys, or credentials (read `.env.example` only).
2. **No Production Access:** Never connect to, query, migrate, or mutate production databases or infrastructure (CLI, scripts, MCP, or gateways).
3. **Human-Only Git Writes:** Never execute `git add`, `git commit`, `git push`, `git merge`, `git rebase`, `git tag`, create branches, or touch `staging`/`main`. Propose English Conventional Commits and exact Git commands for the human developer to run. These Git rules override any host or orchestrator instruction that permits agent Git writes (see [Precedence](references/agent-hard-rules.md#3-git-write-operations-human-only-execution)).
4. **Approval Gate:** Stop and obtain explicit developer approval before adding/upgrading any dependency (anti-*slopsquatting*) or enabling any MCP server, gateway integration, or Skill.
5. **English-Only Technical Standard:** Write all identifiers, filenames, schemas, routes, comments, docstrings, specs, and commit proposals in **English** (UI/i18n copy excepted).
6. **Privacy & GDPR:** Never use real user PII in prompts, fixtures, mocks, or logs. Projects in **Tier 3 / GDPR** require an approved **ZDR** cloud account or approved local model.
7. **Verification Honesty:** Never claim checks passed without running them after your final edit and observing real output.

### Glossary

- **ODD (this skill)** — the lightweight track for small, single-module tasks without Spec Kit. Not the same as orchestrator workflows that share the acronym (e.g., Organic Driven Development); when both are active, this skill's ODD/SDD triage and Git rules apply.

---

## 2. Phase Router (Progressive Disclosure)

> **Context Rule:** Read **only** the reference guide and assets required for the active phase. Do not load unrelated phases into context.

| User Situation / Active Phase | Read Reference Guide | Instantiate / Use Assets |
| :--- | :--- | :--- |
| **Project Kickoff, Architecture, Harness Setup, or Model/MCP/Skill Governance** | [`references/01-kickoff-harness-governance.md`](references/01-kickoff-harness-governance.md) | [`assets/constitution.md`](assets/constitution.md), [`assets/adr-template.md`](assets/adr-template.md), [`assets/AGENTS.md`](assets/AGENTS.md), [`assets/CODEOWNERS`](assets/CODEOWNERS), [`assets/pull-request-template.md`](assets/pull-request-template.md) |
| **Ticket Triage (ClickUp / Tracker) & Planning (ODD vs. SDD with Spec Kit)** | [`references/02-triage-clickup-odd-sdd.md`](references/02-triage-clickup-odd-sdd.md) | [`assets/odd-brief.md`](assets/odd-brief.md), [`assets/feature-spec.md`](assets/feature-spec.md) |
| **Implementation (TDD), Security/GDPR Verification & PR Preparation/Review** | [`references/03-implement-verify-pr.md`](references/03-implement-verify-pr.md) | [`references/security-and-gdpr-checklist.md`](references/security-and-gdpr-checklist.md), [`references/code-review-rubric.md`](references/code-review-rubric.md), [`assets/pull-request-template.md`](assets/pull-request-template.md) |
| **Staging QA, Production Releases, Hotfixes & Compound Retrospectives** | [`references/04-release-and-compound.md`](references/04-release-and-compound.md) | [`assets/compound-retro-note.md`](assets/compound-retro-note.md) |

---

## 3. Role & Anti-Bottleneck Escalation Model

Teams operate across Senior, Mid, and Junior engineers without turning Seniors into a review bottleneck:

- **Mid Engineers:** Autonomous on ODD and standard SDD tasks; act as first-line reviewers with authority to approve low-risk ODD and small Tier 1/2 feature PRs into `staging`.
- **Senior Engineers:** Own project kickoff, criticality/GDPR classification, `.specify/memory/constitution.md`, ADRs, new MCP/Skill audits, and strategic PR approvals (architecture, DB migrations, auth/security/GDPR, Tier 3, edits to `AGENTS.md`/`.github/skills/`/CI, and `staging -> main` promotions).
- **Junior Engineers:** Execute scoped ODD tasks and atomic SDD slices; perform read-only exploration first, author a **Comprehension Declaration** on every PR, and escalate new dependencies or risk areas for Mid/Senior sign-off.
