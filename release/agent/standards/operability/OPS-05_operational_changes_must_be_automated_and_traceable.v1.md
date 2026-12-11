---
standard_id: OPS-05
title: "Operational changes must be automated and traceable"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-CHANGE]
derived_principles: [SRO-04, SRD-03]
related_standards: [APP-05, GOV-08, GOV-09, OPS-11, PLAT-03]
reference_ids: [NIST800-53r5-SA-10, ISO27002-2022-8.9, COBIT2019-BAI06, COBIT2019-BAI10, ITIL4-CHG, ITIL4-REL, ISO20000-1-2018]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "CI/CD or change tracking exists; approvals recorded where required"
---
# OPS-05 - Operational changes must be automated and traceable
## 1. Standard Statements

- R01 (must): Deployments and configuration changes must be traceable (e.g., change ticket, pipeline run); automation is preferred for critical services.
- R02 (must): Manual changes must be documented with justification and approver; records must be retained for audit.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical services are deployed, deployment or change procedures are established or modified, or manual changes are performed in production.

This standard exists to operationalize the following architectural principles:

- SRO-04 — Prefer automation over manual intervention
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The CRM application is deployed via a CI/CD pipeline; every commit is traceable to a deployment, and approvals are recorded in the change management tool. A rare manual change to a production database was documented with justification and approval reference. Evidence includes pipeline history, change tickets, and approval logs for the last 90 days.

**Non-Compliant Example:** A team deploys the billing service by manually copying files to servers and running scripts. No change tracking exists; when a deployment causes an outage, the team cannot determine which change introduced the defect. A manual hotfix was applied without documentation. Auditors find no evidence of traceable deployment or approval for production changes.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical services are deployed; deployment or change procedures are established or modified; or manual changes are performed in production.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

CI/CD or change tracking exists; approvals recorded where required

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SA-10** (NIST) -- SA-10 Developer Configuration Management -- Requires configuration management across lifecycle phases (design through disposal) and tracking authorized changes.
- **ISO27002-2022-8.9** (ISO) -- Control 8.9 (Configuration management) -- Configuration management expectations; supports APP-04.
- **COBIT2019-BAI06** (COBIT) -- BAI06 Managed IT Changes -- Manages all IT changes in a controlled manner to minimize disruption; supports change enablement, versioning, and release governance.
- **COBIT2019-BAI10** (COBIT) -- BAI10 Managed Configuration -- Defines and maintains descriptions and relationships of IT resources; supports configuration management, baselines, and environment separation.
- **ITIL4-CHG** (ITIL) -- Change Enablement practice -- Maximizes successful service and product changes by managing risk, authorizing changes, and managing the change schedule; supports change governance and standards evaluation.
- **ITIL4-REL** (ITIL) -- Release Management practice -- Makes new and changed services and features available for use in a controlled manner; supports automated and traceable release procedures.
- **ISO20000-1-2018** (ISO) -- ISO/IEC 20000-1:2018 -- Requirements for an organization to establish, implement, maintain, and continually improve a service management system (SMS); supports service tiering, incident management, change procedures, and continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-04** | Scalability, Resilience & Operability | Prefer automation over manual intervention |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- APP-05 — Applications must be designed to support change
- GOV-08 — Significant decisions should be recorded and discoverable
- GOV-09 — Standards evaluation should be packaged by change type
- OPS-11 — Release and operational change procedures should support safe rollback
- PLAT-03 — Configuration management must be used for platform components

#### 5.2.3 Satisfied by Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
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
