---
standard_id: AI-06
title: "Generative outputs must be grounded and hallucination risk controlled"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-02]
related_standards: [AI-03, AI-05]
reference_ids: [NISTAI600-1, OWASPLLM-LLM09]
required_fields: [ai_use_cases.grounding_method]
evidence_types: [ReferenceId]
verification_summary: "T2 and higher generative use cases record their grounding method and a groundedness measure"
---
# AI-06 - Generative outputs must be grounded and hallucination risk controlled
## 1. Standard Statements

- R01 (must): Generative outputs in T2 and higher use cases must be grounded in authoritative sources, with citation and groundedness scoring.
- R02 (must): Where accuracy is material, confidence thresholds and human review must apply before output is relied on.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Grounding beats cleverness (AIP-02): it is the primary control for misinformation (OWASP LLM09) and confabulation.

Teams encounter this standard when a generative AI capability is designed or its sources change.

This standard exists to operationalize the following architectural principles:

- AIP-02 — Ground AI in governed enterprise data

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails
- PAT-022 — Governed Retrieval for Generative AI

## 3. Applicability

Applies to generative AI use cases from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

T2 and higher generative use cases record their grounding method and a groundedness measure

### Required metadata fields

- `ai_use_cases.grounding_method`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAI600-1** (NIST) -- Generative AI Profile -- Companion profile to the AI RMF describing risks unique to or worsened by generative AI (including confabulation and information integrity) and actions to manage them.
- **OWASPLLM-LLM09** (OWASP) -- LLM09 Misinformation -- False or misleading output presented as credible, including hallucination, and over-reliance on it.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-02** | AI Accountability & Trust | Ground AI in governed enterprise data |

#### 5.2.2 Related Standard

- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-05 — AI systems must be evaluated before release and monitored in production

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
