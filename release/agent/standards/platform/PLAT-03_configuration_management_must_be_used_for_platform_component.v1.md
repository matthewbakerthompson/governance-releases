---
standard_id: PLAT-03
title: "Configuration management must be used for platform components"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-04, SRD-01]
related_standards: [APP-04, APP-05, OPS-05, OPS-11, PLAT-11]
reference_ids: [ISO27002-2022-8.9, NIST800-53r5-CM-6, COBIT2019-BAI10, ITIL4-SCM, NISTCSF2-PR.PS]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "IaC/config management approach exists"
---
# PLAT-03 - Configuration management must be used for platform components
## 1. Standard Statements

- R01 (must): Configuration must be managed via configuration management (IaC, config service); drift must be detectable and remediable.
- R02 (must): Configuration changes must be traceable and auditable; change history must be retained per retention policy.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-04 — Prefer automation over manual intervention
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-004 — Cloud-Native Deployment Pattern

### 2.2 Practical Examples

**Compliant Example:** Platform components are provisioned via Terraform; configuration is in version control. Drift detection runs weekly. A change is traced to a commit and author. Deployment to a new environment is reproducible. Evidence of the approach is available for audit.

**Non-Compliant Example:** Servers are configured manually. Two environments diverge; a bug appears in production but not staging. A security setting is changed ad hoc and not documented. An audit cannot verify configuration state or change history.

## 3. Applicability

This standard applies to platform components across production and non-production environments. It applies when configuration is created, updated, promoted, or audited.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

IaC/config management approach exists

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-8.9** (ISO) -- Control 8.9 (Configuration management) -- Configuration management expectations; supports APP-04.
- **NIST800-53r5-CM-6** (NIST) -- CM-6 Configuration Settings -- Requires establishing/documenting/implementing secure configuration settings and managing deviations.
- **COBIT2019-BAI10** (COBIT) -- BAI10 Managed Configuration -- Defines and maintains descriptions and relationships of IT resources; supports configuration management, baselines, and environment separation.
- **ITIL4-SCM** (ITIL) -- Service Configuration Management practice -- Ensures accurate and reliable information about configuration items and their relationships is available; supports configuration baselines and CMDB.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-04** | Scalability, Resilience & Operability | Prefer automation over manual intervention |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- APP-04 — Configuration must be externalized from application code
- APP-05 — Applications must be designed to support change
- OPS-05 — Operational changes must be automated and traceable
- OPS-11 — Release and operational change procedures should support safe rollback
- PLAT-11 — Standard platform baselines should be used for critical services

#### 5.2.3 Satisfied by Patterns

- PAT-004 — Cloud-Native Deployment Pattern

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
