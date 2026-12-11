---
standard_id: INT-05
title: "Interfaces must be designed for safe failure modes"
domain: "Integration & Interface"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRO-02, SRD-03]
related_standards: [APP-07, INT-06, INT-11, OPS-03, OPS-04]
reference_ids: [NIST800-53r5-SI-11, OWASP-ASVS4-V7, COBIT2019-BAI03, NISTCSF2-PR.IR]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Documented retry/timeout/error behavior for critical integrations"
---
# INT-05 - Interfaces must be designed for safe failure modes
## 1. Standard Statements

- R01 (must): Failure behavior must be documented for critical interfaces; failures must not leak sensitive data or cascade.
- R02 (must): Safe failure controls (timeouts, circuit breakers) must be implemented and tested for high-impact integrations.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The order sync integration has documented retry (exponential backoff, max 3), timeout (30s), and error handling (no PII in error messages). Tests verify failure behavior. When the upstream service is down, the integration degrades gracefully without cascading.

**Non-Compliant Example:** An integration retries indefinitely with no backoff. A downstream outage causes a thundering herd. Error messages include stack traces with connection strings. A partial failure corrupts state because retries are not idempotent.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Documented retry/timeout/error behavior for critical integrations

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SI-11** (NIST) -- SI-11 Error Handling -- Requires error messages that enable corrective action without leaking exploitable information; supports predictable and safe error handling.
- **OWASP-ASVS4-V7** (OWASP) -- V7 (Error Handling and Logging) -- Implementation guidance for application error handling and logging; supports APP-07 and APP-08.
- **COBIT2019-BAI03** (COBIT) -- BAI03 Managed Solutions Identification and Build -- Manages solution design, development, and testing aligned with requirements and architecture; supports separation of concerns, error handling, and security testing.
- **NISTCSF2-PR.IR** (NIST) -- PR.IR — Technology Infrastructure Resilience -- Manages security architectures to protect asset confidentiality, integrity, and availability and organizational resilience; supports safe failure, recovery, and retry.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- APP-07 — Applications must handle errors and failures predictably
- INT-06 — Integrations must be observable
- INT-11 — Interfaces should support safe retry and idempotency where appropriate
- OPS-03 — Critical systems must have incident response readiness
- OPS-04 — Critical systems must meet recovery expectations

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
