---
standard_id: DATA-12
title: "Personal data processing must have a documented purpose and privacy impact assessment"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: DG
policy_ids: [POL-ARCH-GOV, POL-PRIVACY]
derived_principles: [DEA-03, DEA-04, SRD-01]
related_standards: [DATA-02, DATA-07, DATA-08, DATA-13, AI-03]
reference_ids: [GDPR-ART35, GDPR-ART25, NIST800-53r5-RA-8, NIST800-53r5-PT-3]
required_fields: [systems.personal_data_purposes, systems.privacy_assessment_ref]
evidence_types: [Link, Attestation]
verification_summary: "Systems processing personal data record their purposes, and high-impact processing has a completed privacy impact assessment"
---
# DATA-12 - Personal data processing must have a documented purpose and privacy impact assessment
## 1. Standard Statements

- R01 (must): Each system that processes personal data must record the purposes for which it processes it, and must not use the data for a purpose that is not recorded.
- R02 (must): A privacy impact assessment must be completed before new or materially changed processing of personal data in a high-impact system goes live.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture standards establish expectations for how data is owned, classified, moved and used. Purpose limitation and assessment before processing are where privacy is designed in rather than reviewed out afterwards.

Teams encounter this standard when a system begins processing personal data, or its processing of personal data materially changes.

This standard exists to operationalize the following architectural principles:

- DEA-03 — Align data design with sensitivity and risk
- DEA-04 — Design for responsible data use over time
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-024 — Personal Data Lifecycle

## 3. Applicability

Applies to systems that process personal data. Which processing is high-impact is set by the privacy function's criteria.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Systems processing personal data record their purposes, and high-impact processing has a completed privacy impact assessment

### Required metadata fields

- `systems.personal_data_purposes`
- `systems.privacy_assessment_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **GDPR-ART35** (EU) -- Article 35 (Data protection impact assessment) -- Processing likely to result in a high risk to individuals requires a prior assessment of its impact on the protection of personal data.
- **GDPR-ART25** (EU) -- Article 25 (Data protection by design and by default) -- Controllers must implement appropriate measures, at design time and by default, to give effect to data-protection principles.
- **NIST800-53r5-RA-8** (NIST) -- RA-8 Privacy Impact Assessments -- Conducts privacy impact assessments before developing or procuring technology that processes personally identifiable information.
- **NIST800-53r5-PT-3** (NIST) -- PT-3 Personally Identifiable Information Processing Purposes -- Identifies and documents the purposes for processing PII and restricts processing to them.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-07 — Data access must be controlled and appropriate
- DATA-08 — Data retention and disposal must be managed
- DATA-13 — Deletion of personal data must reach every copy, including derived stores
- AI-03 — Data used by AI must have documented provenance, rights, and classification

#### 5.2.3 Satisfied by Patterns

- PAT-024 — Personal Data Lifecycle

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
| Release Owner | DG |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | DG |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
