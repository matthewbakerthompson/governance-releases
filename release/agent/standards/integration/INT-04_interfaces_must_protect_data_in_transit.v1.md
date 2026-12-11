---
standard_id: INT-04
title: "Interfaces must protect data in transit"
domain: "Integration & Interface"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01, DEA-03]
related_standards: [INT-03, INT-09, SEC-12, PLAT-04, INT-13]
reference_ids: [NIST800-53r5-SC-8, NIST800-53r5-SC-13, COBIT2019-APO13, NISTCSF2-PR.DS, ISO27001-2022]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Evidence-based encryption-in-transit approach for sensitive integrations"
---
# INT-04 - Interfaces must protect data in transit
## 1. Standard Statements

- R01 (must): Encryption must be applied in transit commensurate with payload classification; controls must be documented.
- R02 (must): Encryption standards and key management must align with data classification; compliance must be verifiable.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- DEA-03 — Align data design with sensitivity and risk

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The payment API uses TLS 1.3 for all traffic. The integration catalog documents the encryption approach. A compliance audit verifies that PII and payment data are protected in transit. Certificate rotation is documented.

**Non-Compliant Example:** An internal API transmits customer data over HTTP. A network tap captures credentials. The breach is discovered during a penetration test. The interface had no encryption-in-transit; remediation requires code and deployment changes.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Evidence-based encryption-in-transit approach for sensitive integrations

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-8** (NIST) -- SC-8 Transmission Confidentiality and Integrity -- Requires protecting confidentiality/integrity of information in transit; supports interface encryption-in-transit standards.
- **NIST800-53r5-SC-13** (NIST) -- SC-13 Cryptographic Protection -- Requires employing cryptographic mechanisms to prevent unauthorized disclosure/modification; supports encryption standards.
- **COBIT2019-APO13** (COBIT) -- APO13 Managed Security -- Defines, operates, and monitors an information security management system; supports classification, access control, DLP, and encryption governance.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |

#### 5.2.2 Related Standard

- INT-03 — Sensitive interfaces must declare classification and authentication
- INT-09 — Interfaces must minimize data exposure
- SEC-12 — Cryptographic key management should include lifecycle controls
- PLAT-04 — Sensitive data stores must use encryption at rest
- INT-13 — External SaaS integrations must enforce trust boundary controls

#### 5.2.3 Satisfied by Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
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
