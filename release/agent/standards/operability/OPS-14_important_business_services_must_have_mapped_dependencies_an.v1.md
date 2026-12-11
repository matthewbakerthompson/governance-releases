---
standard_id: OPS-14
title: "Important business services must have mapped dependencies and impact tolerances"
domain: "Operability Reliability & Lifecycle"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, BSA-01]
related_standards: [OPS-01, OPS-04, OPS-13, VEND-05, VEND-10]
reference_ids: [BCBS-OPRES-2021, DORA-ART24, NIST800-53r5-CP-2]
required_fields: [business_services.dependency_map_ref, business_services.impact_tolerance]
evidence_types: [Link, Attestation]
verification_summary: "Each important business service has a dependency map, a stated impact tolerance and scenario-test results"
---
# OPS-14 - Important business services must have mapped dependencies and impact tolerances
## 1. Standard Statements

- R01 (must): Each important business service must be identified, with the systems, interfaces, data and suppliers it depends on mapped.
- R02 (must): Each must state the maximum disruption it can tolerate, and severe but plausible scenario tests must show whether it can stay within that tolerance.

## 2. Purpose

### 2.1 Understanding This Standard

Operability standards establish how systems are run, recovered and retired. Resilience is judged by the service a customer receives, not by any one system's uptime, so tolerance is set for the service and tested across everything it depends on.

Teams encounter this standard when an important business service is identified, or its supporting systems or suppliers change.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- BSA-01 — Architecture decisions should support business outcomes

Teams can accelerate compliance by adopting approved patterns:

- PAT-025 — Important Business Service Resilience

## 3. Applicability

Applies to the business services the organization designates as important.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Each important business service has a dependency map, a stated impact tolerance and scenario-test results

### Required metadata fields

- `business_services.dependency_map_ref`
- `business_services.impact_tolerance`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **BCBS-OPRES-2021** (BCBS) -- Principles for operational resilience -- Banks should identify critical operations, map their interconnections and interdependencies, and set a tolerance for disruption to each, tested under severe but plausible scenarios.
- **DORA-ART24** (EU) -- Article 24 (General requirements for digital operational resilience testing) -- Financial entities must establish a risk-based digital operational resilience testing programme and test critical ICT systems at least yearly.
- **NIST800-53r5-CP-2** (NIST) -- CP-2 Contingency Plan -- Requires contingency planning aligned to mission/business; supports DR/BCP standards.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **BSA-01** | Business & Strategy Alignment | Architecture decisions should support business outcomes |

#### 5.2.2 Related Standard

- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-04 — Critical systems must meet recovery expectations
- OPS-13 — Recovery capabilities must be tested on a defined cadence for critical systems
- VEND-05 — Exit plans must exist for critical external dependencies
- VEND-10 — Vendor continuity expectations should exist for critical services

#### 5.2.3 Satisfied by Patterns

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
