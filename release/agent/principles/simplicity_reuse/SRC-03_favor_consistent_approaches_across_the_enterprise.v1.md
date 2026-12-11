---
principle_id: SRC-03
title: "Favor consistent approaches across the enterprise"
domain: "Simplicity, Reuse & Consistency"
status: Active
version: v1.0
owner: EA
---
# SRC-03 - Favor consistent approaches across the enterprise
| Field | Value |
|---|---|
| **Domain** | Simplicity, Reuse & Consistency |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Align to shared patterns to reduce fragmentation.

## 2. Domain Context

Unnecessary complexity increases long-term risk and cost. Favor simple, reusable, and consistent designs.

## 3. Rationale

Favoring consistent approaches means similar problems are solved in similar ways across the enterprise so integrations are predictable, controls are applied uniformly, and support teams are not forced to relearn bespoke designs for every initiative. Consistency reduces delivery friction, improves portability of skills and components, and strengthens governance by making evidence, risk controls, and operational expectations repeatable rather than ad hoc.

## 4. Implications

Architecture and design reviews should prefer approved enterprise approaches by default, and deviations should be exception-based rather than routine. When consistency is not feasible, teams should document why, describe the trade-offs and risk impact, and define mitigation and governance expectations.

## 5. Related Standards

- APP-05 — Applications must be designed to support change
- APP-06 — Application dependencies must be explicit
- DATA-03 — Authoritative sources of data must be identified
- GOV-05 — Standards and reference catalogs must be versioned and reviewed
- GOV-07 — Eligible work should prefer approved patterns
- INT-01 — Interfaces must be inventoried and owned
- INT-02 — Interfaces must declare protocol frequency and direction
- INT-07 — Interface changes must be versioned and communicated
- INT-08 — Interfaces must have an explicit contract appropriate to protocol
- INT-12 — Interfaces must be reviewed and retired intentionally
- INT-14 — SaaS integrations must follow the enterprise control profile
- PLAT-01 — Hosting model and provider must be declared for systems
- PLAT-02 — Platform dependencies must be explicit
- PLAT-11 — Standard platform baselines should be used for critical services
- VEND-05 — Exit plans must exist for critical external dependencies

## 6. Related Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-009 — Application Modernization Baseline Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-016 — Customer Communications Generation and Archive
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
