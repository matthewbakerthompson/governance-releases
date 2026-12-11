---
standard_id: PLAT-01
title: "Hosting model and provider must be declared for systems"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-03, SRO-01]
related_standards: [APP-01, OPS-01, PLAT-02, GOV-10, VEND-01]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-BAI09, ITIL4-ITAM, NISTCSF2-ID.AM]
required_fields: [systems.hosting, systems.provider]
evidence_types: [ReferenceId]
verification_summary: "Presence checks for all active systems"
---
# PLAT-01 - Hosting model and provider must be declared for systems
## 1. Standard Statements

- R01 (must): Hosting model and provider must be recorded in the systems catalog for each system.
- R02 (must): Changes to hosting model or provider must be reflected in the catalog before or at deployment.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when new systems are registered, systems are deployed or migrated, or hosting or provider changes.

This standard exists to operationalize the following architectural principles:

- SRC-03 — Favor consistent approaches across the enterprise
- SRO-01 — Design for sustainable scale

Teams can accelerate compliance by adopting approved patterns:

- PAT-004 — Cloud-Native Deployment Pattern

### 2.2 Practical Examples

**Compliant Example:** The customer-facing web application has `hosting: cloud` and `provider: AWS` in the systems catalog. Cost allocation tags align with the record. When a compliance audit asks where regulated data resides, the answer is discoverable. A provider outage triggers the correct escalation path.

**Non-Compliant Example:** A reporting service was migrated from on-premises to Azure six months ago. The systems catalog still shows the old hosting model. Cost reports misallocate spend. During a cloud provider incident, the wrong team is contacted because the catalog is stale.

## 3. Applicability

This standard applies to all systems in the enterprise portfolio. It applies when: new systems are registered; systems are deployed or migrated; or hosting or provider changes. Compliance is required at intake and whenever hosting or provider metadata changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks for all active systems

### Required metadata fields

- `systems.hosting`
- `systems.provider`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.
- **ITIL4-ITAM** (ITIL) -- IT Asset Management practice -- Plans and manages the lifecycle of IT assets to maximize value and control cost and risk; supports ownership, inventory, lifecycle states, and retirement.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |

#### 5.2.2 Related Standard

- APP-01 — Application ownership must be defined
- OPS-01 — Critical systems must have service tiering and operational ownership
- PLAT-02 — Platform dependencies must be explicit
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- VEND-01 — External services must be identified and owned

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
