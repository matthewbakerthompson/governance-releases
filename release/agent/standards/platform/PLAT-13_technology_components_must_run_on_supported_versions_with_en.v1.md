---
standard_id: PLAT-13
title: "Technology components must run on supported versions with end of life tracked"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-04, SRO-03]
related_standards: [PLAT-12, APP-09, GOV-03, VEND-06, SEC-19]
reference_ids: [NIST800-53r5-SA-22, COBIT2019-BAI09]
required_fields: [components.version, components.support_end_date]
evidence_types: [Link, Attestation]
verification_summary: "Technology components of critical systems record version and support end date, and none runs past it without a waiver"
---
# PLAT-13 - Technology components must run on supported versions with end of life tracked
## 1. Standard Statements

- R01 (must): Each technology component of a critical system (operating system, runtime, database, middleware, framework) must have its version and its vendor or community support end date recorded.
- R02 (must): A component must be upgraded or replaced before its support ends, or run past it only under a time-boxed waiver with compensating controls (GOV-03).

## 2. Purpose

### 2.1 Understanding This Standard

Platform standards establish expectations for hosting, configuration and hardening. An unsupported component stops receiving security fixes; tracking end of life turns a surprise into a planned upgrade.

Teams encounter this standard when a technology component is introduced or upgraded, or a support end date approaches.

This standard exists to operationalize the following architectural principles:

- SRD-04 — Prefer built-in and proven security capabilities
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-023 — Software Supply Chain Assurance

## 3. Applicability

Applies to technology components of critical systems.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Technology components of critical systems record version and support end date, and none runs past it without a waiver

### Required metadata fields

- `components.version`
- `components.support_end_date`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SA-22** (NIST) -- SA-22 Unsupported System Components -- Replaces components when support is no longer available, or provides justified, approved alternative support.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-04** | Security & Risk by Design | Prefer built-in and proven security capabilities |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- PLAT-12 — Patch and vulnerability remediation expectations should be defined
- APP-09 — Application lifecycle states must be managed
- GOV-03 — Waivers must be explicit approved and time-boxed
- VEND-06 — Third-party components should be tracked for critical systems
- SEC-19 — Third-party software components must come from approved sources and be assessed before use

#### 5.2.3 Satisfied by Patterns

- PAT-023 — Software Supply Chain Assurance

---

> Classification Notice: This document is intended for internal governance, architecture, and operational stakeholders. Distribution should follow approved enterprise information handling controls.

## Version Control Record

| Field | Value |
|---|---|
| Document Version | v0.1 |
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
| Approval Status | Draft |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
