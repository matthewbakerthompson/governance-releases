---
principle_id: SRO-03
title: "Make operability a first-class concern"
domain: "Scalability, Resilience & Operability"
status: Active
version: v1.0
owner: EA
---
# SRO-03 - Make operability a first-class concern
| Field | Value |
|---|---|
| **Domain** | Scalability, Resilience & Operability |
| **Status** | Active |
| **Version** | v1.0 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

Monitoring, support, and incident response are required.

## 2. Domain Context

Solutions must scale, recover, and be operable within the organization's capabilities.

## 3. Rationale

A solution is not complete unless it can be effectively monitored, supported, and maintained.

## 4. Implications

Architectural decisions should consider how systems will be observed, supported by operations teams, and managed during incidents. Designs that are difficult to operate often become sources of instability and risk.

## 5. Related Standards

- AI-12 — AI systems must be observable and auditable
- APP-08 — Application logging must support operations and risk management
- GOV-06 — Standards compliance should be measurable
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- INT-06 — Integrations must be observable
- OPS-01 — Critical systems must have service tiering and operational ownership
- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-03 — Critical systems must have incident response readiness
- OPS-06 — Compliance verification should be continuous for critical assets
- OPS-07 — Critical systems should define SLOs and escalation expectations
- OPS-09 — Dependency and supplier monitoring should be defined for critical services
- OPS-10 — Post-incident reviews should be performed for high-impact incidents
- OPS-12 — Operational documentation should be discoverable for critical services
- OPS-13 — Recovery capabilities must be tested on a defined cadence for critical systems
- PLAT-06 — Vulnerability monitoring and remediation expectations should exist
- PLAT-12 — Patch and vulnerability remediation expectations should be defined
- PLAT-13 — Technology components must run on supported versions with end of life tracked
- SEC-04 — Vulnerability monitoring and scanning should be performed
- SEC-07 — Security logging and audit trails must support investigation for critical assets
- SEC-17 — Privileged access must use approved PAM and break-glass controls
- VEND-03 — Supplier services must be monitored and change-managed
- VEND-08 — Supplier service levels and support expectations should be defined for critical dependencies

## 6. Related Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-008 — Operational Resilience & Observability Pattern
- PAT-012 — Governance & Compliance Baseline Pattern
- PAT-013 — Inline Risk Decision in the Transaction Path
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-018 — Contact Center Integration Through the Servicing Gateway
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
