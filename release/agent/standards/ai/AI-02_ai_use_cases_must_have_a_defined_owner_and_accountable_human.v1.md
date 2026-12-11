---
standard_id: AI-02
title: "AI use cases must have a defined owner and accountable human oversight"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-03]
related_standards: [AI-01, AI-09, AI-11]
reference_ids: [NISTAIRMF-GOVERN, SR26-2, EUAIACT-ART14]
required_fields: [ai_use_cases.owner_org_id, ai_use_cases.oversight_model]
evidence_types: [ReferenceId]
verification_summary: "Each AI use case names an accountable owner and a human-oversight model"
---
# AI-02 - AI use cases must have a defined owner and accountable human oversight
## 1. Standard Statements

- R01 (must): Every AI use case must have a named accountable owner and a defined human-oversight model appropriate to its risk tier.
- R02 (must): No AI system may make irreversible, customer-affecting decisions unattended without explicit approval.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Accountability comes first, as it does for data and applications (DATA-01, APP-01): there is always a human answerable for an AI system's behaviour.

Teams encounter this standard when an AI use case is registered, or its owner or oversight arrangement changes.

This standard exists to operationalize the following architectural principles:

- AIP-03 — Keep a human accountable in proportion to risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-021 — Governed AI Use-Case Intake

## 3. Applicability

Applies to all AI use cases from risk tier T1.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI use case names an accountable owner and a human-oversight model

### Required metadata fields

- `ai_use_cases.owner_org_id`
- `ai_use_cases.oversight_model`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-GOVERN** (NIST) -- GOVERN function -- Cultivates a culture of AI risk management: policies, accountability structures, roles and oversight for AI risk across the lifecycle.
- **SR26-2** (FRB) -- Model risk management: development, implementation, use, validation, governance -- Supervisory guidance on model risk management, organized by materiality: model development and use, validation including ongoing monitoring, governance and third-party models.
- **EUAIACT-ART14** (EU) -- Article 14 (Human oversight) -- High-risk AI systems must be designed so that natural persons can effectively oversee them, including understanding, overriding and stopping them.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-03** | AI Accountability & Trust | Keep a human accountable in proportion to risk |

#### 5.2.2 Related Standard

- AI-01 — AI use cases must be inventoried and risk-tiered at intake
- AI-09 — Human oversight must be defined in proportion to risk tier
- AI-11 — Consequential AI models must be validated under model risk management

#### 5.2.3 Satisfied by Patterns

- PAT-021 — Governed AI Use-Case Intake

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
