---
standard_id: SEC-13
title: "Multi-factor authentication must be used for privileged access"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-02, SRD-01]
related_standards: [SEC-01, SEC-02, SEC-07, SEC-14, INT-03]
reference_ids: [NIST800-53r5-IA-2, COBIT2019-DSS05, ITIL4-ISM, NISTCSF2-PR.AA, ISO27001-2022]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Evidence exists for MFA enforcement on privileged/admin access paths"
---
# SEC-13 - Multi-factor authentication must be used for privileged access
## 1. Standard Statements

- R01 (must): MFA must be enforced for privileged access paths where supported by the platform; enforcement must be documented.
- R02 (must): MFA enforcement must be verified during access reviews and audit cycles; verification must be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new privileged access paths are created, MFA is configured or changed, or access reviews verify MFA enforcement.

This standard exists to operationalize the following architectural principles:

- SRD-02 — Design with least privilege and clear access boundaries
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-007 — Identity & Access Management Pattern

### 2.2 Practical Examples

**Compliant Example:** All administrative access to the customer database, payment API, and identity provider requires MFA. Platform configurations enforce MFA; exceptions are not permitted. Access reviews verify MFA status quarterly. Evidence includes MFA enforcement configuration and access review records confirming MFA for privileged paths.

**Non-Compliant Example:** Database administrators can log in with password only; MFA is optional. A phished credential granted full database access and led to data exfiltration. No MFA enforcement verification exists. Auditors find privileged access paths without MFA and no evidence of enforcement or verification.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new privileged access paths are created; MFA is configured or changed; or access reviews verify MFA enforcement.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Evidence exists for MFA enforcement on privileged/admin access paths

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-IA-2** (NIST) -- IA-2 Identification and Authentication (Organizational Users) -- Specifies identification and authentication requirements for organizational users including mechanisms such as multi-factor authentication; supports MFA requirements for privileged access.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **ITIL4-ISM** (ITIL) -- Information Security Management practice -- Protects information needed by the organization to conduct business; supports identity, access control, secrets management, and security logging.
- **NISTCSF2-PR.AA** (NIST) -- PR.AA — Identity Management, Authentication, and Access Control -- Manages identities and credentials; authenticates and controls access based on assessed risk; supports identity, least privilege, MFA, and data access standards.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- SEC-01 — Identity and authentication must be defined for access paths
- SEC-02 — Least privilege must be enforced for privileged access
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- SEC-14 — Third-party SaaS access must use enterprise federation
- INT-03 — Sensitive interfaces must declare classification and authentication

#### 5.2.3 Satisfied by Patterns

- PAT-007 — Identity & Access Management Pattern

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
