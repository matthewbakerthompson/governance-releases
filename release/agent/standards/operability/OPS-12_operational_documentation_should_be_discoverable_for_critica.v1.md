---
standard_id: OPS-12
title: "Operational documentation should be discoverable for critical services"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-03]
related_standards: [APP-01, OPS-02, OPS-03, OPS-04, GOV-04]
reference_ids: [NIST800-53r5-IR-8, NIST800-53r5-CP-2, COBIT2019-DSS01, DMBOK2-DCM]
required_fields: []
evidence_types: [Link]
verification_summary: "Runbook references exist and are current for critical services"
---
# OPS-12 - Operational documentation should be discoverable for critical services
## 1. Standard Statements

- R01 (should): Operational documentation (runbooks, escalation, dependencies) should be documented and discoverable for critical services.
- R02 (should): Documentation should be reviewed for accuracy when significant operational changes occur; review should be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Operability Reliability & Lifecycle standards establish expectations for how critical systems are operated, monitored, and supported.

Teams encounter this standard when new critical services are deployed, perational documentation is created or updated, or significant operational changes occur that affect runbooks or procedures.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-016 — Customer Communications Generation and Archive

### 2.2 Practical Examples

**Compliant Example:** The payment API has runbooks, escalation paths, and dependency notes in a central wiki linked from the asset catalog. Documentation was updated when a new dependency was added last quarter. On-call engineers can find and use the documentation during incidents. Evidence includes runbook links and review timestamps for the last 12 months.

**Non-Compliant Example:** A critical CRM has runbooks in a deprecated SharePoint folder that no one knows to check. Documentation is outdated; it references a retired monitoring tool. During an incident, responders rely on tribal knowledge. A new team member cannot find operational documentation. No review has occurred when significant changes were made.

## 3. Applicability

This standard applies to Operability Reliability & Lifecycle assets and changes. Compliance is required when: new critical services are deployed; operational documentation is created or updated; or significant operational changes occur that affect runbooks or procedures.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Runbook references exist and are current for critical services

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-IR-8** (NIST) -- IR-8 Incident Response Plan -- Requires incident response plan creation/maintenance/testing; supports runbook/IR plan evidence.
- **NIST800-53r5-CP-2** (NIST) -- CP-2 Contingency Plan -- Requires contingency planning aligned to mission/business; supports DR/BCP standards.
- **COBIT2019-DSS01** (COBIT) -- DSS01 Managed Operations -- Coordinates and executes operational procedures to deliver IT services; supports monitoring, logging, capacity planning, and operational documentation.
- **DMBOK2-DCM** (DAMA) -- Ch. 9 — Document and Content Management -- Defines practices for managing the lifecycle of documents, records, and unstructured content; supports retention, evidence, versioning, and discoverability.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- APP-01 — Application ownership must be defined
- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-03 — Critical systems must have incident response readiness
- OPS-04 — Critical systems must meet recovery expectations
- GOV-04 — Governance evidence must be retained for auditability

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-016 — Customer Communications Generation and Archive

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
