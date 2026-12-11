---
standard_id: INT-10
title: "Critical interfaces should define throughput and protection expectations"
domain: "Integration & Interface"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-01, SRO-02]
related_standards: [INT-02, INT-05, INT-06, OPS-01, OPS-08]
reference_ids: [ISO42010-2022, COBIT2019-DSS01, NISTCSF2-PR.IR]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Critical interface performance expectations documented; protection approach described if needed"
---
# INT-10 - Critical interfaces should define throughput and protection expectations
## 1. Standard Statements

- R01 (should): Throughput and latency expectations should be documented for critical interfaces; protective controls (throttling, quotas) should be implemented where risk warrants.
- R02 (should): Rate limits and circuit-breaker thresholds should be documented, configured, and monitored; breaches should be alerted.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-01 — Design for sustainable scale
- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-002 — Event Streaming Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The payment gateway interface documents throughput (1000 req/s), latency (p99 < 200ms), and throttling (429 after 1000/min per client). Circuit-breaker thresholds are configured and monitored. A consumer spike triggers throttling rather than overwhelming the provider. SLOs are measurable.

**Non-Compliant Example:** A critical API has no documented throughput or protection. A consumer misconfiguration sends 10,000 req/s. The provider fails under load. The outage cascades. No throttling or circuit breaker existed to protect the system.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Critical interface performance expectations documented; protection approach described if needed

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-DSS01** (COBIT) -- DSS01 Managed Operations -- Coordinates and executes operational procedures to deliver IT services; supports monitoring, logging, capacity planning, and operational documentation.
- **NISTCSF2-PR.IR** (NIST) -- PR.IR — Technology Infrastructure Resilience -- Manages security architectures to protect asset confidentiality, integrity, and availability and organizational resilience; supports safe failure, recovery, and retry.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-01** | Scalability, Resilience & Operability | Design for sustainable scale |
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- INT-02 — Interfaces must declare protocol frequency and direction
- INT-05 — Interfaces must be designed for safe failure modes
- INT-06 — Integrations must be observable
- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-08 — Capacity and performance expectations should be considered for critical systems

#### 5.2.3 Satisfied by Patterns

- PAT-002 — Event Streaming Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
- PAT-019 — Tokenization and Cardholder Data Scope Reduction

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
