---
standard_id: AI-08
title: "Regulated and sensitive data must be protected across the AI lifecycle"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-03]
related_standards: [AI-03, AI-07, DATA-02, DATA-07, SEC-06, SEC-11]
reference_ids: [GLBA-SAFEGUARDS, PCIDSS4-R3, OWASPLLM-LLM02]
required_fields: [ai_data_uses.protection_controls]
evidence_types: [ReferenceId]
verification_summary: "Each AI data use documents the protection controls applied to regulated and sensitive data"
---
# AI-08 - Regulated and sensitive data must be protected across the AI lifecycle
## 1. Standard Statements

- R01 (must): Personal, regulated and card data must be minimized, masked or tokenized before use in prompts, training or retrieval.
- R02 (must): Leakage prevention must apply to prompt and response paths, and non-production AI work must use masked or synthetic data.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. This standard extends DATA-02, DATA-07, SEC-06 and SEC-11 to the AI data path, and controls sensitive information disclosure (OWASP LLM02).

Teams encounter this standard when regulated or sensitive data is proposed for an AI use case.

This standard exists to operationalize the following architectural principles:

- DEA-03 — Align data design with sensitivity and risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails
- PAT-022 — Governed Retrieval for Generative AI

## 3. Applicability

Applies to all AI use cases from risk tier T1.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI data use documents the protection controls applied to regulated and sensitive data

### Required metadata fields

- `ai_data_uses.protection_controls`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **GLBA-SAFEGUARDS** (US) -- Standards for Safeguarding Customer Information (16 CFR Part 314) -- Requires an information security program that protects customer nonpublic personal information.
- **PCIDSS4-R3** (PCI) -- Requirement 3 (Protect stored account data) -- Limits storage of account data and requires stored account data to be rendered unreadable and protected.
- **OWASPLLM-LLM02** (OWASP) -- LLM02 Sensitive Information Disclosure -- Exposure of personal, confidential or proprietary data through model inputs, outputs or training.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |

#### 5.2.2 Related Standard

- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-07 — AI systems must enforce input and output safety controls
- DATA-02 — Data must be classified and handled appropriately
- DATA-07 — Data access must be controlled and appropriate
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-11 — Regulated data should not be used in non-production without controls

#### 5.2.3 Satisfied by Patterns

- PAT-020 — AI Gateway with Guardrails
- PAT-022 — Governed Retrieval for Generative AI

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
