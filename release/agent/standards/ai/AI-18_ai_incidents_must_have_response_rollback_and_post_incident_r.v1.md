---
standard_id: AI-18
title: "AI incidents must have response, rollback, and post-incident review"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, AIP-03]
related_standards: [AI-12, AI-14, OPS-03, OPS-10]
reference_ids: [NISTAIRMF-MANAGE, ISO42001-2023-9]
required_fields: [ai_use_cases.incident_runbook_ref]
evidence_types: [ReferenceId]
verification_summary: "Each AI system has an incident runbook with rollback or kill-switch, and high-impact incidents are reviewed"
---
# AI-18 - AI incidents must have response, rollback, and post-incident review
## 1. Standard Statements

- R01 (must): Each AI system must have a defined incident response, including rollback or a kill switch.
- R02 (must): High-impact AI incidents must receive a post-incident review whose findings feed back into standards and patterns.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. This standard extends incident readiness (OPS-03) and post-incident review (OPS-10) to AI failure modes: harmful hallucination, leakage, bias and runaway cost.

Teams encounter this standard when an AI system goes to production, or an AI incident occurs.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- AIP-03 — Keep a human accountable in proportion to risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

## 3. Applicability

Applies to AI systems from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI system has an incident runbook with rollback or kill-switch, and high-impact incidents are reviewed

### Required metadata fields

- `ai_use_cases.incident_runbook_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-MANAGE** (NIST) -- MANAGE function -- Prioritizes and acts on mapped and measured AI risks, including response, recovery and ongoing monitoring.
- **ISO42001-2023-9** (ISO) -- Clause 9 (Performance evaluation) -- Requires monitoring, measurement, analysis, evaluation, internal audit and management review of the AI management system.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **AIP-03** | AI Accountability & Trust | Keep a human accountable in proportion to risk |

#### 5.2.2 Related Standard

- AI-12 — AI systems must be observable and auditable
- AI-14 — Agentic AI must operate within least-privilege, bounded, and auditable limits
- OPS-03 — Critical systems must have incident response readiness
- OPS-10 — Post-incident reviews should be performed for high-impact incidents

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
