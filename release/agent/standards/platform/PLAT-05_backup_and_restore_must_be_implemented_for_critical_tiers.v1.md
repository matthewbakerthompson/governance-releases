---
standard_id: PLAT-05
title: "Backup and restore must be implemented for critical tiers"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, DEA-04]
related_standards: [OPS-01, OPS-04, OPS-12, PLAT-07, VEND-10]
reference_ids: [ISO27002-2022-8.13, NIST800-53r5-CP-2, COBIT2019-DSS04, ITIL4-SACM, NISTCSF2-RC.RP, NISTCSF2-PR.IR]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "Backup policy + restore testing evidence exists"
---
# PLAT-05 - Backup and restore must be implemented for critical tiers
## 1. Standard Statements

- R01 (must): Backup and restore must be implemented for critical tiers; procedures must align with documented recovery expectations.
- R02 (must): Restore procedures must be tested on a defined cadence; test results must evidence recovery capability.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- DEA-04 — Design for responsible data use over time

Teams can accelerate compliance by adopting approved patterns:

- PAT-004 — Cloud-Native Deployment Pattern
- PAT-015 — Payment Capture, Posting and Returns

### 2.2 Practical Examples

**Compliant Example:** The payments database has a backup policy with RPO/RTO. Restore is tested quarterly; the last test completed successfully. Evidence of the test is retained. When corruption occurs, the team restores from backup with confidence. Recovery meets documented expectations.

**Non-Compliant Example:** Backups run but have never been tested. A ransomware event requires restore. The backup is corrupted or incomplete. Recovery takes days instead of hours. The organization learns too late that the backup strategy was inadequate.

## 3. Applicability

This standard applies to critical-tier systems and their supporting data stores. It applies when backup policies are defined, recovery processes are tested, or recovery objectives change.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Backup policy + restore testing evidence exists

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-8.13** (ISO) -- Control 8.13 (Information backup) -- Backup expectations to support availability and recovery; supports backup/restore standards.
- **NIST800-53r5-CP-2** (NIST) -- CP-2 Contingency Plan -- Requires contingency planning aligned to mission/business; supports DR/BCP standards.
- **COBIT2019-DSS04** (COBIT) -- DSS04 Managed Continuity -- Establishes and maintains a business continuity plan enabling timely recovery; supports backup/restore, DR testing, and vendor continuity expectations.
- **ITIL4-SACM** (ITIL) -- Service Continuity Management practice -- Ensures service availability and performance are maintained at sufficient levels in the event of a disaster; supports DR, backup/restore, and vendor continuity.
- **NISTCSF2-RC.RP** (NIST) -- RC.RP — Incident Recovery Plan Execution -- Restoration activities are performed to ensure operational availability; supports recovery expectations, backup/restore, and DR testing.
- **NISTCSF2-PR.IR** (NIST) -- PR.IR — Technology Infrastructure Resilience -- Manages security architectures to protect asset confidentiality, integrity, and availability and organizational resilience; supports safe failure, recovery, and retry.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |

#### 5.2.2 Related Standard

- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-04 — Critical systems must meet recovery expectations
- OPS-12 — Operational documentation should be discoverable for critical services
- PLAT-07 — Environment separation must be maintained for critical systems
- VEND-10 — Vendor continuity expectations should exist for critical services

#### 5.2.3 Satisfied by Patterns

- PAT-004 — Cloud-Native Deployment Pattern
- PAT-015 — Payment Capture, Posting and Returns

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
