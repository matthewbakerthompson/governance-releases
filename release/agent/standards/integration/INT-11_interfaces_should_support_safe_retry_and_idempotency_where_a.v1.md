---
standard_id: INT-11
title: "Interfaces should support safe retry and idempotency where appropriate"
domain: "Integration & Interface"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02]
related_standards: [INT-05, INT-06, APP-07, OPS-03, INT-10]
reference_ids: [OWASP-ASVS4-V7, COBIT2019-BAI03, NISTCSF2-PR.IR]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Retry/idempotency strategy documented for critical interfaces"
---
# INT-11 - Interfaces should support safe retry and idempotency where appropriate
## 1. Standard Statements

- R01 (should): Retry and idempotency behavior should be documented where repeated requests are possible; behavior should be testable.
- R02 (should): Consuming systems should have access to retry and idempotency specifications; contract should specify expectations.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns

### 2.2 Practical Examples

**Compliant Example:** The order submission API accepts an idempotency key. Duplicate requests with the same key return the original response. Retry behavior is documented: exponential backoff, max 3 attempts. A network blip causes a retry; the order is not duplicated. The consumer follows the documented behavior.

**Non-Compliant Example:** An order API has no idempotency. A transient failure causes the client to retry. The order is created twice. The customer is charged twice. Refunds and manual remediation are required. Retry behavior was never documented or designed for safety.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Retry/idempotency strategy documented for critical interfaces

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **OWASP-ASVS4-V7** (OWASP) -- V7 (Error Handling and Logging) -- Implementation guidance for application error handling and logging; supports APP-07 and APP-08.
- **COBIT2019-BAI03** (COBIT) -- BAI03 Managed Solutions Identification and Build -- Manages solution design, development, and testing aligned with requirements and architecture; supports separation of concerns, error handling, and security testing.
- **NISTCSF2-PR.IR** (NIST) -- PR.IR — Technology Infrastructure Resilience -- Manages security architectures to protect asset confidentiality, integrity, and availability and organizational resilience; supports safe failure, recovery, and retry.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- INT-05 — Interfaces must be designed for safe failure modes
- INT-06 — Integrations must be observable
- APP-07 — Applications must handle errors and failures predictably
- OPS-03 — Critical systems must have incident response readiness
- INT-10 — Critical interfaces should define throughput and protection expectations

#### 5.2.3 Satisfied by Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns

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
