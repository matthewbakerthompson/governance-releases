---
standard_id: DATA-10
title: "Data lineage and traceability must be supported where required"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-02, SRD-03]
related_standards: [DATA-03, DATA-04, DATA-06, DATA-11, INT-08]
reference_ids: [BCBS239-P1, BCBS239-P2, ISO42010-2022, ISO8000-61-2016, COBIT2019-APO14, DMBOK2-DG, DMBOK2-MM]
required_fields: [data_assets.lineage_reference]
evidence_types: [Link, ReferenceId]
verification_summary: "Presence check for critical datasets; require lineage artifacts when required"
---
# DATA-10 - Data lineage and traceability must be supported where required
## 1. Standard Statements

- R01 (must): Lineage must be documented for critical data assets and support audit, investigation, and impact analysis.
- R02 (must): Lineage documentation must be maintained when data flows change and accessible to authorized stakeholders.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture & Information standards establish expectations for how data assets are governed, classified, and managed across the enterprise.

Teams encounter this standard when new data assets are registered, existing assets undergo significant change, or data governance records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-02 — Ensure data is understandable, discoverable, and traceable
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-005 — Data Pipeline Governance Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The regulatory reporting dataset has lineage_reference to a lineage tool. The lineage shows source systems, transformations, and dependencies. An auditor traces a reported figure to its source. A schema change triggers impact analysis across the lineage.

**Non-Compliant Example:** A critical report aggregates data from multiple systems. No lineage exists. When the report is questioned, the team cannot trace the numbers. A source system change breaks the report; impact was not assessed because lineage was undocumented.

## 3. Applicability

This standard applies to all data assets in the enterprise. It applies when: new data assets are registered; existing assets undergo significant change; or data governance records are updated. Compliance is required for data assets in the catalog.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence check for critical datasets; require lineage artifacts when required

### Required metadata fields

- `data_assets.lineage_reference`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **BCBS239-P1** (BCBS) -- Principle 1 (Governance) -- Governance principle emphasizing strong governance over risk data aggregation/reporting; supports ownership/stewardship and traceability expectations.
- **BCBS239-P2** (BCBS) -- Principle 2 (Data architecture and IT infrastructure) -- Requires data architecture/IT infrastructure that supports aggregation/reporting in normal and stress conditions; supports authoritative sources, documentation, lineage.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **ISO8000-61-2016** (ISO) -- ISO 8000-61:2016 -- Defines process reference model for data quality management; supports authoritative sources, duplication management, and quality controls.
- **COBIT2019-APO14** (COBIT) -- APO14 Managed Data -- Manages data assets throughout their lifecycle to ensure quality, integrity, and availability; supports data governance, classification, lineage, and quality standards.
- **DMBOK2-DG** (DAMA) -- Ch. 3 — Data Governance -- Defines data governance activities including data ownership, stewardship, policies, and standards; the authoritative guide for establishing data accountability.
- **DMBOK2-MM** (DAMA) -- Ch. 12 — Metadata Management -- Defines practices for managing metadata to support data understanding and governance; supports data lineage, definitions, stewardship, and discoverability.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- DATA-03 — Authoritative sources of data must be identified
- DATA-04 — Data movement must be intentional and documented
- DATA-06 — Data structures and definitions must be understandable
- DATA-11 — Data quality expectations should be defined for critical datasets
- INT-08 — Interfaces must have an explicit contract appropriate to protocol

#### 5.2.3 Satisfied by Patterns

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-005 — Data Pipeline Governance Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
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
