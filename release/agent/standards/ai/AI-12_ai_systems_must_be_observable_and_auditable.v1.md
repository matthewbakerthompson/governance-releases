---
standard_id: AI-12
title: "AI systems must be observable and auditable"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-04, SRO-03]
related_standards: [AI-05, AI-11, AI-18, OPS-02, GOV-04]
reference_ids: [NISTAIRMF-MANAGE, OWASPLLM-2025]
required_fields: [ai_use_cases.telemetry_ref]
evidence_types: [ReferenceId]
verification_summary: "Each AI system has telemetry and a retention period sufficient for audit, and a live quality and cost view"
---
# AI-12 - AI systems must be observable and auditable
## 1. Standard Statements

- R01 (must): Prompts, responses, tokens, tool calls, model version, decisions and guardrail events must be logged, with retention sufficient for audit and lineage inquiries.
- R02 (must): Each AI system must have a live view of its quality and cost.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. This standard extends monitoring (OPS-02) and evidence retention (GOV-04) to AI, and is what incident response and model risk monitoring depend on.

Teams encounter this standard when an AI system is introduced or its telemetry or retention changes.

This standard exists to operationalize the following architectural principles:

- AIP-04 — Make AI risk explicit and measurable
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails

## 3. Applicability

Applies to all AI systems from risk tier T1.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each AI system has telemetry and a retention period sufficient for audit, and a live quality and cost view

### Required metadata fields

- `ai_use_cases.telemetry_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-MANAGE** (NIST) -- MANAGE function -- Prioritizes and acts on mapped and measured AI risks, including response, recovery and ongoing monitoring.
- **OWASPLLM-2025** (OWASP) -- Top 10 for LLM Applications (2025) -- Threat taxonomy for LLM applications: prompt injection, sensitive information disclosure, supply chain, data and model poisoning, improper output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation, unbounded consumption.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- AI-05 — AI systems must be evaluated before release and monitored in production
- AI-11 — Consequential AI models must be validated under model risk management
- AI-18 — AI incidents must have response, rollback, and post-incident review
- OPS-02 — Critical systems must have monitoring alerting and log retention
- GOV-04 — Governance evidence must be retained for auditability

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
