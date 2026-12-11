---
standard_id: GOV-06
title: "Standards compliance should be measurable"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-03]
related_standards: [GOV-01, GOV-04, GOV-05, GOV-09, OPS-06]
reference_ids: [TOGAF10-EA-GOV, NIST800-53r5-CA-7, COBIT2019-MEA01, ITIL4-ARCH, ISO38500-2024]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Compliance KPIs exist and are reviewed"
---
# GOV-06 - Standards compliance should be measurable
## 1. Standard Statements

- R01 (should): Compliance metrics should be defined per standard and tracked; results should be reportable.
- R02 (should): Trends should be reviewed to improve patterns and reduce governance friction; findings should inform standards maintenance.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when compliance reporting is established or revised, KPIs are defined for standards evaluation, or governance process improvements are planned.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** The Architecture Review Board tracks compliance KPIs monthly: 78% of changes clear standards evaluation, 12% require permitting, and 10% receive waivers. The exception register shows a declining trend in repeat waiver requests for the same standard. EA uses this data to package a new "microservice deployment" evaluation pack, reducing permitting friction for a common change type. Dashboard evidence is retained for audit.

**Non-Compliant Example:** The ARB processes permit and waiver requests but does not aggregate or report compliance metrics. Leadership cannot determine whether governance is improving or which standards cause the most friction. A pattern that would eliminate 40% of permitting requests is never identified because there is no data on change-type distribution. Auditors find no evidence of compliance trend analysis.

## 3. Applicability

This standard applies to Governance / Risk assets and changes. Compliance is required when: compliance reporting is established or revised; KPIs are defined for standards evaluation; or governance process improvements are planned.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Compliance KPIs exist and are reviewed

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **NIST800-53r5-CA-7** (NIST) -- CA-7 Continuous Monitoring -- Requires continuous monitoring strategy and ongoing assessment of controls; supports ongoing compliance verification.
- **COBIT2019-MEA01** (COBIT) -- MEA01 Managed Performance and Conformance Monitoring -- Monitors processes and services for conformance to performance standards; supports continuous compliance verification, evidence retention, and measurable standards.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.
- **ISO38500-2024** (ISO) -- ISO/IEC 38500:2024 -- Provides principles for effective, efficient, and acceptable use of IT; establishes a framework for governance of IT covering evaluation, direction, and monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- GOV-01 — Eligible changes must undergo standards evaluation
- GOV-04 — Governance evidence must be retained for auditability
- GOV-05 — Standards and reference catalogs must be versioned and reviewed
- GOV-09 — Standards evaluation should be packaged by change type
- OPS-06 — Compliance verification should be continuous for critical assets

#### 5.2.3 Satisfied by Patterns

- PAT-012 — Governance & Compliance Baseline Pattern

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
