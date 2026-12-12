# Phase 2: Ticket Triage, ClickUp Sync & ODD vs. SDD Planning

> **When to use:** Picking up a task from ClickUp or an issue tracker, deciding between ODD and SDD (GitHub Spec Kit), or running a time-boxed spike.
>
> **Terminology:** "ODD" here always means this skill's lightweight track, not orchestrator workflows that share the acronym (see the [Glossary](../SKILL.md#glossary)).

---

## 1. Source of Truth & Tracker Conventions

- **Issue Tracker (e.g., ClickUp):** Governs sprint priority, ownership, status, and client visibility.
- **Git Repository:** Governs technical specs, ADRs, and code. Link both via task ID (`CU-xxxx` or tracker key).

### Standard States & Tags
- **States:** `Open` (ready in backlog/sprint) -> `In Progress` (branch created, work active) -> `Review` (PR open / staging QA) -> `Blocked` (requires comment stating blocker + owner) -> `Closed` (verified and delivered).
- **Tags:** `feat`, `enh`, `bug`, `doc`, `spike`, `seo`, `test`.

---

## 2. Decision Matrix: ODD vs. SDD vs. Spike

| Track | When to Select | Planning Artifact | Human Gate #1 Approval |
| :--- | :--- | :--- | :--- |
| **ODD (Lightweight, No Spec Kit)** | Must satisfy **ALL**: `doc`, `seo`, `test`, scoped `bug`, or minor `enh`; touches ≤ 1 module; NO DB schema or breaking API changes; NO new critical dependencies; NO auth/payments/GDPR impact; fits in 1 small PR. | [`../assets/odd-brief.md`](../assets/odd-brief.md) | 5-min Mid/Senior check if author is Junior and code touches business logic |
| **SDD *Spec-Anchored* (GitHub Spec Kit)** | Selected if **ANY** trigger holds: `feat` tag; medium/large `enh`; ≥ 2 modules or full-stack; DB schema or API contract change; auth/permissions/payments impact; or functional ambiguity. | `specs/<NNN>-<CU-id>-<slug>/` (`spec.md`, `plan.md`, `tasks.md`) | Mid or Senior on standard Tier 1/2; **Senior mandatory** for Juniors or architecture/contract changes |
| **Critical / Architectural SDD** | **Tier 3 / GDPR** projects or changes to `.specify/memory/constitution.md`, core architecture, or security controls. | Spec Kit package + `checklist.md` + ADR in `docs/adr/` | **Senior mandatory** (2 Seniors if altering stack/constitution) |
| **Exploratory (`spike`)** | High technical uncertainty or feasibility check before estimating (time-boxed 2–8 h). | Findings note in tracker + optional draft ADR | Throwaway branch `spike/CU-xxxx-slug` — **NEVER merge** to `staging`/`main` |

---

## 3. ODD Execution Flow (Simple Tasks)

1. Move task `Open` -> `In Progress` in the tracker.
2. **Human creates branch manually** from `staging` (`fix/CU-xxxx-slug`, `enh/CU-xxxx-slug`, `doc/CU-xxxx-slug`, etc.).
3. Perform **read-only exploration** of impacted files and existing tests.
4. Fill [`../assets/odd-brief.md`](../assets/odd-brief.md) (objective, files, acceptance criteria, verification commands).
5. **Escalation Rule:** If exploration reveals cross-module impact, DB changes, or API contract changes, **STOP and promote to SDD**.

---

## 4. SDD Per-Feature Flow with GitHub Spec Kit

> **Anti-Monolith Rule:** One scoped vertical feature = one directory `specs/<NNN>-<CU-id>-<slug>/`. Never create one giant spec for an entire project, and never freeze a spec like waterfall.

### Mandatory Human Git Rule with Spec Kit
The human developer **must create the feature branch manually from `staging`** (`feat/CU-xxxx-slug`) **before** invoking Spec Kit commands. Never let `create-new-feature.sh` or any agent run `git commit`, `git push`, or create branches off-`staging`.

### Step-by-Step Spec Kit Sequence (All Outputs in English)
1. **Specify (`/speckit.specify`):** Generate `spec.md` (`Status: Draft`) covering *What*, *Why*, in/out of scope, testable Given/When/Then acceptance criteria, edge cases, and GDPR/security notes (following [`../assets/feature-spec.md`](../assets/feature-spec.md)).
2. **Clarify (`/speckit.clarify`):** **Mandatory when authored by a Junior or when business ambiguity exists.** Surface edge cases and missing requirements before technical design.
3. **Plan (`/speckit.plan`):** Generate `plan.md` aligned with `.specify/memory/constitution.md` and active `docs/adr/`. Explicitly flag any proposed new dependency.
4. **Tasks & Vertical PR Slicing (`/speckit.tasks`):** Break `tasks.md` into **small vertical PR slices** (each slice ≤ 300–500 logical LOC, paired with unit/integration test tasks). Never bundle an entire multi-day feature into one giant PR.
5. **Analyze (`/speckit.analyze`):** **Mandatory on Tier 2/3 and Junior-authored specs** to verify cross-artifact consistency across constitution, spec, plan, and tasks.
6. **Checklist (`/speckit.checklist`):** **Mandatory on Tier 3 / GDPR** or high-risk features (produces `checklist.md`).
7. **Human Gate #1 (Before Coding):** Reviewer approves spec, plan, and PR slice breakdown -> update `Status: Draft -> Approved` in `spec.md` and link `specs/<NNN>-<CU-id>-<slug>/` in the tracker task.

### Tool-Agnostic Fallback (Without Spec Kit)
If a repository does not have GitHub Spec Kit initialized, follow the exact same sequence and gates manually using [`../assets/feature-spec.md`](../assets/feature-spec.md).
