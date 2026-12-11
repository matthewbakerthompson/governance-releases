---
standard_id: AI-05
title: "AI systems must be evaluated before release and monitored in production"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-04]
related_standards: [AI-06, AI-11, AI-12]
reference_ids: [NISTAIRMF-MEASURE, SR26-2]
required_fields: [ai_use_cases.eval_set_ref, ai_use_cases.monitoring_dashboard_ref]
evidence_types: [ReferenceId]
verification_summary: "Each AI system has a versioned evaluation set gating release and a production monitoring dashboard"
---
# AI-05 - AI systems must be evaluated before release and monitored in production
## 1. Standard Statements

- R01 (must): Release of an AI system must be gated by a versioned offline evaluation set, and T3 and higher systems must be red-teamed before release.
- R02 (must): Production monitoring must track quality, groundedness, drift, latency and cost.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. A hallucination cannot be unit-tested: evaluation is a subsystem. Release gating and production monitoring parallel the ongoing monitoring and outcomes analysis that model risk guidance expects.

Teams encounter this standard when an AI system is released, or its model, prompts or retrieval change.

This standard exists to operationalize the following architectural principles:

- AIP-04 — Make AI risk explicit and measurable

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

## 3. Applicability

Applies to AI systems from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI system has a versioned evaluation set gating release and a production monitoring dashboard

### Required metadata fields

- `ai_use_cases.eval_set_ref`
- `ai_use_cases.monitoring_dashboard_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-MEASURE** (NIST) -- MEASURE function -- Analyzes, assesses, benchmarks and monitors AI risk with quantitative and qualitative methods, including test, evaluation, verification and validation.
- **SR26-2** (FRB) -- Model risk management: development, implementation, use, validation, governance -- Supervisory guidance on model risk management, organized by materiality: model development and use, validation including ongoing monitoring, governance and third-party models.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |

#### 5.2.2 Related Standard

- AI-06 — Generative outputs must be grounded and hallucination risk controlled
- AI-11 — Consequential AI models must be validated under model risk management
- AI-12 — AI systems must be observable and auditable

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
