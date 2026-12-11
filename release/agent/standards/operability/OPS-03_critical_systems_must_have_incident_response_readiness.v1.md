---
standard_id: OPS-03
title: "Critical systems must have incident response readiness"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, SRO-03]
related_standards: [OPS-02, OPS-04, OPS-10, OPS-12, SEC-07]
reference_ids: [NIST800-53r5-IR-4, NIST800-53r5-IR-8, COBIT2019-DSS02, ITIL4-IM, NISTCSF2-RS.MA, ISO20000-1-2018]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Runbook/IR plan reference exists and reviewed periodically"
---
# OPS-03 - Critical systems must have incident response readiness
## 1. Standard Statements

- R01 (must): Runbooks and incident response procedures must be documented and discoverable; escalation paths must be defined.
- R02 (must): Incident response procedures must be tested or reviewed on a defined cadence; test outcomes must be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical systems are deployed, existing critical systems are modified, unbooks or IR procedures are created or updated, or IR review cadence is triggered.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern

### 2.2 Practical Examples

**Compliant Example:** The order-processing system has a runbook covering common failure scenarios (database connection failure, upstream API timeout, queue backlog). Escalation paths are documented: L1 → L2 → on-call architect. The runbook was reviewed in a tabletop exercise last quarter; updates were made based on findings. Evidence includes the runbook link and review timestamp.

**Non-Compliant Example:** A billing system outage occurs; responders rely on tribal knowledge and ad-hoc Slack channels. No runbook exists; escalation is unclear. A critical database issue takes 4 hours to resolve because the correct DBA was not identified. The IR plan has not been reviewed in two years. Post-incident review identifies lack of runbook as a contributing factor.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical systems are deployed; existing critical systems are modified; runbooks or IR procedures are created or updated; or IR review cadence is triggered.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Runbook/IR plan reference exists and reviewed periodically

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-IR-4** (NIST) -- IR-4 Incident Handling -- Requires incident handling capability for detection/analysis/containment/eradication/recovery; supports incident response readiness standards.
- **NIST800-53r5-IR-8** (NIST) -- IR-8 Incident Response Plan -- Requires incident response plan creation/maintenance/testing; supports runbook/IR plan evidence.
- **COBIT2019-DSS02** (COBIT) -- DSS02 Managed Service Requests and Incidents -- Provides timely and effective response to service requests and incidents; supports incident response readiness and post-incident review.
- **ITIL4-IM** (ITIL) -- Incident Management practice -- Minimizes negative impact of incidents by restoring normal service operation as quickly as possible; supports incident response readiness and escalation.
- **NISTCSF2-RS.MA** (NIST) -- RS.MA — Incident Management -- Incidents are managed from detection through resolution; supports incident response readiness, escalation, and post-incident review.
- **ISO20000-1-2018** (ISO) -- ISO/IEC 20000-1:2018 -- Requirements for an organization to establish, implement, maintain, and continually improve a service management system (SMS); supports service tiering, incident management, change procedures, and continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-04 — Critical systems must meet recovery expectations
- OPS-10 — Post-incident reviews should be performed for high-impact incidents
- OPS-12 — Operational documentation should be discoverable for critical services
- SEC-07 — Security logging and audit trails must support investigation for critical assets

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern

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
