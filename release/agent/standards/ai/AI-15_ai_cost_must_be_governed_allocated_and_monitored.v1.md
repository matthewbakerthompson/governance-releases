---
standard_id: AI-15
title: "AI cost must be governed, allocated, and monitored"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-04]
related_standards: [AI-04, AI-14, PLAT-09]
reference_ids: [OWASPLLM-LLM10, FINOPS-ALLOCATION]
required_fields: [ai_use_cases.budget]
evidence_types: [ReferenceId]
verification_summary: "Each AI use case has an enforced budget and a cost-allocation tag"
---
# AI-15 - AI cost must be governed, allocated, and monitored
## 1. Standard Statements

- R01 (must): Token and compute budgets must be enforced per use case at the AI gateway, with alerts before a budget is exceeded.
- R02 (must): AI cost must be allocated to the consuming teams and attributed against the value the use case delivers.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. This is AI financial operations: it extends cost-allocation tagging (PLAT-09) and controls unbounded consumption (OWASP LLM10).

Teams encounter this standard when an AI use case is approved for production, or its expected usage changes.

This standard exists to operationalize the following architectural principles:

- AIP-04 — Make AI risk explicit and measurable

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails

## 3. Applicability

Applies to all AI use cases from risk tier T1.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI use case has an enforced budget and a cost-allocation tag

### Required metadata fields

- `ai_use_cases.budget`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **OWASPLLM-LLM10** (OWASP) -- LLM10 Unbounded Consumption -- Uncontrolled inference use leading to denial of service, runaway cost or model extraction.
- **FINOPS-ALLOCATION** (FINOPS) -- Allocation capability -- Assigns cloud and technology cost to the teams and products that consume it, using tags, accounts and shared-cost rules.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |

#### 5.2.2 Related Standard

- AI-04 — Model selection and build, buy, or fine-tune decisions must be documented and justified
- AI-14 — Agentic AI must operate within least-privilege, bounded, and auditable limits
- PLAT-09 — Systems should support cost allocation through tagging and ownership metadata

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
