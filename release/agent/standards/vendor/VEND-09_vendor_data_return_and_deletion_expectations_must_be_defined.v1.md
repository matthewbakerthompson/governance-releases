---
standard_id: VEND-09
title: "Vendor data return and deletion expectations must be defined for regulated data"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [DEA-04, SRD-01]
related_standards: [DATA-02, DATA-08, SEC-11, VEND-02, VEND-05]
reference_ids: [ISO27002-2022-8.10, ISO15489-1-2016, COBIT2019-APO10, ITIL4-SUPM, DMBOK2-DS, NISTCSF2-PR.DS]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "Contractual language or controls exist for return/deletion"
---
# VEND-09 - Vendor data return and deletion expectations must be defined for regulated data
## 1. Standard Statements

- R01 (must): Data return and deletion expectations must be documented for vendors storing or processing regulated data; expectations must be verifiable.
- R02 (must): Data handling expectations must be verified during contract exit or renewal; verification must be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new vendors are contracted to store or process regulated data, contracts are renewed or terminated, or data return/deletion expectations are established or verified.

This standard exists to operationalize the following architectural principles:

- DEA-04 — Design for responsible data use over time
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern

### 2.2 Practical Examples

**Compliant Example:** The CRM vendor contract specifies data return in standard format within 30 days of termination and deletion within 90 days, with attestation. The payment gateway contract includes similar clauses for transaction data. Data handling expectations were verified during the last renewal. Evidence includes contractual language or controls for return/deletion.

**Non-Compliant Example:** A customer data processing vendor has no contractual language for data return or deletion. When the contract was terminated, the organization could not obtain assurance that data was deleted. No verification occurs at renewal or exit. A compliance audit finds no defined or verifiable data return/deletion expectations for vendors handling regulated data.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new vendors are contracted to store or process regulated data; contracts are renewed or terminated; or data return/deletion expectations are established or verified.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Contractual language or controls exist for return/deletion

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-8.10** (ISO) -- Control 8.10 (Information deletion) -- Deletion/disposal expectations; supports DATA-08 and APP-09.
- **ISO15489-1-2016** (ISO) -- ISO 15489-1:2016 -- Records management principles covering retention/disposition responsibilities; supports DATA-08.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.
- **DMBOK2-DS** (DAMA) -- Ch. 7 — Data Security -- Defines practices for ensuring data privacy and confidentiality, controlling access, and preventing unauthorized disclosure; supports classification, access control, and retention.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-08 — Data retention and disposal must be managed
- SEC-11 — Regulated data should not be used in non-production without controls
- VEND-02 — Supplier agreements must include security requirements
- VEND-05 — Exit plans must exist for critical external dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern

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
| Release Owner | EA |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
