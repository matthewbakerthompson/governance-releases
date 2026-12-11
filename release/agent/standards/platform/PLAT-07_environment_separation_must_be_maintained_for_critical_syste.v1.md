---
standard_id: PLAT-07
title: "Environment separation must be maintained for critical systems"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01, SRO-02]
related_standards: [DATA-02, SEC-06, SEC-11, APP-09, PLAT-01]
reference_ids: [NIST800-53r5-CM-6, COBIT2019-BAI10, NISTCSF2-PR.PS]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Environment separation approach documented for critical systems"
---
# PLAT-07 - Environment separation must be maintained for critical systems
## 1. Standard Statements

- R01 (must): Logical separation between production and non-production must be implemented for critical systems; controls must be documented.
- R02 (must): Separation controls must be verified during deployment and reviewed when environment topology changes.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-004 — Cloud-Native Deployment Pattern

### 2.2 Practical Examples

**Compliant Example:** Production uses separate networks, credentials, and data stores from staging and dev. Access controls prevent cross-environment access. Deployment verification confirms separation. A staging bug cannot affect production. Evidence is available for audit.

**Non-Compliant Example:** Production and staging share a database with different schemas. A deployment script targets the wrong environment. Production data is corrupted. Separation was inadequate; the blast radius included live customer data.

## 3. Applicability

This standard applies to critical systems across development, test, staging, and production environments. It applies when environment architecture is defined, access boundaries are changed, or release paths are updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Environment separation approach documented for critical systems

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CM-6** (NIST) -- CM-6 Configuration Settings -- Requires establishing/documenting/implementing secure configuration settings and managing deviations.
- **COBIT2019-BAI10** (COBIT) -- BAI10 Managed Configuration -- Defines and maintains descriptions and relationships of IT resources; supports configuration management, baselines, and environment separation.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-11 — Regulated data should not be used in non-production without controls
- APP-09 — Application lifecycle states must be managed
- PLAT-01 — Hosting model and provider must be declared for systems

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
