---
standard_id: AI-16
title: "Prompts, context, and model configurations must be versioned and change-controlled"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Application Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-07]
related_standards: [AI-05, AI-11, INT-07]
reference_ids: [SR26-2, COBIT2019-BAI06]
required_fields: [ai_use_cases.config_repo_ref]
evidence_types: [ReferenceId]
verification_summary: "Each AI system's prompts and configuration are held in version control with evaluated changes"
---
# AI-16 - Prompts, context, and model configurations must be versioned and change-controlled
## 1. Standard Statements

- R01 (must): System prompts, retrieval configuration, tool definitions and model version pins must be held in version control and change-controlled.
- R02 (must): Changes to them must be evaluated before promotion.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Prompts change behaviour like code (AIP-07). This parallels interface change discipline (INT-07) and model change control.

Teams encounter this standard when a prompt, retrieval setting, tool definition or model version is changed.

This standard exists to operationalize the following architectural principles:

- AIP-07 — Treat prompts, context and model configuration as versioned assets

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails

## 3. Applicability

Applies to AI systems from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI system's prompts and configuration are held in version control with evaluated changes

### Required metadata fields

- `ai_use_cases.config_repo_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **SR26-2** (FRB) -- Model risk management: development, implementation, use, validation, governance -- Supervisory guidance on model risk management, organized by materiality: model development and use, validation including ongoing monitoring, governance and third-party models.
- **COBIT2019-BAI06** (COBIT) -- BAI06 Managed IT Changes -- Manages all IT changes in a controlled manner to minimize disruption; supports change enablement, versioning, and release governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-07** | AI Accountability & Trust | Treat prompts, context and model configuration as versioned assets |

#### 5.2.2 Related Standard

- AI-05 — AI systems must be evaluated before release and monitored in production
- AI-11 — Consequential AI models must be validated under model risk management
- INT-07 — Interface changes must be versioned and communicated

#### 5.2.3 Satisfied by Patterns

- PAT-020 — AI Gateway with Guardrails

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
