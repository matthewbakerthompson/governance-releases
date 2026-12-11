---
standard_id: APP-08
title: "Application logging must support operations and risk management"
domain: "Application Architecture"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-03, SRD-03]
related_standards: [APP-07, INT-06, OPS-02, SEC-07, GOV-04]
reference_ids: [NIST800-92, NIST800-53r5-AU-2, NIST800-53r5-AU-6, ISO27002-2022-8.15, ISO27002-2022-8.16, OWASP-ASVS4-V7, COBIT2019-DSS01, ITIL4-MEM, NISTCSF2-DE.CM, NISTCSF2-DE.AE]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "Require logging/monitoring artifacts for critical applications"
---
# APP-08 - Application logging must support operations and risk management
## 1. Standard Statements

- R01 (must): Logging scope and retention must be documented and aligned with sensitivity and criticality.
- R02 (must): Log artifacts must be available for monitoring, troubleshooting, and incident response within defined retention periods.

## 2. Purpose

### 2.1 Understanding This Standard

Application Architecture standards establish expectations for how applications are designed, owned, and managed within the enterprise portfolio.

Teams encounter this standard when new applications are built, existing applications are designated critical, or logging requirements change.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-007 — Identity & Access Management Pattern
- PAT-009 — Application Modernization Baseline Pattern
- PAT-017 — Model Lifecycle and Decision Explainability
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The authentication service logs access attempts (success/failure), audit events for privilege changes, and structured error logs for troubleshooting. Log retention is appropriate to sensitivity. A security incident is traced to a specific user and session within minutes.

**Non-Compliant Example:** A critical system logs only to stdout with no retention. When a fraud investigation occurs, logs are gone. Troubleshooting a production incident requires reproducing the issue because no request context is available.

## 3. Applicability

This standard applies to all applications, with heightened requirements for critical systems and those handling sensitive data. It applies when: new applications are built; existing applications are designated critical; or logging requirements change. Compliance is assessed during architecture review and permitting.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Require logging/monitoring artifacts for critical applications

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-92** (NIST) -- NIST SP 800-92 -- Guidance for establishing and operating log management programs; supports logging/monitoring evidence requirements.
- **NIST800-53r5-AU-2** (NIST) -- AU-2 Event Logging -- Defines requirements to identify/select events to log and review/update logging needs.
- **NIST800-53r5-AU-6** (NIST) -- AU-6 Audit Record Review Analysis and Reporting -- Requires regular review/analysis/reporting of audit records; supports monitoring/alerting expectations.
- **ISO27002-2022-8.15** (ISO) -- Control 8.15 (Logging) -- Logging expectations; supports APP-08.
- **ISO27002-2022-8.16** (ISO) -- Control 8.16 (Monitoring activities) -- Monitoring expectations; supports APP-08.
- **OWASP-ASVS4-V7** (OWASP) -- V7 (Error Handling and Logging) -- Implementation guidance for application error handling and logging; supports APP-07 and APP-08.
- **COBIT2019-DSS01** (COBIT) -- DSS01 Managed Operations -- Coordinates and executes operational procedures to deliver IT services; supports monitoring, logging, capacity planning, and operational documentation.
- **ITIL4-MEM** (ITIL) -- Monitoring and Event Management practice -- Systematically observes services and service components, recording and reporting changes of state; supports monitoring, alerting, and continuous compliance.
- **NISTCSF2-DE.CM** (NIST) -- DE.CM — Continuous Monitoring -- Assets are monitored to find anomalies, indicators of compromise, and other potentially adverse events; supports monitoring, logging, scanning, and compliance verification.
- **NISTCSF2-DE.AE** (NIST) -- DE.AE — Adverse Event Analysis -- Anomalies, indicators of compromise, and other potentially adverse events are analyzed to characterize the events and detect cybersecurity incidents; supports audit trail analysis.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- APP-07 — Applications must handle errors and failures predictably
- INT-06 — Integrations must be observable
- OPS-02 — Critical systems must have monitoring alerting and log retention
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- GOV-04 — Governance evidence must be retained for auditability

#### 5.2.3 Satisfied by Patterns

- PAT-007 — Identity & Access Management Pattern
- PAT-009 — Application Modernization Baseline Pattern
- PAT-017 — Model Lifecycle and Decision Explainability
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
| Release Owner | EA |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
