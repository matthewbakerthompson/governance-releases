---
standard_id: INT-02
title: "Interfaces must declare protocol frequency and direction"
domain: "Integration & Interface"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRC-03, SRO-01]
related_standards: [INT-01, INT-07, INT-08, INT-10, APP-06]
reference_ids: [ISO42010-2022, COBIT2019-APO03, DMBOK2-DII]
required_fields: [interfaces.protocol, interfaces.frequency, interfaces.direction]
evidence_types: [ReferenceId]
verification_summary: "Presence checks + allowed values"
---
# INT-02 - Interfaces must declare protocol frequency and direction
## 1. Standard Statements

- R01 (must): Protocol, frequency, and direction must be recorded in the interface catalog for each interface.
- R02 (must): Interface metadata must be updated when integration patterns change; changes must be communicated to consumers.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRC-03 — Favor consistent approaches across the enterprise
- SRO-01 — Design for sustainable scale

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The payment gateway interface declares protocol REST, frequency real-time, direction bidirectional. Capacity planning uses the frequency data. A security review knows the traffic pattern. When the protocol changes to gRPC, the catalog is updated.

**Non-Compliant Example:** An integration runs a nightly batch but the catalog has no frequency. A platform change assumes low-volume traffic. The batch overwhelms the system. Troubleshooting takes hours because protocol and direction were undocumented.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks + allowed values

### Required metadata fields

- `interfaces.protocol`
- `interfaces.frequency`
- `interfaces.direction`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **DMBOK2-DII** (DAMA) -- Ch. 8 — Data Integration and Interoperability -- Defines practices for moving and consolidating data across systems; supports intentional data movement, interface contracts, and integration inventory.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |

#### 5.2.2 Related Standard

- INT-01 — Interfaces must be inventoried and owned
- INT-07 — Interface changes must be versioned and communicated
- INT-08 — Interfaces must have an explicit contract appropriate to protocol
- INT-10 — Critical interfaces should define throughput and protection expectations
- APP-06 — Application dependencies must be explicit

#### 5.2.3 Satisfied by Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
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
