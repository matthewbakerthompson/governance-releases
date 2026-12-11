---
principle_id: SRD-02
title: "Design with least privilege and clear access boundaries"
domain: "Security & Risk by Design"
status: Active
version: v1.0
owner: EA
---
# SRD-02 - Design with least privilege and clear access boundaries
| Field | Value |
|---|---|
| **Domain** | Security & Risk by Design |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Limit access intentionally and minimize exposure.

## 2. Domain Context

Security, privacy, and risk are core design concerns, not afterthoughts.

## 3. Rationale

Access to systems, data, and capabilities should be intentionally limited to what is required to perform a specific function.

## 4. Implications

Architectural decisions should favor clear authentication and authorization boundaries, minimizing broad or implicit access that can increase exposure and complicate oversight.

## 5. Related Standards

- AI-07 — AI systems must enforce input and output safety controls
- AI-14 — Agentic AI must operate within least-privilege, bounded, and auditable limits
- DATA-07 — Data access must be controlled and appropriate
- INT-03 — Sensitive interfaces must declare classification and authentication
- INT-09 — Interfaces must minimize data exposure
- SEC-01 — Identity and authentication must be defined for access paths
- SEC-02 — Least privilege must be enforced for privileged access
- SEC-11 — Regulated data should not be used in non-production without controls
- SEC-13 — Multi-factor authentication must be used for privileged access
- SEC-14 — Third-party SaaS access must use enterprise federation
- SEC-15 — Identity lifecycle events must be governed and traceable
- SEC-16 — Access certifications must be performed for critical and regulated access
- SEC-17 — Privileged access must use approved PAM and break-glass controls

## 6. Related Patterns

- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-007 — Identity & Access Management Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-018 — Contact Center Integration Through the Servicing Gateway
- PAT-019 — Tokenization and Cardholder Data Scope Reduction
- PAT-020 — AI Gateway with Guardrails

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
