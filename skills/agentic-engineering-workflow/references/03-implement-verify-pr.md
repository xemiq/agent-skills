# Phase 3: Implementation, Verification, Security & Code Review

> **When to use:** Writing application code and tests after ODD/SDD approval, running deterministic security/GDPR verification, or preparing/reviewing a Pull Request.

---

## 1. Guided Implementation Rules

1. **Preconditions:** Confirm tracker status is `In Progress`, working branch was created manually from `staging`, model matches criticality tier (ZDR/local mandatory for Tier 3 / GDPR), and [`agent-hard-rules.md`](agent-hard-rules.md) is active.
2. **Read-Only Exploration First:** Inspect existing helpers, types, module boundaries, and tests before editing files to prevent duplication and hallucinations.
3. **Atomic Execution & Red/Green TDD:**
   - In **SDD** (`/speckit.implement` or `tasks.md`): update `Status: Approved -> In Progress` in `spec.md`, and execute **one PR slice at a time** (never implement an entire multi-slice spec in one giant diff).
   - In **ODD**: make surgical edits strictly inside [`../assets/odd-brief.md`](../assets/odd-brief.md) scope (zero unrelated drive-by refactors).
   - Write or update a failing test first (*Red*, verify expected failure via `test:single`) -> write minimal clean English code (*Green*) -> refactor while keeping tests green.
4. **English & Zero-Shortcut Standard:** 100 % English for all code identifiers, filenames, schemas, routes, comments, docstrings, and commit proposals (UI/i18n copy excepted). Never silence linters/typechecks/tests (`@ts-ignore`, `any`, `eslint-disable`, `# type: ignore`) without explicit Senior approval.
5. **Context Hygiene & 3-Attempt Rule (OWASP ASI10):** Keep a clean/compacted session per PR slice. **If the agent fails 3 consecutive times on the same error/test, STOP** — do not loop blindly; inspect root cause or consult a Mid/Senior engineer.
6. **Dependency Approval Gate (Anti-*Slopsquatting*):** Before adding/upgrading any package, STOP and ask the developer with: exact name + version, why existing stack is insufficient, verification on official registry (real publisher, downloads, maintenance), license/CVE check, and Mid/Senior validation when the driver is Junior.
7. **Living Spec Sync & Anti-Blind-Delegation:**
   - Update `spec.md` / `plan.md` / `tasks.md` and the Living Spec Change Log in the **same PR** whenever implementation uncovers real design adjustments (*Spec-Anchored*).
   - Walk through the full `git diff` line-by-line; if any logic is unclear, request an agent walkthrough until the human author can explain it in their own words.

---

## 2. Deterministic Verification & Security Pyramid

> **Real Evidence Rule:** Never trust verbal agent claims. Run commands after the final edit and report actual observed outputs.

Run and verify across 3 layers (matching criticality tier):
1. **Static & Architecture:** formatter, linter, strict typecheck, build, and module boundary checks.
2. **Automated Security & Supply Chain:**
   - **Secret Scanning (blocking all tiers):** `Gitleaks` / `TruffleHog` = 0 findings; `.env` untouched; `.env.example` dummy-only.
   - **SAST:** `Semgrep` (OWASP rules) / `SonarQube` / `CodeQL` clean (blocking High/Critical in Tier 2; Medium+ in Tier 3).
   - **SCA & Lockfile:** `--frozen-lockfile` + `pnpm/npm audit`, `pip-audit`, `OSV-Scanner`, or `Trivy`.
   - **Agentic Diff Audit (OWASP ASI06 / AST10):** Flag any edit to `AGENTS.md`, `.specify/`, `.github/skills/`, MCP/Composio configs, or CI workflows for mandatory **Senior review**.
   - **DAST / AuthZ on `staging` (Tier 3 / critical Tier 2):** Baseline DAST (e.g., OWASP ZAP) and server-side AuthZ/IDOR tests before `main` promotion.
3. **Dynamic Functional Tests:** Unit tests, integration tests (including server-side ownership/tenant enforcement), and critical E2E/smoke tests.

Run the complete self-audit in [`security-and-gdpr-checklist.md`](security-and-gdpr-checklist.md) — including all 6 **GDPR controls** (data minimization, zero PII in logs/errors, zero real PII in prompts/fixtures + ZDR/local confirmation, server-side AuthZ/encryption, retention/erasure, approved subprocessors only) when `GDPR Scope = Yes` or Tier 3.

### Exception Handling
Never silence SAST/SCA findings unilaterally. Formal exceptions require written justification, a remediation tracker ticket or expiration date, and explicit **Senior approval**.

---

## 3. Anti-Fatigue PR Preparation & Code Review

1. **Human Git Execution:** Agent drafts an English Conventional Commit including task ID (e.g., `feat(billing): validate tax id format [CU-214]`) and exact Git commands; **the human developer** runs `git add`, `git commit`, and `git push`.
2. **PR Size & Entry Gate:** Ideal **≤ 300 logical LOC**, strict **max 500 logical LOC** (excluding lockfiles, generated migrations, `specs/`). Complete [`../assets/pull-request-template.md`](../assets/pull-request-template.md) including the **Comprehension Declaration** in the author's own words, and move tracker task to `Review`.
3. **Tiered Review Routing (Anti-Bottleneck):**
   - **CI + Optional AI Pre-Review (ZDR in Tier 3):** Automated filter only; AI never approves PRs.
   - **Mid Engineer (First Line):** Reviews and **approves directly to `staging`** for low-risk ODD and standard Tier 1/2 PR slices. Pre-clears tests/clarity before escalating complex PRs.
   - **Senior Engineers (Strategic Only):** Required only for `CODEOWNERS` / critical paths (architecture, constitution, DB migrations, auth/security/GDPR, Tier 3, new critical deps/MCP/Skills, `AGENTS.md`/CI edits, `staging -> main`). Use sprint reviewer rotation + fixed daily review windows; target SLA **≤ 4 business hours**.
4. **Anti-Blind-Delegation Coaching:** On non-trivial Junior PRs, reviewers run a 5-minute **Comprehension Spot-Check** (1–2 direct questions). Evaluate every PR against [`code-review-rubric.md`](code-review-rubric.md); merge to `staging` via human-executed **Squash and Merge** preserving `CU-xxxx`.
