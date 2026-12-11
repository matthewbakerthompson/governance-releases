---
standard_id: INT-09
title: "Interfaces must minimize data exposure"
domain: "Integration & Interface"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-02, DEA-03]
related_standards: [DATA-02, DATA-07, SEC-06, INT-03, INT-04]
reference_ids: [NIST800-53r5-AC-6, ISO27002-2022-5.12, COBIT2019-APO13, NISTCSF2-PR.DS, ISO27001-2022]
required_fields: [interfaces.data_classification]
evidence_types: [Attestation, Link]
verification_summary: "Sensitive payloads have justification and minimization approach documented"
---
# INT-09 - Interfaces must minimize data exposure
## 1. Standard Statements

- R01 (must): Data elements exposed through interfaces must be justified by business purpose; excess exposure must be documented and approved.
- R02 (must): Interface payloads must be reviewed when changes occur; minimization decisions must be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRD-02 — Design with least privilege and clear access boundaries
- DEA-03 — Align data design with sensitivity and risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The CRM sync returns only the customer fields needed for the target system (name, email, status). A justification documents why each field is required. SSN is never transmitted; the interface uses a token instead. A data minimization review confirms compliance.

**Non-Compliant Example:** An API returns the full customer record including SSN, payment history, and internal notes. The consuming system needs only name and email. A breach of the consumer exposes the full dataset. Over-exposure was never assessed or minimized.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Sensitive payloads have justification and minimization approach documented

### Required metadata fields

- `interfaces.data_classification`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-AC-6** (NIST) -- AC-6 Least Privilege -- Least privilege control requiring only authorized access needed to perform tasks; supports role/purpose-based data access.
- **ISO27002-2022-5.12** (ISO) -- Control 5.12 (Classification of information) -- Requires classifying information based on business and security needs; supports DATA-02.
- **COBIT2019-APO13** (COBIT) -- APO13 Managed Security -- Defines, operates, and monitors an information security management system; supports classification, access control, DLP, and encryption governance.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-07 — Data access must be controlled and appropriate
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- INT-03 — Sensitive interfaces must declare classification and authentication
- INT-04 — Interfaces must protect data in transit

#### 5.2.3 Satisfied by Patterns

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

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
| Release Owner | InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
