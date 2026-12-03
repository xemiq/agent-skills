# Pull Request Checklist & Summary

> **Language & Hygiene:** Complete every section in **English**. PRs failing CI, exceeding **500 logical LOC** without prior Senior approval, or missing the Comprehension Declaration will be returned before deep review.

---

## Metadata

- **ClickUp Task:** `<CU-xxxx>` (`<https://app.clickup.com/t/...>`)
- **ClickUp Tag:** `<feat | enh | bug | doc | spike | seo | test>`
- **Track:** `<ODD | SDD>`
- **Spec / Brief Path:** `<specs/NNN-CU-xxxx-slug/ | ODD brief in ClickUp>`
- **Target Branch:** `<staging | main (release / hotfix only)>`

---

## 1. Summary of Changes

- **What changed:** `<2–4 concise bullets summarizing the behavioral and technical changes.>`
- **Why:** `<Link to business requirement or bug root cause.>`

---

## 2. Comprehension Declaration (Mandatory — Anti-Cognitive-Debt)

> Write this section in **your own words** (do not paste raw agent output). Reviewers use this to verify full human ownership.

- **Data & Control Flow:** `<Explain how inputs enter, are validated/transformed, persisted, and returned across modules.>`
- **Key Tradeoff / Edge Case Handled:** `<Describe the most important edge case, failure mode, or design choice and why this approach was chosen.>`
- **Agent vs. Human Breakdown:** `<State what the coding agent drafted vs. what you personally designed, simplified, debugged, or verified.>`

---

## 3. Deterministic Verification Evidence

- [ ] **Formatter & Linter:** Passed (`<command + result summary>`)
- [ ] **Strict Typecheck & Build:** Passed (`<command + result summary>`)
- [ ] **Unit & Integration Tests:** Passed with real observed output (`<command + count/scope>`)
- [ ] **Secret Scan (`Gitleaks`/`TruffleHog`):** Clean — **0 findings**
- [ ] **SAST & SCA:** Clean for project criticality tier (`<Semgrep/Sonar/audit summary>`)

---

## 4. Living Spec, Hard Rules & Security Gate

- [ ] **Living Spec Synced:** If implementation shifted contracts/design, `specs/<NNN>-<CU-id>-<slug>/` was updated in this PR *(or "N/A — ODD / no spec drift")*.
- [ ] **Hard Rules Compliance:** `.env` untouched, zero production DB/infra connections, 100 % English identifiers/comments, and all Git commits/pushes executed manually by human developer.
- [ ] **Dependency / MCP / Skill Gate:** `<"No new dependencies/MCP/skills added" | "Approved by <Senior/Mid> after anti-slopsquatting verification">`.
- [ ] **Agentic Config Audit Flag:** `<"No edits to AGENTS.md / .specify / .github/skills / CI" | "Modified — Senior review requested">`.
- [ ] **GDPR / Privacy *(if `GDPR Scope = Yes` or Tier 3)*:** ZDR/local model used, zero real PII in prompts/fixtures/logs, data minimization & AuthZ verified *(or "N/A — Tier 1/2 non-GDPR")*.

---

## 5. PR Size & Self-Review

- [ ] **Size Budget:** Diff is ≤ 500 logical LOC *(ideal ≤ 300 LOC)* or pre-approved slice.
- [ ] **Line-by-Line Self-Review:** I personally read every line of the diff prior to requesting review.
- [ ] **ClickUp Status:** Task moved to `Review` with this PR URL attached.
