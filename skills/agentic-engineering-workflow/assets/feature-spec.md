# Feature Specification (Living Spec — SDD)

> **Language Rule:** Write the entire specification in **English**. Keep it concise, testable, and scoped to **one vertical feature**. Update this document if implementation reveals new constraints (*Spec-Anchored*, never frozen waterfall).

---

## Feature Metadata

| Field | Value |
| :--- | :--- |
| **Feature Directory** | `specs/<NNN>-<CU-id>-<slug>/` |
| **ClickUp Task** | `<CU-xxxx>` (`<https://app.clickup.com/t/...>`) |
| **ClickUp Tag** | `<feat | enh | bug | seo>` |
| **Criticality Tier** | `<Tier 1 | Tier 2 | Tier 3>` |
| **GDPR Impact** | `<Yes | No>` *(if Yes, detail data controls in Section 4)* |
| **Status** | `<Draft | Approved | In Progress | Completed>` |
| **Author (Driver)** | `<Name (Sr | Mid | Jr)>` |
| **Approver (Human Gate #1)** | `<Mid or Senior Name>` |
| **Working Branch (from `staging`)** | `<feat/CU-xxxx-slug>` |

---

## 1. Problem Statement & Business Outcome

- **What & Why:** `<Describe the user or business problem and expected outcome in 2-4 sentences.>`
- **Actors / Personas:** `<Who triggers or uses this capability.>`

---

## 2. Scope & Explicit Out-of-Scope

- **In Scope:**
  - `<Bullet list of included behavior>`
- **Explicit Out-of-Scope:**
  - `<What is intentionally excluded from this feature/sprint to prevent scope creep>`

---

## 3. Functional Requirements & Acceptance Criteria

- **FR-1:** `<Requirement description>`
  - *Acceptance:* **Given** `<precondition>`, **When** `<action>`, **Then** `<observable result>`.
- **FR-2:** `<Requirement description>`
  - *Acceptance:* **Given** `<precondition>`, **When** `<action>`, **Then** `<observable result>`.

---

## 4. Edge Cases, Failure Modes & Security / GDPR Controls

- **Edge Cases & Errors:** `<Invalid inputs, empty states, concurrency/idempotency, timeouts, retries.>`
- **AuthN / AuthZ & Input Validation:** `<Required roles/permissions, server-side ownership checks, boundary schema validation.>`
- **GDPR & Privacy Controls *(if applicable)*:** `<Data minimization, zero real PII in logs/tests, retention/deletion impact, ZDR model confirmation.>`

---

## 5. Technical Plan Summary *(Aligns with Spec Kit `plan.md`)*

- **Constitution & ADR Alignment:** Verified against `.specify/memory/constitution.md` *(or `docs/constitution.md`)* and `<relevant ADR IDs>`.
- **Impacted Modules & Files:** `<List exact modules/layers touched; confirm allowed dependency direction.>`
- **Data Model / API Contract Changes:** `<New tables/columns, migrations, endpoint schemas, or "None".>`
- **New Dependencies Proposed (Approval Gate):** `<List package + reason, or "None — uses approved stack only".>`

---

## 6. Atomic Tasks & Vertical PR Slicing *(Aligns with Spec Kit `tasks.md`)*

> Break large features into small, reviewable vertical PR slices (avoid monolithic PRs).

### PR Slice 1: `<Short vertical slice name>`
- [ ] Write failing unit/integration tests for `<slice 1 behavior>` (*Red*)
- [ ] Implement `<domain/service/endpoint/UI>` in English (*Green*)
- [ ] Run lint, typecheck, and targeted tests; verify clean diff

### PR Slice 2: `<Short vertical slice name>` *(if needed)*
- [ ] Write failing tests for `<slice 2 behavior>`
- [ ] Implement `<remaining integration/UI>` in English
- [ ] Verify full suite, security checks, and update living spec status

---

## 7. Living Spec Change Log

| Date | Discovery / Adjustment During Implementation | Updated File(s) | Approved By |
| :--- | :--- | :--- | :--- |
| `<YYYY-MM-DD>` | `<Initial spec approved>` | `spec.md, plan.md, tasks.md` | `<Approver>` |
