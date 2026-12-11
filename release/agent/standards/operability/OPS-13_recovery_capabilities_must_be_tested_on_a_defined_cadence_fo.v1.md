---
standard_id: OPS-13
title: "Recovery capabilities must be tested on a defined cadence for critical systems"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, SRO-03]
related_standards: [OPS-01, OPS-04, OPS-10, PLAT-05, OPS-14]
reference_ids: [NIST800-53r5-CP-4, ISO22301-2019-8.5, DORA-ART24, FFIEC-BCM]
required_fields: [systems.recovery_test_date, systems.recovery_test_result]
evidence_types: [Link, Attestation]
verification_summary: "Critical systems have recovery test results within their tier's cadence, with misses remediated"
---
# OPS-13 - Recovery capabilities must be tested on a defined cadence for critical systems
## 1. Standard Statements

- R01 (must): Critical systems must test failover and restore against their declared recovery objectives on the cadence their service tier defines, and record the results.
- R02 (must): A test that misses its recovery objective must produce a tracked remediation with an owner and a target date.

## 2. Purpose

### 2.1 Understanding This Standard

Operability standards establish how systems are run, recovered and retired. A recovery objective that has never been tested is an assumption; OPS-04 sets the expectation and this standard proves it.

Teams encounter this standard when a critical system is introduced, its recovery design changes, or its tier's test cadence comes due.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRO-03 — Make operability a first-class concern

Teams can accelerate compliance by adopting approved patterns:

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-025 — Important Business Service Resilience

## 3. Applicability

Applies to critical systems as tiered under OPS-01.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Critical systems have recovery test results within their tier's cadence, with misses remediated

### Required metadata fields

- `systems.recovery_test_date`
- `systems.recovery_test_result`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CP-4** (NIST) -- CP-4 Contingency Plan Testing -- Requires testing/exercising contingency plans; supports DR testing evidence.
- **ISO22301-2019-8.5** (ISO) -- Clause 8.5 (Exercise programme) -- Requires a programme of exercises and tests that validates business continuity strategies and solutions over time.
- **DORA-ART24** (EU) -- Article 24 (General requirements for digital operational resilience testing) -- Financial entities must establish a risk-based digital operational resilience testing programme and test critical ICT systems at least yearly.
- **FFIEC-BCM** (FFIEC) -- Business Continuity Management booklet -- Examination guidance on business continuity management, including resilience, testing and third-party dependencies.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |

#### 5.2.2 Related Standard

- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-04 — Critical systems must meet recovery expectations
- OPS-10 — Post-incident reviews should be performed for high-impact incidents
- PLAT-05 — Backup and restore must be implemented for critical tiers
- OPS-14 — Important business services must have mapped dependencies and impact tolerances

#### 5.2.3 Satisfied by Patterns

- PAT-008 — Operational Resilience & Observability Pattern
- PAT-025 — Important Business Service Resilience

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
