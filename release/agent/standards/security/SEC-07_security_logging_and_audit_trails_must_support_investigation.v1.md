---
standard_id: SEC-07
title: "Security logging and audit trails must support investigation for critical assets"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-03, SRO-03]
related_standards: [APP-08, INT-06, OPS-02, OPS-03, GOV-04]
reference_ids: [NIST800-53r5-AU-2, NIST800-53r5-AU-6, ISO27002-2022-8.15, ISO27002-2022-8.16, COBIT2019-DSS05, ITIL4-ISM, NISTCSF2-DE.CM, NISTCSF2-DE.AE]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "Security logging coverage exists for critical tiers"
---
# SEC-07 - Security logging and audit trails must support investigation for critical assets
## 1. Standard Statements

- R01 (must): Security-relevant logs and audit trails must be produced for critical assets; scope must support investigation and response.
- R02 (must): Audit trail integrity must be protected against tampering or deletion; retention must meet regulatory and operational requirements.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new critical assets are deployed, logging requirements are established or changed, or audit trail protection is implemented or reviewed.

This standard exists to operationalize the following architectural principles:

- SRD-03 — Make risk explicit and understandable
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The payment API logs authentication events, authorization decisions, and data access; logs are retained for 1 year and stored in a tamper-evident system. A recent security incident was investigated using these logs; the attacker's actions were fully reconstructed. Audit trail integrity is protected via access controls and checksums. Evidence includes logging coverage documentation for critical tiers.

**Non-Compliant Example:** A CRM handling PII has minimal logging; authentication failures are not logged. After a suspected breach, investigators cannot determine scope or timeline. Logs that existed were overwritten or deleted. No evidence of audit trail integrity protection. A compliance audit finds logging insufficient for investigation.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new critical assets are deployed; logging requirements are established or changed; or audit trail protection is implemented or reviewed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Security logging coverage exists for critical tiers

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-AU-2** (NIST) -- AU-2 Event Logging -- Defines requirements to identify/select events to log and review/update logging needs.
- **NIST800-53r5-AU-6** (NIST) -- AU-6 Audit Record Review Analysis and Reporting -- Requires regular review/analysis/reporting of audit records; supports monitoring/alerting expectations.
- **ISO27002-2022-8.15** (ISO) -- Control 8.15 (Logging) -- Logging expectations; supports APP-08.
- **ISO27002-2022-8.16** (ISO) -- Control 8.16 (Monitoring activities) -- Monitoring expectations; supports APP-08.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **ITIL4-ISM** (ITIL) -- Information Security Management practice -- Protects information needed by the organization to conduct business; supports identity, access control, secrets management, and security logging.
- **NISTCSF2-DE.CM** (NIST) -- DE.CM — Continuous Monitoring -- Assets are monitored to find anomalies, indicators of compromise, and other potentially adverse events; supports monitoring, logging, scanning, and compliance verification.
- **NISTCSF2-DE.AE** (NIST) -- DE.AE — Adverse Event Analysis -- Anomalies, indicators of compromise, and other potentially adverse events are analyzed to characterize the events and detect cybersecurity incidents; supports audit trail analysis.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- APP-08 — Application logging must support operations and risk management
- INT-06 — Integrations must be observable
- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-03 — Critical systems must have incident response readiness
- GOV-04 — Governance evidence must be retained for auditability

#### 5.2.3 Satisfied by Patterns

- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability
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
