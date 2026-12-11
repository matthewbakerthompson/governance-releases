---
standard_id: GOV-02
title: "Permitting must be used when deviations are required"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-03]
related_standards: [GOV-01, GOV-03, GOV-04, GOV-11, SEC-05]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO03, ITIL4-ARCH, ITIL4-CHG, NISTCSF2-GV.RM, ISO38500-2024]
required_fields: []
evidence_types: [ReferenceId]
verification_summary: "Permit record exists when required; waiver recorded if used"
---
# GOV-02 - Permitting must be used when deviations are required
## 1. Standard Statements

- R01 (must): Changes that fail gating standards must be routed to ARB permitting before proceeding.
- R02 (must): Permitting decisions must be documented with rationale, conditions, and remediation timelines; records must be retained.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-03 — Make trade-offs explicit

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** A team's change fails the hosting declaration gate because the target platform is not yet in the catalog. The change is routed to the ARB. A permit is issued with rationale, a condition to update the catalog within 30 days, and a remediation date. The permit record is linked to the change ticket.

**Non-Compliant Example:** A team bypasses intake when their change fails a gate. They deploy anyway, assuming the gap is minor. During an audit, the deviation is discovered with no permit record. The change must be retroactively reviewed, and the team may need to remediate or roll back.

## 3. Applicability

This standard applies when changes fail key controls or require deviation from standards. It applies at the point of standards evaluation when a change is routed to permitting. Compliance is required before any permitted deviation proceeds.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Permit record exists when required; waiver recorded if used

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.
- **ITIL4-CHG** (ITIL) -- Change Enablement practice -- Maximizes successful service and product changes by managing risk, authorizing changes, and managing the change schedule; supports change governance and standards evaluation.
- **NISTCSF2-GV.RM** (NIST) -- GV.RM — Risk Management Strategy -- Establishes and communicates the organization's risk management priorities, constraints, and appetite; supports permitting, waivers, and risk-based gating.
- **ISO38500-2024** (ISO) -- ISO/IEC 38500:2024 -- Provides principles for effective, efficient, and acceptable use of IT; establishes a framework for governance of IT covering evaluation, direction, and monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |

#### 5.2.2 Related Standard

- GOV-01 — Eligible changes must undergo standards evaluation
- GOV-03 — Waivers must be explicit approved and time-boxed
- GOV-04 — Governance evidence must be retained for auditability
- GOV-11 — Exceptions must be recorded in a centralized register
- SEC-05 — Threat modeling or risk assessment must be performed for high-impact changes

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
