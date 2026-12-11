---
standard_id: AI-14
title: "Agentic AI must operate within least-privilege, bounded, and auditable limits"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-02, AIP-03, AIP-06]
related_standards: [SEC-02, AI-07, AI-12, AI-15]
reference_ids: [OWASPLLM-LLM06, OWASPLLM-LLM10, NISTAIRMF-MANAGE, NISTCSF2-PR.AA]
required_fields: [ai_use_cases.agent_tools, ai_use_cases.autonomy_level, ai_use_cases.human_checkpoints]
evidence_types: [ReferenceId, Attestation]
verification_summary: "Agentic use cases declare tool scope, autonomy level, human checkpoints, and budgets"
---
# AI-14 - Agentic AI must operate within least-privilege, bounded, and auditable limits
## 1. Standard Statements

- R01 (must): AI agents must be granted the minimum set of tools and permissions required; every tool invocation must be authorized, logged, rate-limited and traceable.
- R02 (must): Agents must have explicit stopping conditions, token and action budgets, and human checkpoints before any irreversible or customer-affecting action, and the full plan and tool-call trace must be retained.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Agents are where value and risk both spike (OWASP LLM06 Excessive Agency, LLM10 Unbounded Consumption). This standard applies the enterprise's least-privilege discipline (SEC-02) and reversibility thinking to probabilistic actors.

Teams encounter this standard when an AI system is given tools, or the ability to take actions, or its autonomy is increased.

This standard exists to operationalize the following architectural principles:

- SRD-02 — Design with least privilege and clear access boundaries
- AIP-03 — Keep a human accountable in proportion to risk
- AIP-06 — Reuse one governed path for AI

Teams can accelerate compliance by adopting approved patterns:

- PAT-020 — AI Gateway with Guardrails

### 2.2 Practical Examples

**Compliant Example:** A servicing agent can read account status and draft a response but cannot issue credits without a human approving the action; tool calls are authorized independently of model output, budgeted and fully traced.

**Non-Compliant Example:** An agent is given broad write access to be helpful, loops without a stopping condition and takes an irreversible action on a customer account with no checkpoint: an excessive-agency and unbounded-consumption failure.

## 3. Applicability

Applies to any AI use case where the model can invoke tools or take actions.

### 3.1 Exceptions and Considerations

No waiver may remove human checkpoints on irreversible customer-affecting actions for T3 and higher. Autonomy increases only with demonstrated evaluation evidence.

## 4. Verification & Evidence

Agentic use cases declare tool scope, autonomy level, human checkpoints, and budgets

### Required metadata fields

- `ai_use_cases.agent_tools`
- `ai_use_cases.autonomy_level`
- `ai_use_cases.human_checkpoints`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **OWASPLLM-LLM06** (OWASP) -- LLM06 Excessive Agency -- Damaging actions taken because an LLM system was given excessive functionality, permissions or autonomy.
- **OWASPLLM-LLM10** (OWASP) -- LLM10 Unbounded Consumption -- Uncontrolled inference use leading to denial of service, runaway cost or model extraction.
- **NISTAIRMF-MANAGE** (NIST) -- MANAGE function -- Prioritizes and acts on mapped and measured AI risks, including response, recovery and ongoing monitoring.
- **NISTCSF2-PR.AA** (NIST) -- PR.AA — Identity Management, Authentication, and Access Control -- Manages identities and credentials; authenticates and controls access based on assessed risk; supports identity, least privilege, MFA, and data access standards.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **AIP-03** | AI Accountability & Trust | Keep a human accountable in proportion to risk |
| **AIP-06** | AI Accountability & Trust | Reuse one governed path for AI |

#### 5.2.2 Related Standard

- SEC-02 — Least privilege must be enforced for privileged access
- AI-07 — AI systems must enforce input and output safety controls
- AI-12 — AI systems must be observable and auditable
- AI-15 — AI cost must be governed, allocated, and monitored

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
