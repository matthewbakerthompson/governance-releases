---
standard_id: OPS-06
title: "Compliance verification should be continuous for critical assets"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-03, SRD-01]
related_standards: [GOV-04, GOV-06, OPS-02, SEC-04, PLAT-12]
reference_ids: [NIST800-53r5-CA-7, COBIT2019-MEA01, ITIL4-MEM, NISTCSF2-DE.CM]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Continuous monitoring signals exist or roadmap committed"
---
# OPS-06 - Compliance verification should be continuous for critical assets
## 1. Standard Statements

- R01 (should): Critical assets should be subject to continuous or frequent compliance checks for high-impact controls.
- R02 (should): Compliance drift should be reported with assigned remediation owners and remediated within defined timelines.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when critical assets are designated, continuous compliance tooling is deployed, or compliance monitoring coverage is expanded or reviewed.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-026 — Continuous Compliance Verification

### 2.2 Practical Examples

**Compliant Example:** The payment API has continuous compliance checks: configuration drift detection runs hourly, and secrets management compliance is validated on each deployment. A drift alert detected an unauthorized firewall rule change; it was remediated within 4 hours. Evidence includes monitoring dashboards and a committed roadmap for expanding coverage to additional controls.

**Non-Compliant Example:** A critical system is assessed for compliance only during annual audits. Between audits, a developer disables MFA for a service account to automate a test; the change goes undetected for six months. Compliance drift is not monitored; remediation timelines are undefined. An audit finds the system non-compliant with no prior visibility.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: critical assets are designated; continuous compliance tooling is deployed; or compliance monitoring coverage is expanded or reviewed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Continuous monitoring signals exist or roadmap committed

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CA-7** (NIST) -- CA-7 Continuous Monitoring -- Requires continuous monitoring strategy and ongoing assessment of controls; supports ongoing compliance verification.
- **COBIT2019-MEA01** (COBIT) -- MEA01 Managed Performance and Conformance Monitoring -- Monitors processes and services for conformance to performance standards; supports continuous compliance verification, evidence retention, and measurable standards.
- **ITIL4-MEM** (ITIL) -- Monitoring and Event Management practice -- Systematically observes services and service components, recording and reporting changes of state; supports monitoring, alerting, and continuous compliance.
- **NISTCSF2-DE.CM** (NIST) -- DE.CM — Continuous Monitoring -- Assets are monitored to find anomalies, indicators of compromise, and other potentially adverse events; supports monitoring, logging, scanning, and compliance verification.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- GOV-04 — Governance evidence must be retained for auditability
- GOV-06 — Standards compliance should be measurable
- OPS-02 — Critical systems must have monitoring alerting and log retention
- SEC-04 — Vulnerability monitoring and scanning should be performed
- PLAT-12 — Patch and vulnerability remediation expectations should be defined

#### 5.2.3 Satisfied by Patterns

- PAT-026 — Continuous Compliance Verification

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
