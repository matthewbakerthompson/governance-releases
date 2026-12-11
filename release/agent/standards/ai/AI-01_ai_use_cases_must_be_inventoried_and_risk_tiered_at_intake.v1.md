---
standard_id: AI-01
title: "AI use cases must be inventoried and risk-tiered at intake"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-01, AIP-04, BSA-01, SRD-03]
related_standards: [AI-02, AI-03, AI-11, GOV-07, GOV-09, GOV-11]
reference_ids: [NISTAIRMF-MAP, ISO42001-2023-6.1, EUAIACT-RISK, NISTAIRMF-GOVERN]
required_fields: [ai_use_cases.use_case_id, ai_use_cases.risk_tier, ai_use_cases.owner_org_id]
evidence_types: [ReferenceId]
verification_summary: "Every AI use case has an inventory record with an assigned risk tier and owner"
---
# AI-01 - AI use cases must be inventoried and risk-tiered at intake
## 1. Standard Statements

- R01 (must): Every AI use case (including third-party and embedded-vendor AI features) must be registered in the AI use-case inventory before it reaches production.
- R02 (must): Each use case must be assigned a risk tier (T1 Minimal / T2 Limited / T3 High / T4 Prohibited) using the enterprise risk-tiering criteria, and the tier must be reviewed when scope or data changes.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Risk tiering is the front door that determines which controls apply: the AI analogue of the standards-evaluation packaging used for architecture change (GOV-09) and of the approved-pattern preference in GOV-07.

Teams encounter this standard when a new AI use case is proposed, an existing use case materially changes, or a vendor introduces an AI feature into a system the enterprise operates.

This standard exists to operationalize the following architectural principles:

- AIP-01 — AI must serve a defined business outcome
- AIP-04 — Make AI risk explicit and measurable
- BSA-01 — Architecture decisions should support business outcomes
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-021 — Governed AI Use-Case Intake

### 2.2 Practical Examples

**Compliant Example:** A team proposing a servicing-policy assistant registers a use-case record (owner, purpose, data sources, expected model), and it is tiered T2. The record drives the required controls (retrieval over governed sources, groundedness evaluation, PII guardrails). When the team later wants it to take account actions, the tier is re-evaluated to T3 and further controls apply.

**Non-Compliant Example:** A team ships a collections-prioritization model directly to production with no inventory record. Model risk and compliance are unaware. When an examiner asks for the AI model inventory, the model is missing and its fair-lending exposure was never assessed. The use case must be halted pending tiering and review.

## 3. Applicability

Applies to all AI/ML use cases that reach a non-production pilot or production, including embedded vendor AI. It applies when a use case is proposed, when its scope, data or decisions change, or when a vendor enables an AI feature.

### 3.1 Exceptions and Considerations

Exception requests follow the ARB waiver process: justification, residual-risk assessment and remediation plan. Waivers are time-boxed with a target compliance date and recorded in the exception register (GOV-11).

## 4. Verification & Evidence

Every AI use case has an inventory record with an assigned risk tier and owner

### Required metadata fields

- `ai_use_cases.use_case_id`
- `ai_use_cases.risk_tier`
- `ai_use_cases.owner_org_id`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NISTAIRMF-MAP** (NIST) -- MAP function -- Establishes the context of an AI system and categorizes its risks; supports use-case framing, intended use and risk tiering.
- **ISO42001-2023-6.1** (ISO) -- Clause 6.1 (Actions to address risks and opportunities) -- Requires an AI management system to assess and treat AI risks and to assess the impact of AI systems.
- **EUAIACT-RISK** (EU) -- Article 6 and Annex III (Classification of high-risk AI systems) -- Classifies AI systems by risk; Annex III lists high-risk uses, including creditworthiness evaluation of natural persons.
- **NISTAIRMF-GOVERN** (NIST) -- GOVERN function -- Cultivates a culture of AI risk management: policies, accountability structures, roles and oversight for AI risk across the lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-01** | AI Accountability & Trust | AI must serve a defined business outcome |
| **AIP-04** | AI Accountability & Trust | Make AI risk explicit and measurable |
| **BSA-01** | Business & Strategy Alignment | Architecture decisions should support business outcomes |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- AI-02 — AI use cases must have a defined owner and accountable human oversight
- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-11 — Consequential AI models must be validated under model risk management
- GOV-07 — Eligible work should prefer approved patterns
- GOV-09 — Standards evaluation should be packaged by change type
- GOV-11 — Exceptions must be recorded in a centralized register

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
