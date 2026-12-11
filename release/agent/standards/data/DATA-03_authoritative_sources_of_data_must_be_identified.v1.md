---
standard_id: DATA-03
title: "Authoritative sources of data must be identified"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-01, SRC-03]
related_standards: [DATA-01, DATA-04, DATA-05, DATA-06, DATA-10]
reference_ids: [BCBS239-P2, ISO8000-61-2016, COBIT2019-APO14, DMBOK2-DG, DMBOK2-DA, DMBOK2-RDM]
required_fields: [data_assets.source_of_truth]
evidence_types: [ReferenceId]
verification_summary: "Presence check for source_of_truth on key data assets"
---
# DATA-03 - Authoritative sources of data must be identified
## 1. Standard Statements

- R01 (must): Authoritative sources must be recorded in the data catalog for key data elements.
- R02 (must): Overrides by downstream systems must be documented with justification and approved by data owners.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture & Information standards establish expectations for how data assets are governed, classified, and managed across the enterprise.

Teams encounter this standard when new data assets are registered, existing assets undergo significant change, or data governance records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-01 — Treat data as a shared enterprise asset
- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The customer master is designated the authoritative source for customer identifiers. The data catalog records source_of_truth. Downstream systems reference it; a CRM sync documents why it holds a cached copy. A data quality issue is traced to the source for remediation.

**Non-Compliant Example:** Customer data exists in the CRM, billing system, and a data warehouse with no designated source. Each system has different values. A regulatory report requires customer counts; the numbers do not reconcile. No single source can be trusted.

## 3. Applicability

This standard applies to all data assets in the enterprise. It applies when: new data assets are registered; existing assets undergo significant change; or data governance records are updated. Compliance is required for data assets in the catalog.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence check for source_of_truth on key data assets

### Required metadata fields

- `data_assets.source_of_truth`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **BCBS239-P2** (BCBS) -- Principle 2 (Data architecture and IT infrastructure) -- Requires data architecture/IT infrastructure that supports aggregation/reporting in normal and stress conditions; supports authoritative sources, documentation, lineage.
- **ISO8000-61-2016** (ISO) -- ISO 8000-61:2016 -- Defines process reference model for data quality management; supports authoritative sources, duplication management, and quality controls.
- **COBIT2019-APO14** (COBIT) -- APO14 Managed Data -- Manages data assets throughout their lifecycle to ensure quality, integrity, and availability; supports data governance, classification, lineage, and quality standards.
- **DMBOK2-DG** (DAMA) -- Ch. 3 — Data Governance -- Defines data governance activities including data ownership, stewardship, policies, and standards; the authoritative guide for establishing data accountability.
- **DMBOK2-DA** (DAMA) -- Ch. 4 — Data Architecture -- Defines data architecture as the structure of data assets within an organization; supports authoritative sources, data flow, and integration design.
- **DMBOK2-RDM** (DAMA) -- Ch. 10 — Reference and Master Data Management -- Defines practices for managing shared data to reduce redundancy and ensure consistency; supports authoritative sources, duplication management, and data definitions.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-01** | Data as an Enterprise Asset | Treat data as a shared enterprise asset |
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- DATA-01 — Data ownership and stewardship must be defined
- DATA-04 — Data movement must be intentional and documented
- DATA-05 — Data duplication must be minimized and understood
- DATA-06 — Data structures and definitions must be understandable
- DATA-10 — Data lineage and traceability must be supported where required

#### 5.2.3 Satisfied by Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-017 — Model Lifecycle and Decision Explainability

---

> Classification Notice: This document is intended for internal governance, architecture, and operational stakeholders. Distribution should follow approved enterprise information handling controls.

## Version Control Record

| Field | Value |
|---|---|
| Document Version | v1.0 |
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
| Approval Status | Active |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | DG |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
