---
standard_id: SEC-02
title: "Least privilege must be enforced for privileged access"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-02, SRD-03]
related_standards: [SEC-01, SEC-03, DATA-07, SEC-13, SEC-14]
reference_ids: [NIST800-53r5-AC-6, ISO27002-2022-5.18, COBIT2019-DSS05, ITIL4-ISM, NISTCSF2-PR.AA, ISO27001-2022]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Access review cadence exists for critical assets"
---
# SEC-02 - Least privilege must be enforced for privileged access
## 1. Standard Statements

- R01 (must): Privileged access must be scoped to minimum required; grants must be documented and justified.
- R02 (must): Privileged access must be reviewed on a defined cadence and revoked when no longer required; reviews must be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new privileged access paths are created, access grants are modified, access reviews are conducted, or le assignments change.

This standard exists to operationalize the following architectural principles:

- SRD-02 — Design with least privilege and clear access boundaries
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-007 — Identity & Access Management Pattern
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** Database administrators for the customer database have role-based access scoped to their responsibilities; no single account has full schema and data access. A quarterly access review identified 2 accounts with elevated access that were no longer needed; access was revoked within 5 business days. Evidence includes the access review cadence and revocation records.

**Non-Compliant Example:** A shared "admin" account for the payment API has full read/write/delete access; three former contractors retain access because no review process exists. A compromised admin credential led to unauthorized data export. Access reviews have not been performed in 18 months. No evidence of least-privilege enforcement or periodic review exists.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new privileged access paths are created; access grants are modified; access reviews are conducted; or role assignments change.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Access review cadence exists for critical assets

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-AC-6** (NIST) -- AC-6 Least Privilege -- Least privilege control requiring only authorized access needed to perform tasks; supports role/purpose-based data access.
- **ISO27002-2022-5.18** (ISO) -- Control 5.18 (Access rights) -- Provision/review/modify/remove access rights in accordance with access control policy; supports DATA-07.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **ITIL4-ISM** (ITIL) -- Information Security Management practice -- Protects information needed by the organization to conduct business; supports identity, access control, secrets management, and security logging.
- **NISTCSF2-PR.AA** (NIST) -- PR.AA — Identity Management, Authentication, and Access Control -- Manages identities and credentials; authenticates and controls access based on assessed risk; supports identity, least privilege, MFA, and data access standards.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- SEC-01 — Identity and authentication must be defined for access paths
- SEC-03 — Secrets and credentials must be managed securely
- DATA-07 — Data access must be controlled and appropriate
- SEC-13 — Multi-factor authentication must be used for privileged access
- SEC-14 — Third-party SaaS access must use enterprise federation

#### 5.2.3 Satisfied by Patterns

- PAT-007 — Identity & Access Management Pattern
- PAT-018 — Contact Center Integration Through the Servicing Gateway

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
