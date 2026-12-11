---
standard_id: OPS-04
title: "Critical systems must meet recovery expectations"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, SRO-01]
related_standards: [OPS-01, OPS-03, OPS-12, PLAT-05, VEND-10]
reference_ids: [NIST800-53r5-CP-2, NIST800-53r5-CP-4, ISO27002-2022-8.13, COBIT2019-DSS04, ITIL4-SACM, NISTCSF2-RC.RP, NISTCSF2-PR.IR, ISO20000-1-2018]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "DR plan exists; tests performed at defined cadence for critical tiers"
---
# OPS-04 - Critical systems must meet recovery expectations
## 1. Standard Statements

- R01 (must): Recovery objectives (RTO/RPO) must be documented for critical systems; procedures must be documented.
- R02 (must): Recovery procedures must be tested on a defined cadence; test results must evidence meeting objectives.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical systems are deployed, ecovery expectations are defined or changed, DR plans are created or updated, or ecovery tests are scheduled or performed.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRO-01 — Design for sustainable scale

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The customer database has defined RTO of 4 hours and RPO of 1 hour. A DR plan exists and is tested semi-annually; the last test (2024-02-15) validated recovery to the standby site within 3.5 hours. Test results are documented and gaps (e.g., DNS failover timing) were remediated. Evidence includes the DR plan and test completion records.

**Non-Compliant Example:** A payment gateway has no documented recovery expectations. A DR test has not been run in three years. When a regional outage occurs, the team discovers that the backup restore procedure is outdated and fails; recovery takes 18 hours instead of the expected 4. Business continuity commitments are breached. No evidence of recovery testing exists.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical systems are deployed; recovery expectations are defined or changed; DR plans are created or updated; or recovery tests are scheduled or performed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

DR plan exists; tests performed at defined cadence for critical tiers

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CP-2** (NIST) -- CP-2 Contingency Plan -- Requires contingency planning aligned to mission/business; supports DR/BCP standards.
- **NIST800-53r5-CP-4** (NIST) -- CP-4 Contingency Plan Testing -- Requires testing/exercising contingency plans; supports DR testing evidence.
- **ISO27002-2022-8.13** (ISO) -- Control 8.13 (Information backup) -- Backup expectations to support availability and recovery; supports backup/restore standards.
- **COBIT2019-DSS04** (COBIT) -- DSS04 Managed Continuity -- Establishes and maintains a business continuity plan enabling timely recovery; supports backup/restore, DR testing, and vendor continuity expectations.
- **ITIL4-SACM** (ITIL) -- Service Continuity Management practice -- Ensures service availability and performance are maintained at sufficient levels in the event of a disaster; supports DR, backup/restore, and vendor continuity.
- **NISTCSF2-RC.RP** (NIST) -- RC.RP — Incident Recovery Plan Execution -- Restoration activities are performed to ensure operational availability; supports recovery expectations, backup/restore, and DR testing.
- **NISTCSF2-PR.IR** (NIST) -- PR.IR — Technology Infrastructure Resilience -- Manages security architectures to protect asset confidentiality, integrity, and availability and organizational resilience; supports safe failure, recovery, and retry.
- **ISO20000-1-2018** (ISO) -- ISO/IEC 20000-1:2018 -- Requirements for an organization to establish, implement, maintain, and continually improve a service management system (SMS); supports service tiering, incident management, change procedures, and continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |

#### 5.2.2 Related Standard

- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-03 — Critical systems must have incident response readiness
- OPS-12 — Operational documentation should be discoverable for critical services
- PLAT-05 — Backup and restore must be implemented for critical tiers
- VEND-10 — Vendor continuity expectations should exist for critical services

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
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
