---
standard_id: SEC-12
title: "Cryptographic key management should include lifecycle controls"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-01, DEA-03]
related_standards: [PLAT-10, PLAT-04, INT-04, SEC-03, SEC-10]
reference_ids: [NIST800-53r5-SC-13, ISO27002-2022-8.24, COBIT2019-DSS05, NISTCSF2-PR.PS]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Key lifecycle controls documented for sensitive workloads"
---
# SEC-12 - Cryptographic key management should include lifecycle controls
## 1. Standard Statements

- R01 (should): Key lifecycle controls (generation, storage, rotation, revocation, access) should be documented and followed for sensitive assets.
- R02 (should): Key rotation and revocation events should be logged and auditable; logs should be retained per retention policy.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new encryption is implemented for sensitive data, key management procedures are established or changed, or key rotation or revocation is performed.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- DEA-03 — Align data design with sensitivity and risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The payment API uses a managed key service with documented lifecycle: generation in HSM, access restricted to authorized services, annual rotation, revocation procedure. Rotation and revocation events are logged and retained for 7 years. Evidence includes key lifecycle documentation for the encryption workload.

**Non-Compliant Example:** A customer database uses encryption keys stored in a config file; no rotation has occurred. A key compromise would require full re-encryption with no documented procedure. Key access is not restricted or logged. Auditors find no evidence of key lifecycle controls for sensitive workloads.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new encryption is implemented for sensitive data; key management procedures are established or changed; or key rotation or revocation is performed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Key lifecycle controls documented for sensitive workloads

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-13** (NIST) -- SC-13 Cryptographic Protection -- Requires employing cryptographic mechanisms to prevent unauthorized disclosure/modification; supports encryption standards.
- **ISO27002-2022-8.24** (ISO) -- Control 8.24 (Use of cryptography) -- Cryptography guidance to protect confidentiality/integrity; supports encryption standards.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |

#### 5.2.2 Related Standard

- PLAT-10 — Cryptographic key management must be defined for sensitive assets
- PLAT-04 — Sensitive data stores must use encryption at rest
- INT-04 — Interfaces must protect data in transit
- SEC-03 — Secrets and credentials must be managed securely
- SEC-10 — Secrets must be centrally managed and rotated for critical systems

#### 5.2.3 Satisfied by Patterns

- PAT-010 — Secrets & Cryptographic Key Management Pattern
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
