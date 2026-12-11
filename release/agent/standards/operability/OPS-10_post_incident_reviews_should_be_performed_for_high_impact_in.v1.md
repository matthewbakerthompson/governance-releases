---
standard_id: OPS-10
title: "Post-incident reviews should be performed for high-impact incidents"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, SRO-03]
related_standards: [OPS-03, OPS-04, OPS-06, SEC-07, GOV-08]
reference_ids: [NIST800-53r5-IR-4, COBIT2019-DSS02, ITIL4-IM, ITIL4-PM, NISTCSF2-RS.MA]
required_fields: []
evidence_types: [Link]
verification_summary: "Post-incident review artifacts exist for high-impact incidents"
---
# OPS-10 - Post-incident reviews should be performed for high-impact incidents
## 1. Standard Statements

- R01 (should): Post-incident reviews should be performed for high-impact incidents within a defined timeframe.
- R02 (should): Review findings should be documented with assigned owners; remediation should be tracked to closure.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when high-impact incidents occur, post-incident reviews are conducted, or emediation actions from reviews are tracked or closed.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern

### 2.2 Practical Examples

**Compliant Example:** A 4-hour payment API outage caused by a database connection pool exhaustion triggered a post-incident review. The review documented root cause, contributing factors, and 5 remediation actions: 3 completed (pool tuning, alerting), 2 in progress (runbook update, capacity review). The review artifact is stored in the incident register with closure tracking.

**Non-Compliant Example:** A billing system outage affecting 10,000 customers had no post-incident review. The same root cause (upstream API timeout without circuit breaker) recurred three months later. No remediation actions were documented or tracked. Incident response improved ad-hoc, but no formal learning or prevention measures were implemented.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: high-impact incidents occur; post-incident reviews are conducted; or remediation actions from reviews are tracked or closed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Post-incident review artifacts exist for high-impact incidents

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-IR-4** (NIST) -- IR-4 Incident Handling -- Requires incident handling capability for detection/analysis/containment/eradication/recovery; supports incident response readiness standards.
- **COBIT2019-DSS02** (COBIT) -- DSS02 Managed Service Requests and Incidents -- Provides timely and effective response to service requests and incidents; supports incident response readiness and post-incident review.
- **ITIL4-IM** (ITIL) -- Incident Management practice -- Minimizes negative impact of incidents by restoring normal service operation as quickly as possible; supports incident response readiness and escalation.
- **ITIL4-PM** (ITIL) -- Problem Management practice -- Reduces likelihood and impact of incidents by identifying root causes and managing workarounds; supports post-incident review expectations.
- **NISTCSF2-RS.MA** (NIST) -- RS.MA — Incident Management -- Incidents are managed from detection through resolution; supports incident response readiness, escalation, and post-incident review.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- OPS-03 — Critical systems must have incident response readiness
- OPS-04 — Critical systems must meet recovery expectations
- OPS-06 — Compliance verification should be continuous for critical assets
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- GOV-08 — Significant decisions should be recorded and discoverable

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
