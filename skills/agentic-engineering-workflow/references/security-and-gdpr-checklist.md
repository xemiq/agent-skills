# Security & GDPR Verification Checklist

> **Audience:** AI coding agents (mandatory self-audit before handoff) and human reviewers (Mid / Senior) before approving any Pull Request.
> **Scope:** Applies to every PR across all criticality tiers. Section 6 is mandatory whenever `GDPR Scope = Yes` or `Criticality = Tier 3` in `.specify/memory/constitution.md` *(or `docs/constitution.md`)*.

---

## 1. Secrets & Credentials

- [ ] `.env` and `.env.*` files remain untouched, unlogged, and excluded from commits.
- [ ] `.env.example` contains newly added variable names with safe dummy values only.
- [ ] Secret scanner (`Gitleaks` / `TruffleHog`) passed locally and in CI with **0 findings**.
- [ ] No hardcoded API keys, JWT secrets, passwords, private keys, or connection strings exist in source code or tests.

## 2. Application Security (OWASP Top 10)

- [ ] All external inputs (HTTP bodies, query/path params, headers, webhooks, queues, env vars) are strictly schema-validated at boundaries.
- [ ] Database access uses parameterized queries/ORM bindings only (zero raw string interpolation).
- [ ] Authentication and server-side Authorization (RBAC + resource ownership / tenant isolation) are enforced on every protected route and action — never trust client-supplied `userId` or `tenantId`.
- [ ] Defenses against XSS, CSRF, SSRF, and path traversal are verified where applicable.
- [ ] Error responses are safe and structured without exposing stack traces, SQL errors, or internal infrastructure details.

## 3. Supply Chain & Anti-*Slopsquatting*

- [ ] Every newly added or upgraded dependency received explicit human approval prior to installation.
- [ ] Package names, publishers, maintenance status, and licenses were verified on the official registry (anti-*slopsquatting*).
- [ ] Lockfiles are updated and CI installs using `--frozen-lockfile` (or equivalent).
- [ ] SCA scan (`pnpm/npm audit`, `pip-audit`, `OSV-Scanner`, or `Trivy`) reports **0 unapproved High/Critical CVEs**.

## 4. Agentic Security (OWASP ASI & AST10)

- [ ] Any edit to `AGENTS.md`, `.specify/`, `.github/skills/`, MCP/Composio configs, or CI/CD workflows is explicitly flagged for **Senior Engineer** review (ASI06 / AST10).
- [ ] No external/unvetted skill URLs or untrusted prompt-injection payloads exist in code, templates, or docs.
- [ ] No MCP server, Composio integration, script, or test points to production databases or production credentials.

## 5. Deterministic Verification Evidence

- [ ] Formatter, linter, strict typecheck, build, unit/integration tests, SAST (`Semgrep` / `SonarQube` / `CodeQL`), and secret scans were actually executed after the final edit with real passing outputs observed.
- [ ] No linters, type checks (`@ts-ignore`, `eslint-disable`, `# type: ignore`), security rules, or tests were silenced or bypassed without documented **Senior Engineer** approval.
- [ ] For Tier 3 (or high-risk Tier 2) releases to `main`, DAST / AuthZ verification on `staging` is clean.

## 6. GDPR & Privacy Controls *(Mandatory if `GDPR Scope = Yes` or Tier 3)*

- [ ] Work was conducted exclusively on an approved **ZDR** cloud account or approved local model.
- [ ] **Zero real user PII** appears in prompts, test fixtures, seed scripts, mocks, error payloads, or logs.
- [ ] **Data Minimization:** New database schemas, API payloads, and DTOs collect and expose only strictly required personal fields.
- [ ] **Retention & Erasure:** New personal-data entities support documented retention periods, export, and cascading deletion/anonymization (right to be forgotten).
- [ ] **Approved Subprocessors Only:** No unapproved third-party SDK, analytics tracker, MCP server, or Composio connector receives EU personal data.
