---
standard_id: VEND-05
title: "Exit plans must exist for critical external dependencies"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [BSA-03, SRC-03]
related_standards: [APP-09, INT-12, VEND-09, VEND-10, VEND-12]
reference_ids: [NIST800-161r1, COBIT2019-APO10, ITIL4-SUPM]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Exit/portability plan exists for critical dependencies"
---
# VEND-05 - Exit plans must exist for critical external dependencies
## 1. Standard Statements

- R01 (must): Exit or offboarding plans must be documented for critical external dependencies; plans must be actionable.
- R02 (must): Exit plans must be tested or reviewed on a defined cadence; test or review outcomes must be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical external dependencies are established, exit plans are created or updated, or exit plan testing or review is performed.

This standard exists to operationalize the following architectural principles:

- BSA-03 — Make trade-offs explicit
- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern

### 2.2 Practical Examples

**Compliant Example:** The payment gateway has an exit plan covering data extraction, alternative provider evaluation, migration timeline, and fallback. The plan was reviewed in a tabletop exercise last year. The CRM exit plan includes data portability steps and was validated during a contract renewal. Evidence includes exit/portability plan references for critical dependencies.

**Non-Compliant Example:** A critical billing SaaS has no exit plan; when the vendor announced a price increase and service reduction, the organization had no migration path. Data extraction procedures are undocumented. No exit plan testing or review has occurred. Auditors find no evidence of exit plans for critical external dependencies.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical external dependencies are established; exit plans are created or updated; or exit plan testing or review is performed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Exit/portability plan exists for critical dependencies

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-161r1** (NIST) -- NIST SP 800-161r1 -- Supply chain risk management practices for identifying and managing third-party dependencies; supports APP-06.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- APP-09 — Application lifecycle states must be managed
- INT-12 — Interfaces must be reviewed and retired intentionally
- VEND-09 — Vendor data return and deletion expectations must be defined for regulated data
- VEND-10 — Vendor continuity expectations should exist for critical services
- VEND-12 — Vendor change notification expectations should exist for critical dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern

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
