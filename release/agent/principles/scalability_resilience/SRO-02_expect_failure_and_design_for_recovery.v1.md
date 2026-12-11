---
principle_id: SRO-02
title: "Expect failure and design for recovery"
domain: "Scalability, Resilience & Operability"
status: Active
version: v1.0
owner: EA
---
# SRO-02 - Expect failure and design for recovery
| Field | Value |
|---|---|
| **Domain** | Scalability, Resilience & Operability |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Assume components will fail and build for recovery.

## 2. Domain Context

Solutions must scale, recover, and be operable within the organization's capabilities.

## 3. Rationale

Failures are inevitable. Architecture should assume that components, integrations, and dependencies will fail and should be designed to recover gracefully.

## 4. Implications

This includes consideration of fault isolation, recovery processes, and the ability to restore service without excessive manual intervention or prolonged disruption.

## 5. Related Standards

- AI-18 — AI incidents must have response, rollback, and post-incident review
- APP-03 — Application responsibilities must be clearly separated
- APP-07 — Applications must handle errors and failures predictably
- DATA-09 — Analytical and operational data uses must be delineated
- INT-05 — Interfaces must be designed for safe failure modes
- INT-06 — Integrations must be observable
- INT-10 — Critical interfaces should define throughput and protection expectations
- INT-11 — Interfaces should support safe retry and idempotency where appropriate
- INT-13 — External SaaS integrations must enforce trust boundary controls
- INT-14 — SaaS integrations must follow the enterprise control profile
- OPS-03 — Critical systems must have incident response readiness
- OPS-04 — Critical systems must meet recovery expectations
- OPS-10 — Post-incident reviews should be performed for high-impact incidents
- OPS-11 — Release and operational change procedures should support safe rollback
- OPS-13 — Recovery capabilities must be tested on a defined cadence for critical systems
- OPS-14 — Important business services must have mapped dependencies and impact tolerances
- PLAT-05 — Backup and restore must be implemented for critical tiers
- PLAT-07 — Environment separation must be maintained for critical systems
- VEND-10 — Vendor continuity expectations should exist for critical services

## 6. Related Patterns

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-008 — Operational Resilience & Observability Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-015 — Payment Capture, Posting and Returns
- PAT-019 — Tokenization and Cardholder Data Scope Reduction
- PAT-025 — Important Business Service Resilience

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
