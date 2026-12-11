---
standard_id: OPS-11
title: "Release and operational change procedures should support safe rollback"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-CHANGE]
derived_principles: [SRO-04, SRO-02]
related_standards: [APP-05, GOV-09, OPS-05, OPS-10, PLAT-03]
reference_ids: [NIST800-53r5-CM-3, NIST800-53r5-SA-10, COBIT2019-BAI06, ITIL4-CHG, ITIL4-REL, ISO20000-1-2018]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Rollback strategy exists for critical services"
---
# OPS-11 - Release and operational change procedures should support safe rollback
## 1. Standard Statements

- R01 (should): Release and change procedures should include rollback capability for critical systems; procedures should be documented.
- R02 (should): Rollback procedures should be tested for high-risk releases; test outcomes should be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical services are deployed, elease or change procedures are established or modified, or high-risk releases are planned.

This standard exists to operationalize the following architectural principles:

- SRO-04 — Prefer automation over manual intervention
- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The CRM release pipeline supports one-click rollback to the previous version; deployment is immutable and versioned. A high-risk database migration had a documented rollback procedure and was tested in staging before production. When a recent deployment caused errors, rollback was executed in 8 minutes. Evidence includes rollback runbook and test records.

**Non-Compliant Example:** A billing system deployment has no rollback procedure; reversing a bad release requires manual database restore and manual steps that take 2+ hours. A schema change was deployed without testing rollback; when it failed, the team had to rebuild from backup. No rollback strategy exists for critical services.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical services are deployed; release or change procedures are established or modified; or high-risk releases are planned.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Rollback strategy exists for critical services

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CM-3** (NIST) -- CM-3 Configuration Change Control -- Manages configuration changes through approval, documentation, and impact consideration; supports controlled release and rollback practices.
- **NIST800-53r5-SA-10** (NIST) -- SA-10 Developer Configuration Management -- Requires configuration management across lifecycle phases (design through disposal) and tracking authorized changes.
- **COBIT2019-BAI06** (COBIT) -- BAI06 Managed IT Changes -- Manages all IT changes in a controlled manner to minimize disruption; supports change enablement, versioning, and release governance.
- **ITIL4-CHG** (ITIL) -- Change Enablement practice -- Maximizes successful service and product changes by managing risk, authorizing changes, and managing the change schedule; supports change governance and standards evaluation.
- **ITIL4-REL** (ITIL) -- Release Management practice -- Makes new and changed services and features available for use in a controlled manner; supports automated and traceable release procedures.
- **ISO20000-1-2018** (ISO) -- ISO/IEC 20000-1:2018 -- Requirements for an organization to establish, implement, maintain, and continually improve a service management system (SMS); supports service tiering, incident management, change procedures, and continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-04** | Scalability, Resilience & Operability | Prefer automation over manual intervention |
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- APP-05 — Applications must be designed to support change
- GOV-09 — Standards evaluation should be packaged by change type
- OPS-05 — Operational changes must be automated and traceable
- OPS-10 — Post-incident reviews should be performed for high-impact incidents
- PLAT-03 — Configuration management must be used for platform components

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-017 — Model Lifecycle and Decision Explainability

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
