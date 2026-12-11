---
standard_id: AI-11
title: "Consequential AI models must be validated under model risk management"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-04, SRD-03, BSA-03]
related_standards: [AI-05, AI-10, AI-12, AI-17, GOV-04]
reference_ids: [SR26-2, NISTAIRMF-MEASURE, ISO42001-2023-9]
required_fields: [ai_use_cases.mrm_tier, ai_use_cases.validation_status]
evidence_types: [ReferenceId, Link]
verification_summary: "T3 and higher AI models have a model-inventory entry and independent validation proportionate to materiality"
---
# AI-11 - Consequential AI models must be validated under model risk management
## 1. Standard Statements

- R01 (must): AI/ML systems that meet the definition of a model and are used in consequential decisions must be entered into the enterprise model inventory and validated under the model risk management program (SR 26-2), proportionate to their materiality.
- R02 (must): Validation must address conceptual soundness, ongoing monitoring and outcomes analysis, and must be performed with effective challenge, independent of development.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. In a regulated financial institution AI models are models, and supervisors already expect a model risk management program (SR 26-2, which superseded SR 11-7 in April 2026). Rather than build a parallel AI process, this standard makes AI legible to the existing model risk function, which examiners already trust.

Teams encounter this standard when an AI model is built, bought or materially changed for use in a consequential decision.

This standard exists to operationalize the following architectural principles:

- AIP-04 — Make AI risk explicit and measurable
- SRD-03 — Make risk explicit and understandable
- BSA-03 — Make trade-offs explicit

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** A collections-prioritization model is inventoried, documented (data, assumptions, limitations), independently validated for conceptual soundness, back-tested and monitored on a defined cadence, with an owner and a validator who did not build it.

**Non-Compliant Example:** A team treats an ML model as just software, skips validation and deploys it into a customer-affecting process. There is no effective challenge, no outcomes analysis and no monitoring: precisely the model risk the supervisory guidance exists to prevent.

## 3. Applicability

Applies to T3 and higher AI/ML models used in consequential decisions. Lower tiers document why model risk management does not apply.

### 3.1 Exceptions and Considerations

Materiality-based proportionality is expected, not a waiver of validation. Deviations require model-risk sign-off recorded in the exception register.

## 4. Verification & Evidence

T3 and higher AI models have a model-inventory entry and independent validation proportionate to materiality

### Required metadata fields

- `ai_use_cases.mrm_tier`
- `ai_use_cases.validation_status`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **SR26-2** (FRB) -- Model risk management: development, implementation, use, validation, governance -- Supervisory guidance on model risk management, organized by materiality: model development and use, validation including ongoing monitoring, governance and third-party models.
- **NISTAIRMF-MEASURE** (NIST) -- MEASURE function -- Analyzes, assesses, benchmarks and monitors AI risk with quantitative and qualitative methods, including test, evaluation, verification and validation.
- **ISO42001-2023-9** (ISO) -- Clause 9 (Performance evaluation) -- Requires monitoring, measurement, analysis, evaluation, internal audit and management review of the AI management system.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |

#### 5.2.2 Related Standard

- AI-05 — AI systems must be evaluated before release and monitored in production
- AI-10 — Customer-affecting AI decisions must be explainable and contestable
- AI-12 — AI systems must be observable and auditable
- AI-17 — Fairness and bias must be assessed for consequential use cases
- GOV-04 — Governance evidence must be retained for auditability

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
