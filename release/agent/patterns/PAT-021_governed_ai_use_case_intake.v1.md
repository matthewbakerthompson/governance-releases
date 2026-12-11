# PAT-021 — Governed AI Use-Case Intake (v1)
This pattern is a **reference implementation approach** for the front door of AI: registering every use case, tiering it on consequence, naming its owner and oversight, choosing its model and provider deliberately, and recording how users are told they are dealing with AI.

---

## Pattern metadata

- **Pattern ID**: `PAT-021`
- **Name**: Governed AI Use-Case Intake
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Model Risk / Data Governance
- **Primary domain**: Artificial Intelligence & Machine Learning
- **TOGAF domain**: Business Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- AI features arrive from many directions: teams build assistants, vendors switch on AI in products already licensed, and analysts adopt tools directly. Without one intake the enterprise cannot answer an examiner's first question, which AI does it use, for what, and who is accountable.

**Outcome**
- Every AI use case, including embedded vendor AI, has an inventory record before it reaches production.
- Each has a risk tier, a named owner, an oversight model proportionate to the tier, and a documented model choice.
- Third-party AI providers are tiered and held to the enterprise control profile.
- User-facing AI states how users are informed.

---

## 2) When to use / when not to use

**Use this pattern when**
- A new AI use case is proposed, an existing one changes scope, data or decision authority, or a vendor enables an AI feature.

**Do not use this pattern when**
- The change does not involve a model; the architecture intake procedure (`PROC-002`) alone applies.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `AI-01` — AI use cases must be inventoried and risk-tiered at intake
- `AI-02` — AI use cases must have a defined owner and accountable human oversight
- `AI-04` — Model selection and build, buy, or fine-tune decisions must be documented and justified
- `AI-09` — Human oversight must be defined in proportion to risk tier
- `AI-13` — Third-party AI and foundation-model providers must meet the enterprise control profile
- `AI-20` — Users must be informed when interacting with AI, and provenance disclosed where required

**Derived from principles (IDs)**
- `AIP-01` — AI must serve a defined business outcome
- `AIP-03` — Keep a human accountable in proportion to risk
- `AIP-04` — Make AI risk explicit and measurable
- `AIP-05` — Design AI to be explainable and contestable

**External references (non-normative)**
- NIST AI RMF 1.0 (GOVERN, MAP)
- ISO/IEC 42001:2023
- Regulation (EU) 2024/1689, Article 6 and Annex III

---

## 4) Architecture (high-level design)

**Mermaid (AI use-case intake — register, tier, route)**

```mermaid
flowchart TD
  A["AI use case proposed, changed, or vendor AI enabled"] --> R["Register in the AI use-case inventory"]
  R --> T{"Tier on consequence"}
  T -->|T1| F["Automated checks"]
  T -->|T2| S["Architect sign-off"]
  T -->|T3| B["Review board with model risk"]
  T -->|T4| X["Rejected with reason"]
  F --> K["Owner, oversight model, model selection, provider profile, disclosure recorded"]
  S --> K
  B --> K
  K --> P["Production via the AI gateway"]
  P --> V["Re-tier on change; review on cadence"]
```

- **AI use-case inventory**: one record per use case (purpose, owner, data sources, decisions, model, provider, tier, oversight model, disclosure method), linked to the systems that run it.
- **Tiering rubric**: T1 Minimal to T4 Prohibited, keyed on data sensitivity, customer impact, reversibility, novelty, external exposure and autonomy.
- **Model selection record**: options considered against capability, cost, latency, residency, explainability need and tier; the least costly option that passes the evaluation set.
- **Provider profile**: data-use terms, no training on enterprise data without agreement, subprocessors, residency, indemnity and exit path (`VEND-02`, `VEND-05`).
- **Review routing**: T1 automated checks, T2 architect sign-off, T3 the review board with model risk, T4 rejected (`PROC-002`).

---

## 5) Pattern steps (how to implement)

1. **Register** the use case with purpose, owner, data, decisions and intended users.
2. **Tier** it with the rubric; record the criteria that set the tier.
3. **Name the oversight model** for the tier; T3 and higher name a human able to override and stop.
4. **Record the model selection**, and for a third-party provider, its tier and control profile.
5. **Record disclosure** for user-facing AI.
6. **Route for review** by tier and record the decision (`GOV-08`).
7. **Re-tier on change** of scope, data or decision authority, and review the record on cadence.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Inventory record before production, including embedded vendor AI
- Tier, owner and oversight model on every record
- Model selection record for T2 and higher
- Provider profile for every third-party model

**Recommended**
- Intake integrated with procurement so vendor AI features are caught at contract
- Quarterly reconciliation of the inventory against gateway traffic (`PAT-020`)

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `ai_use_cases.use_case_id`, `risk_tier`, `owner_org_id`, `oversight_model`, `model_selection_record`, `vendor_control_profile`, `disclosure_method`

**Evidence**
- Inventory export with tiers and owners
- Review decisions for T2 and higher
- Reconciliation of inventory against gateway traffic

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Inventory freshness is reviewed on cadence; records with no traffic for two review cycles are retired.

---

## 9) Security & risk considerations

- The inventory itself is sensitive (it maps where regulated data meets models); restrict write access to intake roles.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- A T4 use case is rejected at intake with its reason recorded; it is not waivable.

---

> Classification Notice: This document is intended for internal governance, architecture, and operational stakeholders. Distribution should follow approved enterprise information handling controls.

## Version Control Record

| Field | Value |
|---|---|
| Document Version | v0.1 |
| Change Type | Not set |
| Supersedes | None |
| Effective Date | Not yet effective |
| Next Review Date | Not set |
| Release Owner | EA / Model Risk / Data Governance |

## Approval Record

| Field | Value |
|---|---|
| Circulated To | Not circulated yet |
| Review Window | Not set |
| Approval Status | Draft |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Model Risk / Data Governance |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
