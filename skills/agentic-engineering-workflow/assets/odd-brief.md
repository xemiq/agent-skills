# ODD Brief (Lightweight Task Plan)

> **Use for:** Simple `bug`, small `enh`, `doc`, `seo`, `test`, or time-boxed `spike` tasks that meet ALL ODD criteria (no Spec Kit required). Write in **English**.

| Field | Value |
| :--- | :--- |
| **ClickUp Task** | `<CU-xxxx>` (`<https://app.clickup.com/t/...>`) |
| **Tag** | `<bug | enh | doc | seo | test | spike>` |
| **Track** | `<ODD | Spike (Throwaway Branch)>` |
| **Author (Driver)** | `<Name (Sr | Mid | Jr)>` |
| **Working Branch** | `<fix/CU-xxxx-slug>` *(created manually from `staging`)* |
| **Criticality / GDPR** | `<Tier 1 | Tier 2 | Tier 3> / <GDPR: Yes | No>` |

---

## 1. Objective
- `<1–3 concise sentences describing what needs to be fixed, improved, or investigated.>`

## 2. Read-Only Exploration Summary
- **Impacted Files:** `<List exact files inspected before editing.>`
- **Root Cause / Finding:** `<Brief factual summary from reading code and existing tests.>`
- **Boundary Check:** Confirmed NO database schema changes, NO breaking API contract changes, and NO cross-module rewrites.

## 3. Acceptance Criteria
- [ ] `<Observable behavior or fix verified>`
- [ ] `<Unit/regression test added or updated (Red -> Green)>`
- [ ] `<No real PII used; code and comments strictly in English>`

## 4. Verification Commands
```bash
<lint_command>
<typecheck_command>
<test_command>
```

## 5. Scope Guardrail
- [ ] **ODD Confirmed:** Scope remained within 1 module / 1 small PR *(if scope grew, STOP and escalate to the SDD workflow)*.
- [ ] **If `spike`:** Branch is strictly exploratory and will **NEVER** be merged to `staging` or `main`.
