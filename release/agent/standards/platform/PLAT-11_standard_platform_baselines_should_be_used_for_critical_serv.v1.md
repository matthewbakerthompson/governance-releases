---
standard_id: PLAT-11
title: "Standard platform baselines should be used for critical services"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-03]
related_standards: [PLAT-03, PLAT-06, PLAT-08, PLAT-12, OPS-01]
reference_ids: [NIST800-53r5-CM-2, NIST800-53r5-CM-8, COBIT2019-BAI10, ITIL4-SCM, NISTCSF2-PR.PS]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Platform baseline documented and adopted for critical services"
---
# PLAT-11 - Standard platform baselines should be used for critical services
## 1. Standard Statements

- R01 (should): Critical services should use approved standard baselines (images, runtimes) where available; baseline source should be documented.
- R02 (should): Deviations from standard baselines should be documented with justification and approved; deviations should be tracked.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-004 — Cloud-Native Deployment Pattern

### 2.2 Practical Examples

**Compliant Example:** Critical services use the approved container image baseline. A security patch is applied to the baseline; all services receive it via rebuild. Deviations are documented with justification. Support teams know the standard stack. Evidence of baseline adoption is available.

**Non-Compliant Example:** Each team builds custom images. A critical vulnerability is patched in the standard baseline but not in custom images. Patching requires 20 different image builds. Drift makes support and compliance difficult. Baseline adoption was never enforced.

## 3. Applicability

This standard applies to critical services deployed on enterprise platform infrastructure. It applies when baseline images, runtime profiles, or platform hardening standards are selected or updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Platform baseline documented and adopted for critical services

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CM-2** (NIST) -- CM-2 Baseline Configuration -- Establishes and maintains baseline configurations and inventories of system components; supports standard images/runtimes and configuration baselines.
- **NIST800-53r5-CM-8** (NIST) -- CM-8 System Component Inventory -- Maintains an inventory of system components to support security and lifecycle management; supports platform/runtime inventories.
- **COBIT2019-BAI10** (COBIT) -- BAI10 Managed Configuration -- Defines and maintains descriptions and relationships of IT resources; supports configuration management, baselines, and environment separation.
- **ITIL4-SCM** (ITIL) -- Service Configuration Management practice -- Ensures accurate and reliable information about configuration items and their relationships is available; supports configuration baselines and CMDB.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- PLAT-03 — Configuration management must be used for platform components
- PLAT-06 — Vulnerability monitoring and remediation expectations should exist
- PLAT-08 — Network boundaries and segmentation should be designed for risk
- PLAT-12 — Patch and vulnerability remediation expectations should be defined
- OPS-01 — Critical systems must have service tiering and operational ownership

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
