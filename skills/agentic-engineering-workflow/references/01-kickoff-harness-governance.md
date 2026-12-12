# Phase 1: Project Kickoff, Harness Setup & Governance

> **When to use:** Starting a greenfield project, onboarding a brownfield codebase, updating repository harnesses, or vetting models, MCP servers, integration gateways (e.g., Composio), and agent skills.

---

## 1. Criticality Classification & GDPR Filter (Mandatory First Step)

Before writing any application code, interview the Senior Tech Lead / Product Lead to classify the project:

| Dimension | Tier 1 — Low | Tier 2 — Medium (Standard) | Tier 3 — High / Regulated (incl. GDPR) |
| :--- | :--- | :--- | :--- |
| **Typical Scope** | Internal tools, demos, prototypes without sensitive data | B2B SaaS, commercial apps, standard APIs | EU/EEA users under GDPR, sensitive PII, finance/health, mission-critical systems |
| **LLM Policy** | Approved corporate cloud (training opt-out) or local | Corporate cloud; **ZDR** preferred (mandatory if NDA requires) | **Strict ZDR cloud + DPA or approved local model ONLY** |
| **Staging Env** | Optional | Required if client validation or active users exist | Always mandatory |
| **Min. Verification** | Lint, strict types, secret scan, core unit tests | Tier 1 + critical integration tests + SAST + SCA | Tier 2 + DAST/AuthZ staging checks + full GDPR Privacy-by-Design |

### 5-Question GDPR Filter
1. Will the system process personal data of EU/EEA residents or require contractual GDPR compliance?
2. Which subprocessors (hosting, DB, ZDR LLM providers, MCP/Composio connectors) are approved?
3. How is data minimization enforced in database schemas and DTOs?
4. What is the technical mechanism for retention, export, and right-to-be-forgotten erasure?
5. How do we guarantee zero real PII in logs, agent prompts, test fixtures, and local/staging seeds?

> **Automatic Rule:** Answering **Yes** to Question 1 automatically enforces **Tier 3** model and data controls.

---

## 2. Stack, Topology & Technical Constitution

1. **Stack & Maintainability:** Prefer strongly typed languages, strict schema validators, and mature ecosystems (reduces agent hallucinations and *slopsquatting* risk).
2. **Default Topology & Architecture:**
   - **Monorepo** by default when frontend and backend share contracts/types.
   - **Modular Monolith** by default for small-to-medium teams (avoid microservices unless justified by a formal ADR).
3. **Instantiate Project Constitution & Initial ADRs:**
   - Initialize **GitHub Spec Kit** using the team's audited `specify-cli` version and portable skill layout (`.github/skills/speckit-*`). Customize `.specify/templates/` with [`../assets/feature-spec.md`](../assets/feature-spec.md) fields.
   - Populate `.specify/memory/constitution.md` *(fallback: `docs/constitution.md`)* in English from [`../assets/constitution.md`](../assets/constitution.md).
   - Record structural decisions (`ADR-0001`..`0004`: architecture/topology, stack/DB, authN/authZ, hosting/CI/observability) using [`../assets/adr-template.md`](../assets/adr-template.md).
   - Require peer review from a second Senior Engineer on Tier 2/3 constitutions before Sprint 1.
4. **Branching & Staging Selection:**
   - **Option A — Hardened Staging-First (Default):** `staging` is the integration base branch; `main` is production-only. Short-lived branches (`<tag>/CU-xxxx-slug`), Feature Flags, `hotfix/*` from `main` with immediate back-merge, and `staging -> main` promotion via Merge Commit + SemVer tag.
   - **Option B — Trunk-Based + Release Tags (Optional):** For continuous-delivery products with mature test suites and PR preview environments.

### Brownfield Adaptation
Run **read-only exploration** first (no premature mass refactors), classify criticality/GDPR, run baseline secret + dependency scans, separate *As-Is* legacy zones from *To-Be* rules for new/touched code in `constitution.md`, and capture legacy gotchas in `AGENTS.md`.

---

## 3. Repository Harness & Versioned Memory

1. **Root `AGENTS.md`:** Instantiate [`../assets/AGENTS.md`](../assets/AGENTS.md) at repo root (**100–180 lines, strict max 200**). Tool-specific files (`CLAUDE.md`, `.cursor/rules/`, `.github/copilot-instructions.md`) must be 3–5 line pointers to `AGENTS.md` only — never duplicate rules.
2. **Deterministic Sensors:** Configure strict typing, auto-formatting, linting, module boundary checks, fast full + single-test commands (`test:unit`, `test:single`), `.env.example` (dummy values only), and non-bypassable CI mirroring local checks.
3. **Git-Versioned Memory Layers:**
   - `.specify/memory/constitution.md` (architectural law), `AGENTS.md` (operational harness), `docs/adr/` (decisions), `specs/<NNN>-<CU-id>-<slug>/` (living functional memory tracked by `Status`), `.github/skills/` (audited procedural skills).
   - **Memory Poisoning Defense (OWASP ASI06):** Shared context/memory files only change via human-reviewed PRs.
4. **PR & Review Scaffolding:** Install [`../assets/pull-request-template.md`](../assets/pull-request-template.md) to `.github/pull_request_template.md` and [`../assets/CODEOWNERS`](../assets/CODEOWNERS) to `.github/CODEOWNERS`.
5. **Local Isolation:** Run local databases/queues via Docker with synthetic seeds only — never point local dev or tests to production.
6. **Enforce Hard Rules with Tool Permissions (Optional):** Rules in prose are requests; permissions are controls. Where the agent tool supports it, deny the forbidden Git commands from [`agent-hard-rules.md`](agent-hard-rules.md) §3 at the tool level.

   > **Example only (Claude Code, `.claude/settings.json`).** Other tools have equivalent mechanisms; adapt the syntax to the tool in use and keep `AGENTS.md` as the tool-agnostic source of truth.

   ```json
   {
     "permissions": {
       "deny": [
         "Bash(git add:*)",
         "Bash(git commit:*)",
         "Bash(git push:*)",
         "Bash(git merge:*)",
         "Bash(git rebase:*)",
         "Bash(git cherry-pick:*)",
         "Bash(git tag:*)",
         "Bash(git reset --hard:*)",
         "Bash(git checkout -f:*)",
         "Bash(git checkout -b:*)",
         "Bash(git switch -c:*)",
         "Bash(git worktree add -b:*)",
         "Bash(git stash:*)"
       ]
     }
   }
   ```

   Prefix rules cannot cleanly separate forbidden `git branch <name>` from allowed bare `git branch`, and they miss reordered flags (e.g., `git worktree add <path> -b <name>`). Cover those cases with a pre-tool hook if the tool supports one; the prose rule still applies.

---

## 4. Model, MCP/Gateway & Skill Governance (Pre-Execution)

- **No Shadow AI:** Never paste client code, specs, or PII into unapproved personal AI accounts.
- **MCP Servers & Gateways (e.g., Composio):** Default to least-privilege read-only scopes; individual developer credentials (no shared admin tokens); **zero production environments or databases**; explicit Senior approval required before adding any new connector; verify GDPR subprocessor status on Tier 3.
- **Shared Skills (OWASP AST10):** Audit `SKILL.md` and scripts completely (AST01/AST03/AST05 — no `.env` access, no unpinned remote instruction URLs, obeys [`agent-hard-rules.md`](agent-hard-rules.md)). Audit GitHub Spec Kit (`specify-cli` + `.github/skills/speckit-*`) once at a pinned version and forbid automated `git commit`/`push` or off-`staging` branch creation by helper scripts.
