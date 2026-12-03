# Project Technical Constitution

> **Audience:** Human engineers and AI coding agents.
> **Purpose:** Single architectural and technical source of truth for this project. Agents must read this file before proposing plans or writing code. Every section must be written in English.

---

## Project Metadata

| Field | Value |
| :--- | :--- |
| **Project Name** | `<project-name>` |
| **Project Type** | `<Greenfield | Brownfield>` |
| **ClickUp Space / List URL** | `<https://app.clickup.com/...>` |
| **Criticality Tier** | `<Tier 1 (Low) | Tier 2 (Medium) | Tier 3 (High / Regulated)>` |
| **GDPR Scope** | `<Yes | No>` |
| **Approved LLM Policy** | `<Corporate Cloud (No Training) | ZDR Mandatory | Local Only>` |
| **Repository Topology** | `<Monorepo | Polyrepo>` |
| **Architectural Style** | `<Modular Monolith | Microservices | Other (requires ADR)>` |
| **Staging Environment** | `<Required | Optional>` |
| **Branching Model** | `<Option A: Staging-First (Default) | Option B: Trunk-Based + Release Tags>` |
| **Lead Senior Engineer** | `<name>` |
| **Reviewing Senior Engineer** | `<name>` |

---

## 1. Product Purpose, Scope & Non-Goals

- **Core Problem Solved:** `<2-4 concise sentences explaining what the system does and for whom.>`
- **In Scope (Current Phase):** `<Bullet list of core capabilities.>`
- **Explicit Non-Goals:** `<What this system intentionally does NOT build right now to prevent scope creep and agent over-engineering.>`

---

## 2. Approved Technology Stack

> **Rule for Agents:** Do NOT introduce new frameworks, ORMs, state managers, UI kits, or utility libraries outside this list without explicit developer approval and a justified decision.

| Layer | Approved Technology & Pinned Major Version | Notes / Constraints |
| :--- | :--- | :--- |
| **Language & Runtime** | `<e.g., TypeScript 5.x / Node.js 22 LTS>` | `<Strict mode enabled>` |
| **Backend Framework** | `<e.g., NestJS 11 / FastAPI 0.115>` | `<...>` |
| **Frontend Framework** | `<e.g., Next.js 15 / React 19>` | `<...>` |
| **Database & ORM** | `<e.g., PostgreSQL 16 + Prisma / Drizzle>` | `<Local Docker for dev; never connect to prod>` |
| **Authentication / AuthZ** | `<e.g., Auth0 / Clerk / Custom JWT + RBAC>` | `<Refer to ADR-0003>` |
| **Testing Stack** | `<e.g., Vitest, Playwright, Supertest>` | `<...>` |
| **CI/CD & Security Tools** | `<e.g., GitHub Actions, Gitleaks, Semgrep>` | `<...>` |

### Explicitly Prohibited / Out-of-Stack Technologies
- `<e.g., No raw SQL string concatenation; no Moment.js; no untyped JS files; no CSS-in-JS if Tailwind is standardized.>`

---

## 3. Architecture & Module Boundaries

- **Directory Structure:**
  ```text
  <src/ or apps/ & packages/ layout with brief 1-line role per top-level folder>
  ```
- **Allowed Dependency Direction:**
  - `<e.g., Presentation/API -> Application/Use-Cases -> Domain <- Infrastructure (ports & adapters).>`
- **Forbidden Cross-Module Imports:**
  - `<e.g., Domain modules must not import framework HTTP objects; Module A cannot import internal files of Module B directly — use public module index/contracts.>`
- **Shared Contracts & Types:**
  - `<Define where DTOs, schemas, and shared validation rules live.>`

---

## 4. Code, Naming & API Standards

- **Language Rule (Hard Rule):** All code identifiers (variables, functions, classes, types, files, DB tables/columns, API routes/fields), comments, docstrings, and commit messages MUST be in **English**. Only i18n/UI copy files may use the product's target user language.
- **Strict Typing:** `<e.g., strict: true, no implicit any, no @ts-ignore without inline justification and reviewer approval.>`
- **Boundary Validation:** `<e.g., All external inputs (HTTP bodies, query params, webhooks, env vars, queue payloads) must be schema-validated at entry boundaries.>`
- **API & Error Contract:** `<Standard response envelope, HTTP status mapping, structured error codes, pagination format.>`
- **Logging & Observability:** `<Structured JSON logs, correlation/request IDs; strictly zero PII, tokens, or secrets in logs.>`

---

## 5. Testing, Quality & Security Baselines

- **Required Test Layers (by Criticality Tier):**
  - Unit tests: `<Required scope and coverage expectations for domain/business logic.>`
  - Integration tests: `<Required for API endpoints, DB queries, and external adapters.>`
  - E2E / Critical-flow tests: `<Required smoke/E2E coverage when applicable.>`
- **Deterministic Quality Gates:** All PRs must pass formatting, linting, strict type checking, automated tests, secret scanning, and SAST/SCA checks configured in CI.
- **Security Baseline:**
  - Parameterized queries only; strict auth checks on every protected route/action (no trusting client-supplied user/tenant IDs).
  - Secrets managed strictly via environment injection; `.env` is never committed or read by agents.
- **GDPR / Privacy-by-Design Controls *(Complete if GDPR Scope = Yes)*:**
  - Data minimization rules per entity: `<...>`
  - Retention, export, and erasure (right-to-be-forgotten) strategy: `<...>`
  - Approved subprocessor list & ZDR confirmation: `<...>`

---

## 6. Brownfield Evolution Rules *(Remove if Greenfield)*

- **As-Is Legacy Zones:** `<List legacy modules that must not be refactored outside explicit ticket scope.>`
- **To-Be Rule for New/Touched Code:** `<All new modules and touched files follow Sections 2–5 without rewriting unrelated legacy files.>`
- **Known Fragile Areas:** `<Pointer to AGENTS.md caveats and existing technical debt tickets in ClickUp.>`

---

## 7. Amendment Policy

- Minor clarifications may be updated via PR reviewed by a Senior Engineer.
- Structural changes (stack additions, architecture shifts, security posture changes, branching model changes) require an accepted **ADR** in `docs/adr/` and explicit approval from a **Senior Engineer** (two Seniors for Tier 2/3 stack or architecture changes).
