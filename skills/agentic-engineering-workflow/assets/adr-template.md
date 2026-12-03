# ADR-XXXX: <Short Imperative Decision Title>

| Field | Value |
| :--- | :--- |
| **ADR ID** | `ADR-XXXX` |
| **Status** | `<Proposed | Accepted | Superseded by ADR-YYYY | Deprecated>` |
| **Date** | `<YYYY-MM-DD>` |
| **Author** | `<Name (Role)>` |
| **Approving Senior(s)** | `<Senior Engineer Name(s)>` |
| **ClickUp / Spec Link** | `<CU-xxxx | specs/...>` |

---

## 1. Context & Problem Statement

<Describe the architectural, technical, security, or operational problem being solved, relevant constraints (project criticality tier, GDPR requirements, client constraints), and why a formal decision is required now.>

---

## 2. Decision Drivers

- **Functional & Business Fit:** `<Key capability or SLA requirements.>`
- **Security & Privacy (GDPR / Compliance):** `<Data residency, ZDR, auth, or supply-chain constraints.>`
- **Team Maintainability (Senior / Mid / Junior) & Agent Harness:** `<Type safety, clarity, testability, learning curve.>`
- **Operational Cost & Delivery Speed:** `<Infra cost, staging parity, maintenance overhead.>`

---

## 3. Considered Options

| Option | Pros | Cons / Risks | Estimated Effort / Cost |
| :--- | :--- | :--- | :--- |
| **Option 1: `<Name>`** | `<...>` | `<...>` | `<...>` |
| **Option 2: `<Name>`** | `<...>` | `<...>` | `<...>` |
| **Option 3: `<Name>`** *(optional)* | `<...>` | `<...>` | `<...>` |

---

## 4. Decision Outcome

- **Chosen Option:** `<Option X — Name>`
- **Rationale:** `<Clear explanation of why this option best satisfies the decision drivers and project constitution.>`

---

## 5. Consequences & Mitigations

- **Positive Consequences:**
  - `<...>`
- **Negative Consequences / Tradeoffs:**
  - `<...>`
- **Risks & Mitigations:**
  - `<Risk -> Concrete mitigation or follow-up ClickUp task.>`

---

## 6. Guardrails for Coding Agents

> **Actionable constraints resulting from this ADR (keep concise so agents can follow them strictly):**

1. `<e.g., All database queries must go through repository modules under src/modules/<domain>/infra/; never call ORM clients directly from controllers.>`
2. `<e.g., Never introduce alternative libraries for this concern without a superseding ADR.>`
3. `<e.g., ...>`
