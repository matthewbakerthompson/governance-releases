---
standard_id: SEC-16
title: "Access certifications must be performed for critical and regulated access"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-02, SRD-03, DEA-03]
related_standards: [SEC-02, SEC-07, SEC-13, SEC-15, SEC-17, DATA-07, GOV-04, GOV-06]
reference_ids: [NIST800-53r5-AC-2, NIST800-53r5-AC-6, ISO27002-2022-5.15, ISO27002-2022-5.18, COBIT2019-DSS05, COBIT2019-MEA01, NISTCSF2-PR.AA, ISO27001-2022]
required_fields: [systems.access_certification_cadence, systems.entitlement_owner, systems.criticality]
evidence_types: [Link, Attestation]
verification_summary: "Access certification cadence, entitlement ownership, and review evidence exist for critical or regulated access"
---
# SEC-16 - Access certifications must be performed for critical and regulated access
## 1. Standard Statements

- R01 (must): Access to critical systems, regulated data, privileged roles, and high-risk entitlements must be certified on a defined cadence by accountable owners.
- R02 (must): Certification outcomes must be evidenced, remediation must be tracked to closure, and access no longer required must be revoked within a defined timeframe.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when critical systems are designated, regulated data access is granted, privileged roles are created or changed, access reviews are performed, or entitlement ownership is updated.

This standard exists to operationalize the following architectural principles:

- SRD-02 — Design with least privilege and clear access boundaries
- SRD-03 — Make risk explicit and understandable
- DEA-03 — Align data design with sensitivity and risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-007 — Identity & Access Management Pattern

### 2.2 Practical Examples

**Compliant Example:** The customer data warehouse has entitlement owners for each sensitive role. Quarterly access certifications are routed to data owners and system owners. Reviewers approve valid access, reject unnecessary access, and remediation tickets revoke rejected access within five business days. Evidence includes the completed certification campaign, reviewer attestations, and closure records.

**Non-Compliant Example:** A regulated reporting platform grants access through several unmanaged groups. No owner can explain who should approve access. Annual audit finds broad access by former project members and no evidence that business owners certified continued need. Revocation is handled manually and inconsistently.

## 3. Applicability

This standard applies to critical systems, regulated or sensitive data access, privileged roles, production access, administrative access, and high-risk entitlements. It applies when: access is granted or materially changed; a system or data asset is classified as critical or regulated; certification campaigns are scheduled; entitlement ownership changes; or audit evidence is requested.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; compensating controls; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Access certification cadence, entitlement ownership, and review evidence exist for critical or regulated access.

### Required metadata fields

- `systems.access_certification_cadence`
- `systems.entitlement_owner`
- `systems.criticality`

### Evidence expectations

- Certification campaign or access review record
- Entitlement owner and reviewer attestation
- Remediation tickets or revocation logs for rejected access
- Exception or waiver record for deferred remediation

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-AC-2** (NIST) -- AC-2 Account Management -- Account management control covering creation/enable/disable/review of accounts, approvals, and lifecycle management.
- **NIST800-53r5-AC-6** (NIST) -- AC-6 Least Privilege -- Least privilege control requiring only authorized access needed to perform tasks; supports role/purpose-based data access.
- **ISO27002-2022-5.15** (ISO) -- Control 5.15 (Access control) -- Access control policy/rules aligned to business/security requirements; supports DATA-07.
- **ISO27002-2022-5.18** (ISO) -- Control 5.18 (Access rights) -- Provision/review/modify/remove access rights in accordance with access control policy; supports DATA-07.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **COBIT2019-MEA01** (COBIT) -- MEA01 Managed Performance and Conformance Monitoring -- Monitors processes and services for conformance to performance standards; supports continuous compliance verification, evidence retention, and measurable standards.
- **NISTCSF2-PR.AA** (NIST) -- PR.AA — Identity Management, Authentication, and Access Control -- Manages identities and credentials; authenticates and controls access based on assessed risk; supports identity, least privilege, MFA, and data access standards.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |

#### 5.2.2 Related Standard

- SEC-02 — Least privilege must be enforced for privileged access
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- SEC-13 — Multi-factor authentication must be used for privileged access
- SEC-15 — Identity lifecycle events must be governed and traceable
- SEC-17 — Privileged access must use approved PAM and break-glass controls
- DATA-07 — Data access must be controlled and appropriate
- GOV-04 — Governance evidence must be retained for auditability
- GOV-06 — Standards compliance should be measurable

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
