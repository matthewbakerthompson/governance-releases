---
principle_id: SRD-03
title: "Make risk explicit and understandable"
domain: "Security & Risk by Design"
status: Active
version: v1.0
owner: EA
---
# SRD-03 - Make risk explicit and understandable
| Field | Value |
|---|---|
| **Domain** | Security & Risk by Design |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Risks and trade-offs should be visible and deliberate.

## 2. Domain Context

Security, privacy, and risk are core design concerns, not afterthoughts.

## 3. Rationale

Architectural decisions often involve risk trade-offs related to security, privacy, compliance, or operational exposure.

## 4. Implications

Rather than obscuring or minimizing these risks, teams should make them explicit and understandable so they can be evaluated, managed, and accepted intentionally where appropriate.

## 5. Related Standards

- AI-01 — AI use cases must be inventoried and risk-tiered at intake
- AI-10 — Customer-affecting AI decisions must be explainable and contestable
- AI-11 — Consequential AI models must be validated under model risk management
- APP-06 — Application dependencies must be explicit
- APP-07 — Applications must handle errors and failures predictably
- APP-08 — Application logging must support operations and risk management
- DATA-04 — Data movement must be intentional and documented
- DATA-10 — Data lineage and traceability must be supported where required
- GOV-03 — Waivers must be explicit approved and time-boxed
- GOV-04 — Governance evidence must be retained for auditability
- GOV-11 — Exceptions must be recorded in a centralized register
- INT-05 — Interfaces must be designed for safe failure modes
- INT-13 — External SaaS integrations must enforce trust boundary controls
- INT-14 — SaaS integrations must follow the enterprise control profile
- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-05 — Operational changes must be automated and traceable
- OPS-09 — Dependency and supplier monitoring should be defined for critical services
- PLAT-02 — Platform dependencies must be explicit
- SEC-02 — Least privilege must be enforced for privileged access
- SEC-05 — Threat modeling or risk assessment must be performed for high-impact changes
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- SEC-08 — Security testing should be performed for high-impact application changes
- SEC-09 — Vulnerability remediation SLAs should be defined for critical tiers
- SEC-15 — Identity lifecycle events must be governed and traceable
- SEC-16 — Access certifications must be performed for critical and regulated access
- SEC-17 — Privileged access must use approved PAM and break-glass controls
- VEND-01 — External services must be identified and owned
- VEND-03 — Supplier services must be monitored and change-managed
- VEND-04 — ICT supply chain risk should be managed for critical vendors
- VEND-07 — Supplier relationships should be inventoried and risk-tiered
- VEND-10 — Vendor continuity expectations should exist for critical services
- VEND-11 — Subprocessors and downstream dependencies should be disclosed for critical vendors
- VEND-12 — Vendor change notification expectations should exist for critical dependencies

## 6. Related Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-007 — Identity & Access Management Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-017 — Model Lifecycle and Decision Explainability
- PAT-026 — Continuous Compliance Verification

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
