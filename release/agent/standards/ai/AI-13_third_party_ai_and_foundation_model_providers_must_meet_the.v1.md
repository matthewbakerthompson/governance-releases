---
standard_id: AI-13
title: "Third-party AI and foundation-model providers must meet the enterprise control profile"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01]
related_standards: [AI-01, VEND-02, VEND-04, VEND-05, VEND-11, INT-14]
reference_ids: [OWASPLLM-LLM03, ISO42001-2023-6.1, NISTCSF2-GV.SC]
required_fields: [ai_use_cases.vendor_control_profile]
evidence_types: [ReferenceId]
verification_summary: "Each third-party AI provider used has a risk tier and an evidenced control profile"
---
# AI-13 - Third-party AI and foundation-model providers must meet the enterprise control profile
## 1. Standard Statements

- R01 (must): AI and model providers must be risk-tiered and must meet the enterprise control profile: data-use terms, no training on the enterprise's data without agreement, subprocessor disclosure, residency, intellectual-property indemnity and an exit path.
- R02 (must): AI features embedded in vendor products must be recorded in the AI use-case inventory.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. This standard extends the vendor standards (VEND-02, VEND-04, VEND-05, VEND-11) and the SaaS control profile (INT-14, SEC-14) to AI providers, and controls supply-chain risk (OWASP LLM03).

Teams encounter this standard when a third-party model or AI provider is selected, or a vendor enables an AI feature.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-021 — Governed AI Use-Case Intake

## 3. Applicability

Applies to all third-party AI from risk tier T1.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each third-party AI provider used has a risk tier and an evidenced control profile

### Required metadata fields

- `ai_use_cases.vendor_control_profile`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **OWASPLLM-LLM03** (OWASP) -- LLM03 Supply Chain -- Risks from third-party models, datasets, platforms and components used to build and run LLM applications.
- **ISO42001-2023-6.1** (ISO) -- Clause 6.1 (Actions to address risks and opportunities) -- Requires an AI management system to assess and treat AI risks and to assess the impact of AI systems.
- **NISTCSF2-GV.SC** (NIST) -- GV.SC — Supply Chain Risk Management -- Manages supply chain risks through establishing processes with external parties; supports vendor identification, agreements, and third-party tracking.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- AI-01 — AI use cases must be inventoried and risk-tiered at intake
- VEND-02 — Supplier agreements must include security requirements
- VEND-04 — ICT supply chain risk should be managed for critical vendors
- VEND-05 — Exit plans must exist for critical external dependencies
- VEND-11 — Subprocessors and downstream dependencies should be disclosed for critical vendors
- INT-14 — SaaS integrations must follow the enterprise control profile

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
