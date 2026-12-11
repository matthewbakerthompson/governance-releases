---
standard_id: APP-01
title: "Application ownership must be defined"
domain: "Application Architecture"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-04]
related_standards: [APP-02, APP-06, APP-09, GOV-10, GOV-12]
reference_ids: [TOGAF10-EA-GOV, ISO42010-2022, COBIT2019-BAI09, ITIL4-ITAM, NISTCSF2-ID.AM, NISTCSF2-GV.RR]
required_fields: [systems.owner_org_id]
evidence_types: [ReferenceId]
verification_summary: "Presence check on systems.owner_org_id"
---
# APP-01 - Application ownership must be defined
## 1. Standard Statements

- R01 (must): `owner_org_id` must be populated in the systems catalog for every application.
- R02 (must): Ownership metadata must be discoverable and kept current when teams or responsibilities change.

## 2. Purpose

### 2.1 Understanding This Standard

Application Architecture standards establish expectations for how applications are designed, owned, and managed within the enterprise portfolio.

Teams encounter this standard when new applications are registered, existing applications undergo significant change, or ownership and dependency records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-04 — Align architecture to how the organization operates

Teams can accelerate compliance by adopting approved patterns:

- PAT-009 — Application Modernization Baseline Pattern
- PAT-016 — Customer Communications Generation and Archive

### 2.2 Practical Examples

**Compliant Example:** The CRM application has a clearly documented owning team (Sales Engineering) and a named technical owner in the architecture catalog, both discoverable via the org directory. When questions arise about the system's roadmap or an integration request comes in, there is no ambiguity about who to contact.

**Non-Compliant Example:** An internally-built scheduling tool has been running for three years, but the original developer has left the organization. No ownership record exists in the systems catalog. When the tool breaks during a critical business cycle, escalation takes days because no one knows who is responsible for maintaining it. This gap in ownership also means security patches and dependency updates have gone unmanaged.

## 3. Applicability

This standard applies to all applications in the enterprise portfolio. It applies when: new applications are registered; existing applications undergo significant change; or ownership and dependency records are updated. Compliance is required at the time of first intake for any change that touches the application catalog.

### 3.1 Exceptions and Considerations

Exception requests for this standard must be submitted through the ARB waiver process. Because this is a key control, any exception requires explicit approval and a documented remediation timeline. Waivers are time-boxed and must include:

1. Justification for why ownership cannot currently be defined
2. A named interim contact who will serve as the escalation point
3. A remediation plan with a target date for full compliance

## 4. Verification & Evidence

### How compliance is verified

Presence check on `systems.owner_org_id`. This check runs automatically during standards evaluation; missing or incomplete values will be flagged for remediation.

### Required metadata fields

- `systems.owner_org_id`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.
- **ITIL4-ITAM** (ITIL) -- IT Asset Management practice -- Plans and manages the lifecycle of IT assets to maximize value and control cost and risk; supports ownership, inventory, lifecycle states, and retirement.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.
- **NISTCSF2-GV.RR** (NIST) -- GV.RR — Roles, Responsibilities, and Authorities -- Establishes and communicates cybersecurity roles, responsibilities, and authorities; supports ownership, stewardship, and accountability standards.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-04** | Business & Strategy Alignment | Align architecture to how the organization operates |

#### 5.2.2 Related Standard

- APP-02 — Applications must have a defined purpose and scope
- APP-06 — Application dependencies must be explicit
- APP-09 — Application lifecycle states must be managed
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- GOV-12 — Standards ownership and maintenance responsibilities must be explicit

#### 5.2.3 Satisfied by Patterns

- PAT-009 — Application Modernization Baseline Pattern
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
