---
standard_id: PLAT-04
title: "Sensitive data stores must use encryption at rest"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-03, SRD-01]
related_standards: [DATA-02, INT-04, SEC-06, SEC-12, PLAT-10]
reference_ids: [NIST800-53r5-SC-28, NIST800-53r5-SC-13, COBIT2019-DSS05, NISTCSF2-PR.DS, NISTCSF2-PR.PS, ISO27001-2022]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Evidence storage encryption enabled for regulated classifications"
---
# PLAT-04 - Sensitive data stores must use encryption at rest
## 1. Standard Statements

- R01 (must): Encryption at rest must be enabled for data stores handling regulated or sensitive data; implementation must be documented.
- R02 (must): Encryption must be verified during deployment and reviewed on a defined cadence; verification must be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-03 — Align data design with sensitivity and risk
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-005 — Data Pipeline Governance Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The customer database uses AES-256 encryption at rest. Deployment verification confirms encryption is enabled. A compliance audit reviews the configuration. A disk theft or loss would not expose plaintext data. Evidence is retained for audit.

**Non-Compliant Example:** A database storing PII has no encryption at rest. A backup tape is lost. The data is exposed. A regulator finds the organization did not meet encryption requirements. Remediation requires database migration and key management.

## 3. Applicability

This standard applies to databases, storage services, and backups that store sensitive or regulated data. It applies when data stores are provisioned, migrated, or reconfigured.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Evidence storage encryption enabled for regulated classifications

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-28** (NIST) -- SC-28 Protection of Information at Rest -- Requires protecting confidentiality/integrity of information at rest; supports encryption-at-rest standards.
- **NIST800-53r5-SC-13** (NIST) -- SC-13 Cryptographic Protection -- Requires employing cryptographic mechanisms to prevent unauthorized disclosure/modification; supports encryption standards.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- INT-04 — Interfaces must protect data in transit
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-12 — Cryptographic key management should include lifecycle controls
- PLAT-10 — Cryptographic key management must be defined for sensitive assets

#### 5.2.3 Satisfied by Patterns

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-005 — Data Pipeline Governance Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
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
