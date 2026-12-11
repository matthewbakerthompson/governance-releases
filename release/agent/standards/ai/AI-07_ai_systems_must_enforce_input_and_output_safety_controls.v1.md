---
standard_id: AI-07
title: "AI systems must enforce input and output safety controls"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Draft
version: v0.1
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01, SRD-02, AIP-06]
related_standards: [SEC-05, SEC-06, INT-13, SEC-14, AI-08, AI-14]
reference_ids: [OWASPLLM-2025, MITREATLAS, NISTCSF2-PR.DS, NISTAIRMF-MANAGE]
required_fields: [ai_use_cases.guardrail_profile]
evidence_types: [ReferenceId, Attestation]
verification_summary: "Input and output guardrails are configured and evidenced for the use case's risk tier"
---
# AI-07 - AI systems must enforce input and output safety controls
## 1. Standard Statements

- R01 (must): AI systems must apply input guardrails (prompt-injection and jailbreak detection, PII detection) and output guardrails (groundedness checks, content safety, PII redaction, output validation) appropriate to their risk tier, enforced at a controlled point (the AI gateway).
- R02 (must): Model output must be treated as untrusted and validated before it is used by downstream systems or triggers actions.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Probabilistic systems introduce attack surfaces classic applications do not have. This standard adopts the OWASP Top 10 for LLM Applications as the control checklist and requires enforcement at the gateway so controls are consistent rather than per team, reusing the trust-boundary thinking of INT-13 and SEC-14.

Teams encounter this standard when an AI system is introduced or changed, or a new request or response path to a model is opened.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- SRD-02 — Design with least privilege and clear access boundaries
- AIP-06 — Reuse one governed path for AI

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails

### 2.2 Practical Examples

**Compliant Example:** All model traffic routes through the AI gateway, which applies prompt-injection shields, PII detection, groundedness scoring and content safety; tool calls are authorized server-side regardless of model output. A jailbreak attempt is caught and logged.

**Non-Compliant Example:** A team calls a model API directly from application code with no guardrails. A prompt-injection payload in a customer document causes the model to exfiltrate context. There is no shield, no log and no gateway: a direct OWASP LLM01 and LLM02 exposure.

## 3. Applicability

Applies to all AI systems at every request and response boundary; guardrail strength scales with risk tier.

### 3.1 Exceptions and Considerations

Exceptions via ARB waiver; T3 and higher systems may not waive input and output safety controls. Guardrail gaps require compensating controls and a remediation date.

## 4. Verification & Evidence

Input and output guardrails are configured and evidenced for the use case's risk tier

### Required metadata fields

- `ai_use_cases.guardrail_profile`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **OWASPLLM-2025** (OWASP) -- Top 10 for LLM Applications (2025) -- Threat taxonomy for LLM applications: prompt injection, sensitive information disclosure, supply chain, data and model poisoning, improper output handling, excessive agency, system prompt leakage, vector and embedding weaknesses, misinformation, unbounded consumption.
- **MITREATLAS** (MITRE) -- ATLAS matrix of adversary tactics and techniques -- Knowledge base of adversary tactics and techniques against AI-enabled systems, drawn from real-world observations and demonstrations.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.
- **NISTAIRMF-MANAGE** (NIST) -- MANAGE function -- Prioritizes and acts on mapped and measured AI risks, including response, recovery and ongoing monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **AIP-06** | AI Accountability & Trust | Reuse one governed path for AI |

#### 5.2.2 Related Standard

- SEC-05 — Threat modeling or risk assessment must be performed for high-impact changes
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- INT-13 — External SaaS integrations must enforce trust boundary controls
- SEC-14 — Third-party SaaS access must use enterprise federation
- AI-08 — Regulated and sensitive data must be protected across the AI lifecycle
- AI-14 — Agentic AI must operate within least-privilege, bounded, and auditable limits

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
| Release Owner | InfoSec |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
