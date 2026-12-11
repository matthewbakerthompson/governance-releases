---
standard_id: AI-17
title: "Fairness and bias must be assessed for consequential use cases"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-04, AIP-05]
related_standards: [AI-10, AI-11]
reference_ids: [ECOA-REGB, NISTAIRMF-MEASURE, ISO42001-2023-6.1]
required_fields: [ai_use_cases.fairness_assessment_ref]
evidence_types: [ReferenceId]
verification_summary: "Each T3 and higher customer-affecting use case has a fairness assessment with metrics and mitigations"
---
# AI-17 - Fairness and bias must be assessed for consequential use cases
## 1. Standard Statements

- R01 (must): T3 and higher use cases that affect customers must be tested for disparate impact across protected classes before release and on a defined cadence.
- R02 (must): Fairness metrics and mitigations must be documented.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Fair lending is a board-level risk; this standard supports ECOA obligations for AI-assisted decisions.

Teams encounter this standard when a customer-affecting AI system is released or retrained.

This standard exists to operationalize the following architectural principles:

- AIP-04 — Make AI risk explicit and measurable
- AIP-05 — Design AI to be explainable and contestable

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

## 3. Applicability

Applies to customer-affecting AI use cases from risk tier T3.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each T3 and higher customer-affecting use case has a fairness assessment with metrics and mitigations

### Required metadata fields

- `ai_use_cases.fairness_assessment_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ECOA-REGB** (US) -- 12 CFR 1002.9 (Notifications, including adverse action) -- Creditors must notify applicants of action taken and give specific principal reasons for adverse action.
- **NISTAIRMF-MEASURE** (NIST) -- MEASURE function -- Analyzes, assesses, benchmarks and monitors AI risk with quantitative and qualitative methods, including test, evaluation, verification and validation.
- **ISO42001-2023-6.1** (ISO) -- Clause 6.1 (Actions to address risks and opportunities) -- Requires an AI management system to assess and treat AI risks and to assess the impact of AI systems.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |
| **AIP-05** | AI Accountability & Trust | Design AI to be explainable and contestable |

#### 5.2.2 Related Standard

- AI-10 — Customer-affecting AI decisions must be explainable and contestable
- AI-11 — Consequential AI models must be validated under model risk management

#### 5.2.3 Satisfied by Patterns

- PAT-017 — Model Lifecycle and Decision Explainability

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
| Release Owner | EA |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
