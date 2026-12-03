# Compound Engineering Retrospective Note

> **Goal:** Turn recurring agent mistakes, PR bottlenecks, and production incidents into permanent deterministic improvements to the repository harness (not longer chat prompts). Write in **English**.

| Field | Value |
| :--- | :--- |
| **Date** | `<YYYY-MM-DD>` |
| **Sprint / Release / Incident** | `<Sprint XX | Release vX.Y.Z | Incident CU-xxxx>` |
| **Project** | `<project-name>` (`<Tier 1 | Tier 2 | Tier 3>`) |
| **ClickUp Reference** | `<CU-xxxx>` |
| **Facilitator** | `<Senior / Mid Name>` |

---

## 1. Agent Failure Modes & Delivery Friction Observed

- `<e.g., Agent attempted to import deprecated helper / suggested unapproved package / generated oversized diff.>`
- `<e.g., Bottleneck on Senior reviews due to PR > 450 LOC lacking vertical slice split.>`

---

## 2. Deterministic Harness Upgrades (Priority Order)

> Prefer fixes in this order: **(1) Linter / Typecheck / Test** -> **(2) `AGENTS.md` or Constitution** -> **(3) Skill or `.specify/templates/`** -> **(4) ADR**.

| Priority Layer | Concrete Improvement | Owner | ClickUp Task / PR |
| :--- | :--- | :--- | :--- |
| `<1. Linter / Test>` | `<Add ESLint import boundary rule / regression test>` | `<Name>` | `<CU-xxxx>` |
| `<2. AGENTS.md>` | `<Add 2-line gotcha on module X>` | `<Name>` | `<CU-xxxx>` |

---

## 3. Context & Access Pruning Checklist

- [ ] **`AGENTS.md` Pruned:** Root `AGENTS.md` remains **≤ 200 lines**; obsolete notes or rules already enforced by linters removed.
- [ ] **Specs Status Synced:** Completed feature folders in `specs/` are marked `Status: Completed`.
- [ ] **MCP / Composio / Skills Hygiene:** Unused project tokens, stale Composio scopes, or unmaintained skills revoked/removed.

---

## 4. Team & Junior Coaching Takeaways

- `<Key architectural pattern, debugging habit, or comprehension topic to reinforce in next sprint's shadow reviews.>`

---

## 5. Sprint KPI Snapshot

- **Median PR Size:** `<XXX LOC>` (Target ≤ 300) | **Median Review Latency:** `<X.X h>` (Target ≤ 4 h)
- **Hotfixes / Rollbacks:** `<N>` | **Security / Secret Findings:** `<0>` | **Comprehension Returns:** `<N>`
