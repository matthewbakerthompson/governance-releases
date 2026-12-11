---
standard_id: AI-19
title: "AI systems must maintain model or system cards and intended-use documentation"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Application Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-02]
related_standards: [AI-01, AI-11, OPS-12, GOV-08]
reference_ids: [ISO42001-2023-9, NISTAIRMF-MAP]
required_fields: [ai_use_cases.model_card_ref]
evidence_types: [ReferenceId]
verification_summary: "Each AI system has a current model or system card in the AI registry"
---
# AI-19 - AI systems must maintain model or system cards and intended-use documentation
## 1. Standard Statements

- R01 (must): Each AI system must maintain a model or system card stating intended use, data, limitations, evaluation results, owners and guardrails.
- R02 (must): The card must be kept current and discoverable in the AI registry.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Cards give discoverability and accountability, as OPS-12 and GOV-08 do for services and decisions, and support the technical documentation regulators expect.

Teams encounter this standard when an AI system is released or materially changed.

This standard exists to operationalize the following architectural principles:

- DEA-02 — Ensure data is understandable, discoverable, and traceable

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

## 3. Applicability

Applies to AI systems from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI system has a current model or system card in the AI registry

### Required metadata fields

- `ai_use_cases.model_card_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO42001-2023-9** (ISO) -- Clause 9 (Performance evaluation) -- Requires monitoring, measurement, analysis, evaluation, internal audit and management review of the AI management system.
- **NISTAIRMF-MAP** (NIST) -- MAP function -- Establishes the context of an AI system and categorizes its risks; supports use-case framing, intended use and risk tiering.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |

#### 5.2.2 Related Standard

- AI-01 — AI use cases must be inventoried and risk-tiered at intake
- AI-11 — Consequential AI models must be validated under model risk management
- OPS-12 — Operational documentation should be discoverable for critical services
- GOV-08 — Significant decisions should be recorded and discoverable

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
