# Code Review Rubric (Anti-Fatigue & Comprehension Standard)

> **Audience:** Human reviewers (Mid / Senior) and optional AI pre-reviewers (under ZDR when Tier 3/GDPR).
> **Rule:** AI pre-reviews may surface hints only — **human reviewers hold sole merge approval authority**.

---

## 1. Immediate Return Triggers (Stop & Return Before Deep Review)

Return the PR (`Changes Requested`) without spending Senior/Mid time if ANY trigger holds:
1. **Red CI:** Any lint, typecheck, build, test, secret scan, or blocking SAST/SCA gate failed.
2. **Oversized PR:** Exceeds **500 logical LOC** (excluding lockfiles, generated migrations, and `specs/`) without prior Senior approval — request splitting into vertical PR slices.
3. **Missing Traceability:** Missing `CU-xxxx` ClickUp ID or missing Spec/ODD Brief reference.
4. **Missing or Generic Comprehension Declaration:** Section 2 of the PR template is empty or obviously copy-pasted from an LLM without real explanation.
5. **Language or Guardrail Violations:** Non-English code identifiers/comments (outside UI/i18n copy) or silenced checks (`@ts-ignore`, `any`, `eslint-disable`, `# type: ignore`, skipped tests) lacking Senior sign-off.

---

## 2. Core Evaluation Dimensions

| Dimension | What Reviewers Verify |
| :--- | :--- |
| **1. Architecture & Constitution** | Respects `.specify/memory/constitution.md` *(or `docs/constitution.md`)*, active ADRs, and allowed module boundaries; no duplicate utilities or out-of-stack libraries. |
| **2. Correctness & Edge Cases** | Handles invalid inputs, null/empty states, concurrency/idempotency, error propagation, and rollbacks cleanly; matches accepted Spec/Brief criteria. |
| **3. Meaningful Tests** | Tests verify real behavior and failure modes rather than tautological mocks; new bug fixes include a regression test. |
| **4. Security & GDPR** | Satisfies `references/security-and-gdpr-checklist.md` (input schemas, parameterized queries, server-side AuthZ/tenant isolation, zero real PII, anti-*slopsquatting*). **Mandatory Senior escalation** if `AGENTS.md`, `.specify/`, `.github/skills/`, MCP/Composio configs, CI, DB migrations, or auth changed. |
| **5. Cognitive Clarity & Ownership** | Code is concise and readable (flag over-engineered AI boilerplate). On non-trivial Junior PRs, ask 1–2 concise comprehension spot-check questions to ensure real understanding. |

---

## 3. Standard Comment Prefixes

Use explicit prefixes so authors (especially Juniors) know exactly what blocks merge vs. what is advisory:

- **`[BLOCKER]`** — Must be fixed before approval (correctness bug, architectural violation, missing tests, broken contract).
- **`[SECURITY]`** — Must be fixed or formally excepted by a Senior (secret risk, AuthZ/IDOR, injection, unapproved dependency, GDPR violation).
- **`[COMPREHENSION]`** — Author must explain or simplify a non-obvious block before approval.
- **`[SUGGESTION]`** — Non-blocking improvement worth considering now or in a follow-up ticket.
- **`[NIT]`** — Minor stylistic remark *(never block a PR for formatting already handled by linters)*.
