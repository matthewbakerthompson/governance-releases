---
standard_id: PLAT-10
title: "Cryptographic key management must be defined for sensitive assets"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01]
related_standards: [PLAT-04, SEC-03, SEC-10, SEC-12, INT-04]
reference_ids: [NIST800-53r5-SC-13, ISO27002-2022-8.24, COBIT2019-DSS05, NISTCSF2-PR.PS, ISO27001-2022]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Key management approach exists for regulated classifications"
---
# PLAT-10 - Cryptographic key management must be defined for sensitive assets
## 1. Standard Statements

- R01 (must): Key management practices (generation, storage, rotation, revocation) must be documented for sensitive assets.
- R02 (must): Key lifecycle events must be logged and auditable; logs must be retained per retention policy.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** Encryption keys are stored in a dedicated key management service. Key rotation is automated and logged. Access to keys is audited. A compliance audit verifies key lifecycle controls. Evidence of the approach is retained. Key compromise triggers documented response.

**Non-Compliant Example:** Keys are stored in config files or environment variables. Rotation is manual and inconsistent. No audit trail exists. A key is compromised; the organization cannot determine scope or rotate efficiently. Key management was never defined.

## 3. Applicability

This standard applies to systems and services that use cryptographic keys to protect sensitive assets. It applies when keys are generated, rotated, stored, shared, or retired.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Key management approach exists for regulated classifications

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-13** (NIST) -- SC-13 Cryptographic Protection -- Requires employing cryptographic mechanisms to prevent unauthorized disclosure/modification; supports encryption standards.
- **ISO27002-2022-8.24** (ISO) -- Control 8.24 (Use of cryptography) -- Cryptography guidance to protect confidentiality/integrity; supports encryption standards.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- PLAT-04 — Sensitive data stores must use encryption at rest
- SEC-03 — Secrets and credentials must be managed securely
- SEC-10 — Secrets must be centrally managed and rotated for critical systems
- SEC-12 — Cryptographic key management should include lifecycle controls
- INT-04 — Interfaces must protect data in transit

#### 5.2.3 Satisfied by Patterns

- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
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
