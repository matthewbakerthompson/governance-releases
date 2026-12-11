---
standard_id: INT-01
title: "Interfaces must be inventoried and owned"
domain: "Integration & Interface"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-04, SRC-03]
related_standards: [APP-06, INT-02, INT-06, GOV-10, VEND-01]
reference_ids: [TOGAF10-EA-GOV, ISO42010-2022, COBIT2019-BAI09, ITIL4-ITAM, NISTCSF2-ID.AM, DMBOK2-DII]
required_fields: [interfaces.interface_id, interfaces.from_system, interfaces.to_system, interfaces.owner_org_id, interfaces.status]
evidence_types: [ReferenceId]
verification_summary: "Presence checks; optional endpoint system existence check"
---
# INT-01 - Interfaces must be inventoried and owned
## 1. Standard Statements

- R01 (must): Every interface must be recorded in the integration catalog with owner assigned; records must be complete.
- R02 (must): Ownership must be discoverable and updated when integration responsibility changes.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-04 — Align architecture to how the organization operates
- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The payment gateway integration is recorded in the integration catalog with interface_id, from_system, to_system, owner_org_id, and status. The Payments team is listed as owner. When a schema change is proposed, stakeholders know who to contact. During an incident, escalation paths are clear.

**Non-Compliant Example:** A legacy batch feed runs nightly between the ERP and a data warehouse. No interface record exists. When the feed fails, no one knows who owns it. Security cannot assess it for classification. The integration is excluded from retirement planning because it was never inventoried.

## 3. Applicability

This standard applies to all interfaces and integrations in the enterprise. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for any change that introduces or alters an integration.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks; optional endpoint system existence check

### Required metadata fields

- `interfaces.interface_id`
- `interfaces.from_system`
- `interfaces.to_system`
- `interfaces.owner_org_id`
- `interfaces.status`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.
- **ITIL4-ITAM** (ITIL) -- IT Asset Management practice -- Plans and manages the lifecycle of IT assets to maximize value and control cost and risk; supports ownership, inventory, lifecycle states, and retirement.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.
- **DMBOK2-DII** (DAMA) -- Ch. 8 — Data Integration and Interoperability -- Defines practices for moving and consolidating data across systems; supports intentional data movement, interface contracts, and integration inventory.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-04** | Business & Strategy Alignment | Align architecture to how the organization operates |
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- APP-06 — Application dependencies must be explicit
- INT-02 — Interfaces must declare protocol frequency and direction
- INT-06 — Integrations must be observable
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- VEND-01 — External services must be identified and owned

#### 5.2.3 Satisfied by Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-018 — Contact Center Integration Through the Servicing Gateway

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
