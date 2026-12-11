---
standard_id: AI-20
title: "Users must be informed when interacting with AI, and provenance disclosed where required"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-05]
related_standards: [AI-02, AI-10]
reference_ids: [EUAIACT-ART50, NISTAIRMF-GOVERN]
required_fields: [ai_use_cases.disclosure_method]
evidence_types: [ReferenceId]
verification_summary: "Each user-facing AI system records how users are informed and how provenance is labelled where required"
---
# AI-20 - Users must be informed when interacting with AI, and provenance disclosed where required
## 1. Standard Statements

- R01 (must): Users must be clearly informed when they are interacting with an AI system or with AI-generated content.
- R02 (must): Provenance labelling must be applied where policy or law requires it.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. Transparency sustains trust and meets the transparency obligations of the EU AI Act.

Teams encounter this standard when a user-facing AI capability is introduced.

This standard exists to operationalize the following architectural principles:

- AIP-05 — Design AI to be explainable and contestable

Teams can accelerate compliance by adopting approved patterns:

- PAT-021 — Governed AI Use-Case Intake

## 3. Applicability

Applies to user-facing AI from risk tier T2.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each user-facing AI system records how users are informed and how provenance is labelled where required

### Required metadata fields

- `ai_use_cases.disclosure_method`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **EUAIACT-ART50** (EU) -- Article 50 (Transparency obligations) -- People must be informed when they interact with an AI system, and certain AI-generated or manipulated content must be marked or disclosed.
- **NISTAIRMF-GOVERN** (NIST) -- GOVERN function -- Cultivates a culture of AI risk management: policies, accountability structures, roles and oversight for AI risk across the lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-05** | AI Accountability & Trust | Design AI to be explainable and contestable |

#### 5.2.2 Related Standard

- AI-02 — AI use cases must have a defined owner and accountable human oversight
- AI-10 — Customer-affecting AI decisions must be explainable and contestable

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
