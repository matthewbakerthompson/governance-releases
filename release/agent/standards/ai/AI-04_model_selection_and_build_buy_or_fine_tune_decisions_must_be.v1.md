---
standard_id: AI-04
title: "Model selection and build, buy, or fine-tune decisions must be documented and justified"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-02, BSA-03]
related_standards: [AI-15, VEND-05]
reference_ids: [NISTAIRMF-MAP, COBIT2019-BAI03]
required_fields: [ai_use_cases.model_selection_record]
evidence_types: [ReferenceId]
verification_summary: "Each AI use case records its model choice and the justification against the stated criteria"
---
# AI-04 - Model selection and build, buy, or fine-tune decisions must be documented and justified
## 1. Standard Statements

- R01 (must): The choice of model, and of building, buying or fine-tuning, must be documented against capability, cost, latency, data residency, explainability need, operational maturity and risk tier.
- R02 (must): Where several options pass the use case's evaluation set, the least costly option must be preferred unless the record justifies another.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Documenting the choice prevents fine-tune-first and frontier-by-default waste, and extends reuse (SRC-02) and explicit trade-offs (BSA-03) to model selection.

Teams encounter this standard when a model is chosen for a new use case, or an existing use case changes model or approach.

This standard exists to operationalize the following architectural principles:

- SRC-02 — Reuse before building new capabilities
- BSA-03 — Make trade-offs explicit

Teams can accelerate compliance by adopting approved patterns:

- PAT-021 — Governed AI Use-Case Intake

## 3. Applicability

Applies to AI use cases from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI use case records its model choice and the justification against the stated criteria

### Required metadata fields

- `ai_use_cases.model_selection_record`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-MAP** (NIST) -- MAP function -- Establishes the context of an AI system and categorizes its risks; supports use-case framing, intended use and risk tiering.
- **COBIT2019-BAI03** (COBIT) -- BAI03 Managed Solutions Identification and Build -- Manages solution design, development, and testing aligned with requirements and architecture; supports separation of concerns, error handling, and security testing.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-02** | Simplicity, Reuse & Consistency | Reuse before building new capabilities |
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |

#### 5.2.2 Related Standard

- AI-15 — AI cost must be governed, allocated, and monitored
- VEND-05 — Exit plans must exist for critical external dependencies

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
