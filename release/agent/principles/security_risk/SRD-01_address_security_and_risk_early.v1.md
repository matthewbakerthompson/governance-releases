---
principle_id: SRD-01
title: "Address security and risk early"
domain: "Security & Risk by Design"
status: Active
version: v1.0
owner: EA
---
# SRD-01 - Address security and risk early
| Field | Value |
|---|---|
| **Domain** | Security & Risk by Design |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Identify risks during initial design, not after build.

## 2. Domain Context

Security, privacy, and risk are core design concerns, not afterthoughts.

## 3. Rationale

Early consideration allows teams to identify appropriate controls, understand constraints, and avoid architectural choices that are difficult or costly to remediate after implementation.

## 4. Implications

Security and risk considerations should be evaluated as part of initial design discussions, not deferred until later phases of delivery.

## 5. Related Standards

- AI-07 — AI systems must enforce input and output safety controls
- AI-13 — Third-party AI and foundation-model providers must meet the enterprise control profile
- APP-04 — Configuration must be externalized from application code
- DATA-02 — Data must be classified and handled appropriately
- DATA-08 — Data retention and disposal must be managed
- DATA-12 — Personal data processing must have a documented purpose and privacy impact assessment
- INT-04 — Interfaces must protect data in transit
- INT-13 — External SaaS integrations must enforce trust boundary controls
- INT-14 — SaaS integrations must follow the enterprise control profile
- OPS-06 — Compliance verification should be continuous for critical assets
- PLAT-03 — Configuration management must be used for platform components
- PLAT-04 — Sensitive data stores must use encryption at rest
- PLAT-06 — Vulnerability monitoring and remediation expectations should exist
- PLAT-07 — Environment separation must be maintained for critical systems
- PLAT-08 — Network boundaries and segmentation should be designed for risk
- PLAT-10 — Cryptographic key management must be defined for sensitive assets
- PLAT-12 — Patch and vulnerability remediation expectations should be defined
- SEC-01 — Identity and authentication must be defined for access paths
- SEC-03 — Secrets and credentials must be managed securely
- SEC-04 — Vulnerability monitoring and scanning should be performed
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-08 — Security testing should be performed for high-impact application changes
- SEC-09 — Vulnerability remediation SLAs should be defined for critical tiers
- SEC-10 — Secrets must be centrally managed and rotated for critical systems
- SEC-12 — Cryptographic key management should include lifecycle controls
- SEC-13 — Multi-factor authentication must be used for privileged access
- SEC-14 — Third-party SaaS access must use enterprise federation
- SEC-18 — Software artifacts must carry a bill of materials and verifiable build provenance
- VEND-02 — Supplier agreements must include security requirements
- VEND-04 — ICT supply chain risk should be managed for critical vendors
- VEND-06 — Third-party components should be tracked for critical systems
- VEND-09 — Vendor data return and deletion expectations must be defined for regulated data

## 6. Related Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-004 — Cloud-Native Deployment Pattern
- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-007 — Identity & Access Management Pattern
- PAT-010 — Secrets & Cryptographic Key Management Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-019 — Tokenization and Cardholder Data Scope Reduction
- PAT-020 — AI Gateway with Guardrails
- PAT-023 — Software Supply Chain Assurance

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
