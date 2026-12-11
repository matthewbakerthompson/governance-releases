---
standard_id: DATA-06
title: "Data structures and definitions must be understandable"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-02, BSA-01]
related_standards: [DATA-01, DATA-03, DATA-05, DATA-10, DATA-11]
reference_ids: [ISO11179-31-2023, ISO42010-2022, COBIT2019-APO14, DMBOK2-DA, DMBOK2-MM, DMBOK2-DII]
required_fields: [data_assets.name, data_assets.description]
evidence_types: [ReferenceId]
verification_summary: "Presence checks; optional completeness threshold for key assets"
---
# DATA-06 - Data structures and definitions must be understandable
## 1. Standard Statements

- R01 (must): Data structures and key elements must have definitions in the data catalog or glossary.
- R02 (must): Business meaning must be documented where naming or semantics are ambiguous; definitions must be maintained.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture & Information standards establish expectations for how data assets are governed, classified, and managed across the enterprise.

Teams encounter this standard when new data assets are registered, existing assets undergo significant change, or data governance records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-02 — Ensure data is understandable, discoverable, and traceable
- BSA-01 — Architecture decisions should support business outcomes

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The customer master data asset has name, description, and business definitions for key fields (e.g., "customer_status: active, churned, or suspended"). A new team integrating the data can understand the structure without reverse-engineering. Integration contracts reference the definitions.

**Non-Compliant Example:** A legacy table has cryptic column names (e.g., "CST_01", "FLG_X") with no description. Two teams interpret the same field differently. A report produces incorrect numbers. A regulator cannot verify that a field is used correctly for compliance.

## 3. Applicability

This standard applies to all data assets in the enterprise. It applies when: new data assets are registered; existing assets undergo significant change; or data governance records are updated. Compliance is required for data assets in the catalog.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks; optional completeness threshold for key assets

### Required metadata fields

- `data_assets.name`
- `data_assets.description`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO11179-31-2023** (ISO) -- ISO/IEC 11179-31:2023 -- Metadata registry concepts supporting consistent definitions and discoverability; supports DATA-06.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-APO14** (COBIT) -- APO14 Managed Data -- Manages data assets throughout their lifecycle to ensure quality, integrity, and availability; supports data governance, classification, lineage, and quality standards.
- **DMBOK2-DA** (DAMA) -- Ch. 4 — Data Architecture -- Defines data architecture as the structure of data assets within an organization; supports authoritative sources, data flow, and integration design.
- **DMBOK2-MM** (DAMA) -- Ch. 12 — Metadata Management -- Defines practices for managing metadata to support data understanding and governance; supports data lineage, definitions, stewardship, and discoverability.
- **DMBOK2-DII** (DAMA) -- Ch. 8 — Data Integration and Interoperability -- Defines practices for moving and consolidating data across systems; supports intentional data movement, interface contracts, and integration inventory.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |
| **BSA-01** | Business & Strategy Alignment | Architecture decisions should support business outcomes |

#### 5.2.2 Related Standard

- DATA-01 — Data ownership and stewardship must be defined
- DATA-03 — Authoritative sources of data must be identified
- DATA-05 — Data duplication must be minimized and understood
- DATA-10 — Data lineage and traceability must be supported where required
- DATA-11 — Data quality expectations should be defined for critical datasets

#### 5.2.3 Satisfied by Patterns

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
