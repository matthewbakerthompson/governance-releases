---
standard_id: GOV-01
title: "Eligible changes must undergo standards evaluation"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-03, BSA-04]
related_standards: [GOV-02, GOV-03, GOV-07, GOV-09, GOV-12]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO03, COBIT2019-BAI06, ITIL4-ARCH, ITIL4-CHG, NISTCSF2-GV.OC, ISO38500-2024]
required_fields: []
evidence_types: [ReferenceId]
verification_summary: "Evaluation record exists for eligible changes"
---
# GOV-01 - Eligible changes must undergo standards evaluation
## 1. Standard Statements

- R01 (must): Standards evaluation must be performed at intake for all eligible changes; the evaluation outcome and whether permitting is required must be recorded.
- R02 (must): Evaluation outcomes must be traceable to the originating change request and retained for audit.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when changes are submitted for intake, new systems or significant modifications are proposed, or governance records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-03 — Make trade-offs explicit
- BSA-04 — Align architecture to how the organization operates

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** A team submits a change to add a new API integration. The intake process runs standards evaluation; the system records a pass on every applicable key control because all required metadata is present. The evaluation record is linked to the change ticket. An auditor can trace the decision back to the request.

**Non-Compliant Example:** A team deploys a new microservice without going through intake. No evaluation record exists. During a compliance audit, the gap is discovered—the system was never assessed against platform, security, or integration standards. Remediation requires retroactive evaluation and potential rework.

## 3. Applicability

This standard applies to all eligible changes in the enterprise change pipeline. It applies when: changes are submitted for intake; new systems or significant modifications are proposed; or governance records are updated. Compliance is required at the point of intake before any change proceeds.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Evaluation record exists for eligible changes

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **COBIT2019-BAI06** (COBIT) -- BAI06 Managed IT Changes -- Manages all IT changes in a controlled manner to minimize disruption; supports change enablement, versioning, and release governance.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.
- **ITIL4-CHG** (ITIL) -- Change Enablement practice -- Maximizes successful service and product changes by managing risk, authorizing changes, and managing the change schedule; supports change governance and standards evaluation.
- **NISTCSF2-GV.OC** (NIST) -- GV.OC — Organizational Context -- Understanding the organization's mission, stakeholder expectations, and dependencies to inform risk management decisions; supports governance context and standards ownership.
- **ISO38500-2024** (ISO) -- ISO/IEC 38500:2024 -- Provides principles for effective, efficient, and acceptable use of IT; establishes a framework for governance of IT covering evaluation, direction, and monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |
| **BSA-04** | Business & Strategy Alignment | Align architecture to how the organization operates |

#### 5.2.2 Related Standard

- GOV-02 — Permitting must be used when deviations are required
- GOV-03 — Waivers must be explicit approved and time-boxed
- GOV-07 — Eligible work should prefer approved patterns
- GOV-09 — Standards evaluation should be packaged by change type
- GOV-12 — Standards ownership and maintenance responsibilities must be explicit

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
