---
standard_id: GOV-07
title: "Eligible work should prefer approved patterns"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-03, SRC-01]
related_standards: [GOV-01, GOV-02, GOV-06, GOV-08, GOV-09]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO03, ITIL4-ARCH]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Pattern/blueprint referenced for eligible changes when applicable"
---
# GOV-07 - Eligible work should prefer approved patterns
## 1. Standard Statements

- R01 (should): Approved patterns should be consulted for common solution types; pattern use or deviation should be recorded at intake.
- R02 (should): Deviations from approved patterns should be justified and documented; justification should be retained for review.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when eligible changes are submitted, new patterns or blueprints are published, or teams deviate from an available approved pattern.

This standard exists to operationalize the following architectural principles:

- SRC-03 — Favor consistent approaches across the enterprise
- SRC-01 — Prefer simplicity over unnecessary complexity

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** A team deploying a new REST API for order processing uses the approved "API Gateway + Backend Service" pattern from the EA pattern library. The change request links to the pattern and attests that the implementation follows it. The change clears standards evaluation and is approved without permitting. When a team later needs a WebSocket-based real-time feed that has no approved pattern, they document the deviation rationale and undergo permitting.

**Non-Compliant Example:** A team builds a custom event-driven integration between the CRM and billing system without checking for an approved pattern. An approved "Event-Driven Integration" pattern exists and would have addressed retry, idempotency, and observability. The custom implementation omits idempotency checks, causing duplicate billing entries. The change required permitting; the deviation from the pattern was not documented.

## 3. Applicability

This standard applies to Governance / Risk assets and changes. Compliance is required when: eligible changes are submitted; new patterns or blueprints are published; or teams deviate from an available approved pattern.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Pattern/blueprint referenced for eligible changes when applicable

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |
| **SRC-01** | Simplicity, Reuse & Consistency | Prefer simplicity over unnecessary complexity |

#### 5.2.2 Related Standard

- GOV-01 — Eligible changes must undergo standards evaluation
- GOV-02 — Permitting must be used when deviations are required
- GOV-06 — Standards compliance should be measurable
- GOV-08 — Significant decisions should be recorded and discoverable
- GOV-09 — Standards evaluation should be packaged by change type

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
