---
standard_id: DATA-09
title: "Analytical and operational data uses must be delineated"
domain: "Data Architecture & Information"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-01, SRO-02]
related_standards: [DATA-04, DATA-05, DATA-08, APP-03, PLAT-07]
reference_ids: [BCBS239-P2, COBIT2019-APO14, DMBOK2-DA, DMBOK2-DWH]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Require workload isolation approach evidence when analytics touches operational stores"
---
# DATA-09 - Analytical and operational data uses must be delineated
## 1. Standard Statements

- R01 (must): Operational and analytical use cases must be documented and separated where scale, performance, or risk requires.
- R02 (must): Analytical workloads must have isolation controls to prevent adverse impact on operational systems; controls must be verified.

## 2. Purpose

### 2.1 Understanding This Standard

Data Architecture & Information standards establish expectations for how data assets are governed, classified, and managed across the enterprise.

Teams encounter this standard when new data assets are registered, existing assets undergo significant change, or data governance records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-01 — Design for sustainable scale
- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-005 — Data Pipeline Governance Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The CRM uses a read replica for analytics; the operational database is not queried by reporting. A data warehouse receives replicated data for BI. Workload isolation is documented. A heavy analytics query does not affect customer-facing transactions.

**Non-Compliant Example:** An analyst runs ad hoc queries directly against the production order database. A complex query locks tables during peak hours. Customer orders fail. The operational system is impacted because analytical and operational workloads were not delineated.

## 3. Applicability

This standard applies to all data assets in the enterprise. It applies when: new data assets are registered; existing assets undergo significant change; or data governance records are updated. Compliance is required for data assets in the catalog.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Require workload isolation approach evidence when analytics touches operational stores

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **BCBS239-P2** (BCBS) -- Principle 2 (Data architecture and IT infrastructure) -- Requires data architecture/IT infrastructure that supports aggregation/reporting in normal and stress conditions; supports authoritative sources, documentation, lineage.
- **COBIT2019-APO14** (COBIT) -- APO14 Managed Data -- Manages data assets throughout their lifecycle to ensure quality, integrity, and availability; supports data governance, classification, lineage, and quality standards.
- **DMBOK2-DA** (DAMA) -- Ch. 4 — Data Architecture -- Defines data architecture as the structure of data assets within an organization; supports authoritative sources, data flow, and integration design.
- **DMBOK2-DWH** (DAMA) -- Ch. 11 — Data Warehousing and Business Intelligence -- Defines practices for managing analytical data stores and BI delivery; supports delineation of analytical vs operational data uses.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- DATA-04 — Data movement must be intentional and documented
- DATA-05 — Data duplication must be minimized and understood
- DATA-08 — Data retention and disposal must be managed
- APP-03 — Application responsibilities must be clearly separated
- PLAT-07 — Environment separation must be maintained for critical systems

#### 5.2.3 Satisfied by Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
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
