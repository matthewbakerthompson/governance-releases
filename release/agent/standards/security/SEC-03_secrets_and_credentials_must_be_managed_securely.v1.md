---
standard_id: SEC-03
title: "Secrets and credentials must be managed securely"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-01, SRO-04]
related_standards: [APP-04, PLAT-03, SEC-01, SEC-10, PLAT-10]
reference_ids: [NIST800-53r5-IA-5, ISO27002-2022-8.9, COBIT2019-DSS05, ITIL4-ISM, NISTCSF2-PR.AA]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Secrets management approach documented for critical tiers"
---
# SEC-03 - Secrets and credentials must be managed securely
## 1. Standard Statements

- R01 (must): Secrets must not be embedded in code or config; approved secrets management must be used.
- R02 (must): Credentials must be rotated per policy and protected in transit and at rest; access must be auditable.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new applications or integrations are deployed, credentials or API keys are provisioned, or secrets management approach is changed.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- SRO-04 — Prefer automation over manual intervention

Teams can accelerate compliance by adopting approved patterns:

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The payment API retrieves database credentials from a centralized secrets manager at runtime; no secrets exist in source code or configuration files. Credentials are rotated quarterly. The secrets management approach is documented and attested for the critical tier. A recent code scan found no hardcoded secrets.

**Non-Compliant Example:** A CRM integration has API keys stored in a config file committed to the repository; the key was exposed when the repo was briefly public. Database credentials are shared via email for "convenience." No secrets manager is used. A security scan identifies 12 instances of potential secret exposure in the codebase.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new applications or integrations are deployed; credentials or API keys are provisioned; or secrets management approach is changed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Secrets management approach documented for critical tiers

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-IA-5** (NIST) -- IA-5 Authenticator Management -- Defines requirements for managing authenticators (initialization, protection, changes, revocation); supports secrets/credential handling.
- **ISO27002-2022-8.9** (ISO) -- Control 8.9 (Configuration management) -- Configuration management expectations; supports APP-04.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **ITIL4-ISM** (ITIL) -- Information Security Management practice -- Protects information needed by the organization to conduct business; supports identity, access control, secrets management, and security logging.
- **NISTCSF2-PR.AA** (NIST) -- PR.AA — Identity Management, Authentication, and Access Control -- Manages identities and credentials; authenticates and controls access based on assessed risk; supports identity, least privilege, MFA, and data access standards.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **SRO-04** | Scalability, Resilience & Operability | Prefer automation over manual intervention |

#### 5.2.2 Related Standard

- APP-04 — Configuration must be externalized from application code
- PLAT-03 — Configuration management must be used for platform components
- SEC-01 — Identity and authentication must be defined for access paths
- SEC-10 — Secrets must be centrally managed and rotated for critical systems
- PLAT-10 — Cryptographic key management must be defined for sensitive assets

#### 5.2.3 Satisfied by Patterns

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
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
