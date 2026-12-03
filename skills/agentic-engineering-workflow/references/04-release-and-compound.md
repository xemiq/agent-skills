# Phase 4: Staging QA, Production Releases, Observability & Compound Retrospectives

> **When to use:** Managing `staging` integration, Feature Flags, `staging -> main` production releases, urgent `hotfix/*` patches, post-deploy observability, or sprint/post-incident Compound Engineering retrospectives.

---

## 1. Branching, Staging & Release Flow (Option A: Hardened Staging-First Default)

1. **Branch Naming (Aligned to Tags):** `feat/CU-xxxx-slug`, `fix/CU-xxxx-slug`, `enh/CU-xxxx-slug`, `doc/CU-xxxx-slug`, `seo/CU-xxxx-slug`, `test/CU-xxxx-slug`, `spike/CU-xxxx-slug` (throwaway — never merge), and `hotfix/CU-xxxx-slug` (branched from `main` only).
2. **Four Golden Rules:**
   - Keep working branches short-lived (**≤ 2–3 days** via vertical PR slices).
   - Wrap incomplete or client-pending features in **Feature Flags** (disabled by default in production) so one unapproved feature never blocks other features in `staging`.
   - **Promote `staging -> main` strictly via Merge Commit (NEVER Squash)** + SemVer tag (`vX.Y.Z`) to preserve shared commit history and prevent recurring merge conflicts.
   - Enforce strict Branch Protection on `staging` and `main` (zero direct pushes, CI + human review required).

### Urgent Production `hotfix/*` Protocol
1. Create urgent `bug` ticket (`CU-xxxx`) and manually branch `hotfix/CU-xxxx-slug` from updated **`main`**.
2. Apply minimal fix + regression test, pass verification pyramid, and get mandatory **Senior approval**.
3. Merge to `main` and deploy with `PATCH` tag (`vX.Y.Z+1`).
4. **Immediate Mandatory Back-Merge:** Merge **`main -> staging`** immediately so the patch is never lost or overwritten.

### Optional Alternative (Option B: Trunk-Based + Release Tags)
For continuous-delivery products selected at kickoff: short `feat/*` branches merge into `main` behind Feature Flags, auto-deploying to Staging; Production promotes the exact tested build artifact via Release Tag + Senior approval.

---

## 2. Release Promotion, Closure & Post-Deploy Observability

### Pre-Promotion Checklist (`staging -> main`)
- [ ] Included tasks are in `Review`, validated functionally in `staging`, and smoke/E2E tests pass (plus DAST/AuthZ on Tier 3).
- [ ] Database migrations verified backward-compatible and safe.
- [ ] Release notes list included `CU-xxxx` IDs and a clear rollback plan.
- [ ] Human-only execution by a **Senior Engineer** (agents never merge, tag, or deploy to `main`).

### Closure & Observability Loop
1. After successful production deploy, move tracker tickets `Review -> Closed` and set `Status: Completed` in `specs/<NNN>-<CU-id>-<slug>/spec.md`.
2. Monitor error logs, latency, `5xx` rates, and alerts for **30–60 minutes** post-release (strictly **zero PII** in logs).
3. Convert anonymized production anomalies into `bug` or `hotfix` tracker tickets — never grant coding agents access to production databases or raw PII logs. Roll back to previous `vX.Y.Z` tag immediately if blocking regressions occur.

---

## 3. Compound Engineering & Continuous Improvement

> **Core Principle:** Every recurring agent mistake or review bottleneck is a harness bug to fix deterministically — never solve it by writing longer chat prompts.

### Upgrade Priority Hierarchy
1. **Deterministic Sensor (Top Priority):** Add a linter rule, stricter type check, module-boundary rule, or regression test.
2. **Operational / Constitutional Memory:** Add a crisp 1–2 line rule in `AGENTS.md` (or PR-reviewed update to `.specify/memory/constitution.md`).
3. **Skill or Template:** Refine `.specify/templates/` or shared AST10-audited skills.
4. **ADR:** Record a new `docs/adr/` if an architectural pattern changes.

### Sprint / Post-Incident Compound Ritual (15–30 min)
Use [`../assets/compound-retro-note.md`](../assets/compound-retro-note.md) to:
1. Log agent failure modes and review bottlenecks observed.
2. Assign 1–3 deterministic harness upgrades as real PRs or tracker tasks.
3. **Prune Context & Access:** Keep root `AGENTS.md` **≤ 200 lines** (remove obsolete notes or rules already enforced by linters), confirm finished specs are `Status: Completed`, and revoke unused project tokens, MCPs, or integration scopes.

### 6 Balanced Team KPIs
Track monthly from Git, CI, and the tracker:
1. **Median PR Size:** ≤ 300 logical LOC (0 % unapproved > 500).
2. **Review Latency:** First response ≤ 4 business hours (early warning for Senior bottlenecks).
3. **14-Day Code Churn / Rework:** Stable/low post-merge rewrites.
4. **Change Failure Rate / Hotfixes:** < 10 % of releases requiring rollback or hotfix.
5. **Security Hygiene:** 0 exposed secrets; 0 overdue High/Critical CVEs.
6. **Cognitive Debt & Junior Growth:** Low `[COMPREHENSION]` return rate + weekly shadow reviews.
