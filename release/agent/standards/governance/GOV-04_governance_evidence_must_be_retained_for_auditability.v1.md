---
standard_id: GOV-04
title: "Governance evidence must be retained for auditability"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-02, SRD-03]
related_standards: [GOV-03, GOV-06, GOV-08, GOV-10, SEC-07]
reference_ids: [NIST800-53r5-AU-2, NIST800-53r5-AU-6, ISO15489-1-2016, COBIT2019-MEA01, DMBOK2-DCM, NISTCSF2-GV.OC, ISO38500-2024]
required_fields: []
evidence_types: [Link, ReferenceId]
verification_summary: "Evidence retention policy exists; artifacts retrievable"
---
# GOV-04 - Governance evidence must be retained for auditability
## 1. Standard Statements

- R01 (must): Governance and compliance evidence must be retained per defined retention periods for audit and learning.
- R02 (must): Evidence must be indexed and retrievable within the required timeframe; retrieval capability must be verified periodically.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when evidence is created, etention policies are defined, or audits or reviews are conducted.

This standard exists to operationalize the following architectural principles:

- DEA-02 — Ensure data is understandable, discoverable, and traceable
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** Evaluation records, permit decisions, and waiver approvals are stored in a governance system with retention rules. An auditor requests evidence for a change from 18 months ago. The records are retrieved within the SLA. Post-incident reviews use historical evidence to identify patterns.

**Non-Compliant Example:** A team stores evaluation outcomes in a shared drive with no retention policy. After a reorg, the drive is purged. An audit cannot verify that a critical change was evaluated. The organization cannot demonstrate compliance for the period.

## 3. Applicability

This standard applies to all governance and compliance evidence. It applies when: evidence is created; retention policies are defined; or audits or reviews are conducted. Compliance is required for evidence supporting standards evaluation, permitting, and waivers.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Evidence retention policy exists; artifacts retrievable

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-AU-2** (NIST) -- AU-2 Event Logging -- Defines requirements to identify/select events to log and review/update logging needs.
- **NIST800-53r5-AU-6** (NIST) -- AU-6 Audit Record Review Analysis and Reporting -- Requires regular review/analysis/reporting of audit records; supports monitoring/alerting expectations.
- **ISO15489-1-2016** (ISO) -- ISO 15489-1:2016 -- Records management principles covering retention/disposition responsibilities; supports DATA-08.
- **COBIT2019-MEA01** (COBIT) -- MEA01 Managed Performance and Conformance Monitoring -- Monitors processes and services for conformance to performance standards; supports continuous compliance verification, evidence retention, and measurable standards.
- **DMBOK2-DCM** (DAMA) -- Ch. 9 — Document and Content Management -- Defines practices for managing the lifecycle of documents, records, and unstructured content; supports retention, evidence, versioning, and discoverability.
- **NISTCSF2-GV.OC** (NIST) -- GV.OC — Organizational Context -- Understanding the organization's mission, stakeholder expectations, and dependencies to inform risk management decisions; supports governance context and standards ownership.
- **ISO38500-2024** (ISO) -- ISO/IEC 38500:2024 -- Provides principles for effective, efficient, and acceptable use of IT; establishes a framework for governance of IT covering evaluation, direction, and monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- GOV-03 — Waivers must be explicit approved and time-boxed
- GOV-06 — Standards compliance should be measurable
- GOV-08 — Significant decisions should be recorded and discoverable
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- SEC-07 — Security logging and audit trails must support investigation for critical assets

#### 5.2.3 Satisfied by Patterns

- PAT-012 — Governance & Compliance Baseline Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-016 — Customer Communications Generation and Archive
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
