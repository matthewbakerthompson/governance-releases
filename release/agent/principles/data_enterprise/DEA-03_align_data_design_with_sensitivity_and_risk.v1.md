---
principle_id: DEA-03
title: "Align data design with sensitivity and risk"
domain: "Data as an Enterprise Asset"
status: Active
version: v1.0
owner: EA
---
# DEA-03 - Align data design with sensitivity and risk
| Field | Value |
|---|---|
| **Domain** | Data as an Enterprise Asset |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Data handling must match classification and risk.

## 2. Domain Context

Data is a shared, governed enterprise resource that must be trusted, reusable, and managed over time.

## 3. Rationale

Not all data carries the same level of sensitivity, risk, or regulatory obligation.

## 4. Implications

Architectural decisions should align data storage, movement, and access patterns with data classification and handling requirements. Sensitive data should be protected appropriately throughout its lifecycle, including when it is shared, transformed, or archived.

## 5. Related Standards

- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-08 — Regulated and sensitive data must be protected across the AI lifecycle
- DATA-02 — Data must be classified and handled appropriately
- DATA-07 — Data access must be controlled and appropriate
- DATA-12 — Personal data processing must have a documented purpose and privacy impact assessment
- INT-03 — Sensitive interfaces must declare classification and authentication
- INT-04 — Interfaces must protect data in transit
- INT-09 — Interfaces must minimize data exposure
- PLAT-04 — Sensitive data stores must use encryption at rest
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-11 — Regulated data should not be used in non-production without controls
- SEC-12 — Cryptographic key management should include lifecycle controls
- SEC-16 — Access certifications must be performed for critical and regulated access

## 6. Related Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-017 — Model Lifecycle and Decision Explainability
- PAT-019 — Tokenization and Cardholder Data Scope Reduction
- PAT-022 — Governed Retrieval for Generative AI
- PAT-024 — Personal Data Lifecycle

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
