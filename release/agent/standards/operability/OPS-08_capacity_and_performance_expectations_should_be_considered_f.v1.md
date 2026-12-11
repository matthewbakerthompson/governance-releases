---
standard_id: OPS-08
title: "Capacity and performance expectations should be considered for critical systems"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-01]
related_standards: [INT-10, OPS-01, OPS-04, OPS-07, PLAT-01]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO09, COBIT2019-DSS01, ITIL4-SLM]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Capacity assumptions documented for critical systems"
---
# OPS-08 - Capacity and performance expectations should be considered for critical systems
## 1. Standard Statements

- R01 (should): Expected growth and capacity/performance considerations should be documented for critical systems.
- R02 (should): Capacity thresholds should be monitored; capacity plans should be reviewed against projected growth on a defined cadence.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical systems are deployed, capacity assumptions are established or reviewed, or significant growth or load changes are anticipated.

This standard exists to operationalize the following architectural principles:

- SRO-01 — Design for sustainable scale

Teams can accelerate compliance by adopting approved patterns:

- PAT-013 — Inline Risk Decision in the Transaction Path

### 2.2 Practical Examples

**Compliant Example:** The customer database documents expected growth (20% annually) and capacity assumptions (CPU, memory, storage). Monitoring tracks utilization against thresholds; a quarterly review identified that storage would reach 80% within 6 months, triggering a capacity expansion. Evidence includes capacity documentation and review notes.

**Non-Compliant Example:** A billing system has no capacity documentation. A surge during month-end processing causes database saturation and timeout errors. No capacity thresholds are monitored; growth projections are not considered. The system was sized for initial load and has not been reviewed in two years. Post-incident review identifies lack of capacity planning as a root cause.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical systems are deployed; capacity assumptions are established or reviewed; or significant growth or load changes are anticipated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Capacity assumptions documented for critical systems

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO09** (COBIT) -- APO09 Managed Service Level Management -- Ensures IT services and service levels meet current and future enterprise needs; supports SLO definition and service tiering.
- **COBIT2019-DSS01** (COBIT) -- DSS01 Managed Operations -- Coordinates and executes operational procedures to deliver IT services; supports monitoring, logging, capacity planning, and operational documentation.
- **ITIL4-SLM** (ITIL) -- Service Level Management practice -- Sets clear business-based targets for service performance and measures achievement; supports SLO definition, service tiering, and capacity expectations.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |

#### 5.2.2 Related Standard

- INT-10 — Critical interfaces should define throughput and protection expectations
- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-04 — Critical systems must meet recovery expectations
- OPS-07 — Critical systems should define SLOs and escalation expectations
- PLAT-01 — Hosting model and provider must be declared for systems

#### 5.2.3 Satisfied by Patterns

- PAT-013 — Inline Risk Decision in the Transaction Path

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
