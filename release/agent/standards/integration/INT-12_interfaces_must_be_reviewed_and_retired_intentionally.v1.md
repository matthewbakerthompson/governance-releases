---
standard_id: INT-12
title: "Interfaces must be reviewed and retired intentionally"
domain: "Integration & Interface"
togaf_domain: "Application Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-03, DEA-04]
related_standards: [APP-09, GOV-10, INT-01, INT-07, VEND-05]
reference_ids: [TOGAF10-EA-GOV, ISO19770-1-2017, COBIT2019-BAI09, ITIL4-ITAM, NISTCSF2-ID.AM]
required_fields: [interfaces.status, interfaces.last_reviewed]
evidence_types: [ReferenceId, Attestation]
verification_summary: "Status present; stale reviews identified for critical/active interfaces"
---
# INT-12 - Interfaces must be reviewed and retired intentionally
## 1. Standard Statements

- R01 (must): Lifecycle status must be recorded for each interface; interfaces must be reviewed on a defined cadence.
- R02 (must): Unused or deprecated interfaces must have a retirement plan with owner, timeline, and consumer notification.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRC-03 — Favor consistent approaches across the enterprise
- DEA-04 — Design for responsible data use over time

Teams can accelerate compliance by adopting approved patterns:

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation

### 2.2 Practical Examples

**Compliant Example:** The integration catalog shows status and last_reviewed for each interface. A quarterly review identifies unused interfaces; one is retired with a documented deprecation window. Critical interfaces are reviewed annually. The catalog reflects current state.

**Non-Compliant Example:** An interface was deprecated three years ago but no one retired it. It still runs, unpatched. A vulnerability is discovered. The interface has no owner or review record. Retirement was never planned or executed; the system remains in the attack surface.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Status present; stale reviews identified for critical/active interfaces

### Required metadata fields

- `interfaces.status`
- `interfaces.last_reviewed`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **ISO19770-1-2017** (ISO) -- ISO/IEC 19770-1:2017 -- IT asset lifecycle management (acquisition through retirement/disposal); supports APP-09 lifecycle management expectations.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.
- **ITIL4-ITAM** (ITIL) -- IT Asset Management practice -- Plans and manages the lifecycle of IT assets to maximize value and control cost and risk; supports ownership, inventory, lifecycle states, and retirement.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |

#### 5.2.2 Related Standard

- APP-09 — Application lifecycle states must be managed
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- INT-01 — Interfaces must be inventoried and owned
- INT-07 — Interface changes must be versioned and communicated
- VEND-05 — Exit plans must exist for critical external dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation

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
