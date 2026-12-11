---
standard_id: OPS-07
title: "Critical systems should define SLOs and escalation expectations"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-03]
related_standards: [OPS-01, OPS-02, OPS-03, OPS-08, VEND-08]
reference_ids: [NIST800-53r5-CA-7, COBIT2019-APO09, COBIT2019-DSS01, ITIL4-SLM, ISO20000-1-2018]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "SLOs and escalation paths exist for critical tiers"
---
# OPS-07 - Critical systems should define SLOs and escalation expectations
## 1. Standard Statements

- R01 (should): SLOs and availability expectations should be documented for critical systems; escalation paths should be defined.
- R02 (should): Escalation procedures should be tested for high-impact failure scenarios; test outcomes should be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical systems are deployed, SLOs or escalation paths are defined or updated, or escalation testing is performed.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The order-processing API has defined SLOs: 99.9% availability, p99 latency < 500ms. Escalation paths are documented: L1 support → platform team → on-call architect. A tabletop exercise validated escalation for a "database unavailable" scenario. Evidence includes SLO documentation and escalation runbook with test results.

**Non-Compliant Example:** A customer-facing CRM has no documented SLOs; availability expectations are unclear. During an outage, escalation is ad-hoc; the wrong team is contacted first, delaying resolution. No escalation paths exist for high-impact scenarios. Business stakeholders cannot articulate expected recovery or performance targets.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical systems are deployed; SLOs or escalation paths are defined or updated; or escalation testing is performed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

SLOs and escalation paths exist for critical tiers

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CA-7** (NIST) -- CA-7 Continuous Monitoring -- Requires continuous monitoring strategy and ongoing assessment of controls; supports ongoing compliance verification.
- **COBIT2019-APO09** (COBIT) -- APO09 Managed Service Level Management -- Ensures IT services and service levels meet current and future enterprise needs; supports SLO definition and service tiering.
- **COBIT2019-DSS01** (COBIT) -- DSS01 Managed Operations -- Coordinates and executes operational procedures to deliver IT services; supports monitoring, logging, capacity planning, and operational documentation.
- **ITIL4-SLM** (ITIL) -- Service Level Management practice -- Sets clear business-based targets for service performance and measures achievement; supports SLO definition, service tiering, and capacity expectations.
- **ISO20000-1-2018** (ISO) -- ISO/IEC 20000-1:2018 -- Requirements for an organization to establish, implement, maintain, and continually improve a service management system (SMS); supports service tiering, incident management, change procedures, and continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-03 — Critical systems must have incident response readiness
- OPS-08 — Capacity and performance expectations should be considered for critical systems
- VEND-08 — Supplier service levels and support expectations should be defined for critical dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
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
