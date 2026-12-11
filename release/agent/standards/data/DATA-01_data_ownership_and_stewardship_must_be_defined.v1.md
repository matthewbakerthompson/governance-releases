---
standard_id: DATA-01
title: "Data ownership and stewardship must be defined"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-01, DEA-02]
related_standards: [DATA-02, DATA-03, DATA-06, DATA-07, GOV-10]
reference_ids: [BCBS239-P1, BCBS239-P2, ISO42010-2022, COBIT2019-APO14, DMBOK2-DG, DMBOK2-MM, NISTCSF2-GV.RR, NISTCSF2-ID.AM]
required_fields: [data_assets.data_owner_org_id, data_assets.data_steward_org_id]
evidence_types: [ReferenceId]
verification_summary: "Presence checks on owner/steward fields"
---
# DATA-01 - Data ownership and stewardship must be defined
## 1. Standard Statements

- R01 (must): `data_owner_org_id` and `data_steward_org_id` must be populated in the data catalog for every data asset.
- R02 (must): Owner and steward metadata must be discoverable and updated when responsibilities change.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture & Information standards establish expectations for how data assets are governed, classified, and managed across the enterprise.

Teams encounter this standard when new data assets are registered, existing assets undergo significant change, or data governance records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-01 — Treat data as a shared enterprise asset
- DEA-02 — Ensure data is understandable, discoverable, and traceable

Teams can accelerate compliance by adopting approved patterns:

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The customer master data asset has a documented owner (Customer Data team) and steward (Data Governance team) in the data catalog. Both are discoverable via the org directory. When a classification request or retention question arises, there is no ambiguity about who decides.

**Non-Compliant Example:** A legacy reporting table has been in use for years with no owner or steward. When a data quality issue is discovered, no one knows who to escalate to. Retention decisions are deferred. The table is excluded from governance audits because it lacks accountability.

## 3. Applicability

This standard applies to all data assets in the enterprise. It applies when: new data assets are registered; existing assets undergo significant change; or data governance records are updated. Compliance is required for data assets in the catalog.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks on owner/steward fields

### Required metadata fields

- `data_assets.data_owner_org_id`
- `data_assets.data_steward_org_id`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **BCBS239-P1** (BCBS) -- Principle 1 (Governance) -- Governance principle emphasizing strong governance over risk data aggregation/reporting; supports ownership/stewardship and traceability expectations.
- **BCBS239-P2** (BCBS) -- Principle 2 (Data architecture and IT infrastructure) -- Requires data architecture/IT infrastructure that supports aggregation/reporting in normal and stress conditions; supports authoritative sources, documentation, lineage.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-APO14** (COBIT) -- APO14 Managed Data -- Manages data assets throughout their lifecycle to ensure quality, integrity, and availability; supports data governance, classification, lineage, and quality standards.
- **DMBOK2-DG** (DAMA) -- Ch. 3 — Data Governance -- Defines data governance activities including data ownership, stewardship, policies, and standards; the authoritative guide for establishing data accountability.
- **DMBOK2-MM** (DAMA) -- Ch. 12 — Metadata Management -- Defines practices for managing metadata to support data understanding and governance; supports data lineage, definitions, stewardship, and discoverability.
- **NISTCSF2-GV.RR** (NIST) -- GV.RR — Roles, Responsibilities, and Authorities -- Establishes and communicates cybersecurity roles, responsibilities, and authorities; supports ownership, stewardship, and accountability standards.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-01** | Data as an Enterprise Asset | Treat data as a shared enterprise asset |
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-03 — Authoritative sources of data must be identified
- DATA-06 — Data structures and definitions must be understandable
- DATA-07 — Data access must be controlled and appropriate
- GOV-10 — Critical asset records must be reviewed on a defined cadence

#### 5.2.3 Satisfied by Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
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
