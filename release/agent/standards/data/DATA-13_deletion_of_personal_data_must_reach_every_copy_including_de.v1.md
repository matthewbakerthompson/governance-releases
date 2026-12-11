---
standard_id: DATA-13
title: "Deletion of personal data must reach every copy, including derived stores"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 2"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: DG
policy_ids: [POL-ARCH-GOV, POL-PRIVACY]
derived_principles: [DEA-04, DEA-02]
related_standards: [DATA-04, DATA-08, DATA-10, DATA-12, AI-03, AI-08]
reference_ids: [GDPR-ART17, CCPA-1798.105, NIST800-53r5-SI-12, DMBOK2-DS]
required_fields: [systems.personal_data_copies, systems.deletion_procedure_ref]
evidence_types: [Link, Attestation]
verification_summary: "Systems holding personal data record where copies are made, and deletion is evidenced across all of them"
---
# DATA-13 - Deletion of personal data must reach every copy, including derived stores
## 1. Standard Statements

- R01 (must): A deletion request or retention trigger for personal data must be carried out across every store that holds a copy, including replicas, analytical copies, search and vector indexes, caches and logs, within the defined period.
- R02 (must): Systems that hold personal data must record where copies of it are made, so deletion can be completed and evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture standards establish expectations for how data is owned, classified, moved and used. Deletion that stops at the system of record leaves personal data in every copy made since, including the embeddings and indexes AI systems build.

Teams encounter this standard when personal data is copied to a new store, or a deletion or retention process is designed or changed.

This standard exists to operationalize the following architectural principles:

- DEA-04 — Design for responsible data use over time
- DEA-02 — Ensure data is understandable, discoverable, and traceable

Teams can accelerate compliance by adopting approved patterns:

- PAT-022 — Governed Retrieval for Generative AI
- PAT-024 — Personal Data Lifecycle

## 3. Applicability

Applies to systems and derived stores that hold personal data, including analytical, search and AI stores.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Systems holding personal data record where copies are made, and deletion is evidenced across all of them

### Required metadata fields

- `systems.personal_data_copies`
- `systems.deletion_procedure_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **GDPR-ART17** (EU) -- Article 17 (Right to erasure) -- A data subject may obtain erasure of personal data without undue delay where one of the stated grounds applies.
- **CCPA-1798.105** (US) -- Cal. Civ. Code 1798.105 (Consumer's right to delete) -- A consumer may request deletion of personal information a business collected from them; the business must direct its service providers to delete it too.
- **NIST800-53r5-SI-12** (NIST) -- SI-12 Information Management and Retention -- Manages and retains information within systems and their output in line with law, policy and operational requirements.
- **DMBOK2-DS** (DAMA) -- Ch. 7 — Data Security -- Defines practices for ensuring data privacy and confidentiality, controlling access, and preventing unauthorized disclosure; supports classification, access control, and retention.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |

#### 5.2.2 Related Standard

- DATA-04 — Data movement must be intentional and documented
- DATA-08 — Data retention and disposal must be managed
- DATA-10 — Data lineage and traceability must be supported where required
- DATA-12 — Personal data processing must have a documented purpose and privacy impact assessment
- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-08 — Regulated and sensitive data must be protected across the AI lifecycle

#### 5.2.3 Satisfied by Patterns

- PAT-022 — Governed Retrieval for Generative AI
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
