---
standard_id: APP-05
title: "Applications must be designed to support change"
domain: "Application Architecture"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-03, SRC-03]
related_standards: [APP-03, APP-04, APP-06, APP-07, APP-09]
reference_ids: [TOGAF10-EA-GOV, NIST800-53r5-CM-3, NIST800-53r5-SA-10, COBIT2019-APO03, COBIT2019-BAI03, ITIL4-ARCH]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Require change impact narrative for major changes"
---
# APP-05 - Applications must be designed to support change
## 1. Standard Statements

- R01 (must): Modular boundaries and interfaces must be documented for major changes to enable independent evolution.
- R02 (must): Change impact narratives must be produced when changes affect multiple components or consumers.

## 2. Purpose

### 2.1 Understanding This Standard

Application Architecture standards establish expectations for how applications are designed, owned, and managed within the enterprise portfolio.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-03 — Make trade-offs explicit
- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-009 — Application Modernization Baseline Pattern
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The billing service exposes a versioned API for invoice generation. The UI team can change presentation logic without touching billing. A change impact narrative documents which modules are affected when a new tax rule is added. Deployment boundaries are clear and changes can be rolled out incrementally.

**Non-Compliant Example:** A monolithic application has no documented module boundaries. Adding a new payment method requires changes across 15 files. A single change breaks unrelated features. Teams avoid touching the codebase due to unpredictable regression risk.

## 3. Applicability

This standard applies to all applications, especially when major changes introduce new capabilities or refactor existing ones. It applies at architecture review for new applications and significant refactors. Compliance is assessed during permitting for changes routed to permitting.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Require change impact narrative for major changes

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **NIST800-53r5-CM-3** (NIST) -- CM-3 Configuration Change Control -- Manages configuration changes through approval, documentation, and impact consideration; supports controlled release and rollback practices.
- **NIST800-53r5-SA-10** (NIST) -- SA-10 Developer Configuration Management -- Requires configuration management across lifecycle phases (design through disposal) and tracking authorized changes.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **COBIT2019-BAI03** (COBIT) -- BAI03 Managed Solutions Identification and Build -- Manages solution design, development, and testing aligned with requirements and architecture; supports separation of concerns, error handling, and security testing.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- APP-03 — Application responsibilities must be clearly separated
- APP-04 — Configuration must be externalized from application code
- APP-06 — Application dependencies must be explicit
- APP-07 — Applications must handle errors and failures predictably
- APP-09 — Application lifecycle states must be managed

#### 5.2.3 Satisfied by Patterns

- PAT-009 — Application Modernization Baseline Pattern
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
