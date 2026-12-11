---
standard_id: APP-10
title: "Redundant application capabilities must be evaluated"
domain: "Application Architecture"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-02, SRC-02]
related_standards: [APP-02, APP-05, APP-06, APP-09, GOV-08]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO03, COBIT2019-BAI09, ITIL4-ITAM, NISTCSF2-ID.AM]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Require overlap assessment evidence for new/major apps"
---
# APP-10 - Redundant application capabilities must be evaluated
## 1. Standard Statements

- R01 (must): Overlap assessment evidence must be produced for new or major applications before build or procurement.
- R02 (must): Reuse or consolidation decisions must be documented with rationale when overlap is identified.

## 2. Purpose

### 2.1 Understanding This Standard

Application Architecture standards establish expectations for how applications are designed, owned, and managed within the enterprise portfolio.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-02 — Prefer enterprise value over local optimization
- SRC-02 — Reuse before building new capabilities

Teams can accelerate compliance by adopting approved patterns:

- PAT-009 — Application Modernization Baseline Pattern
- PAT-016 — Customer Communications Generation and Archive

### 2.2 Practical Examples

**Compliant Example:** Before building a new reporting tool, the team documents overlap with existing BI and analytics platforms. The assessment justifies a new build only for a specific use case not covered by existing tools. A consolidation plan is documented for the overlapping portion.

**Non-Compliant Example:** A team builds a "customer lookup" service without checking the catalog. Three similar services already exist. The new service adds another integration point for downstream consumers. Maintenance burden increases without clear business benefit.

## 3. Applicability

This standard applies when new applications are proposed or major applications undergo significant scope expansion. It applies at intake for architecture review. Compliance requires overlap assessment evidence before permitting new or major application builds.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Require overlap assessment evidence for new/major apps

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **COBIT2019-BAI09** (COBIT) -- BAI09 Managed Assets -- Manages IT assets throughout their lifecycle from acquisition to disposal; supports ownership, inventory, dependency tracking, and retirement.
- **ITIL4-ITAM** (ITIL) -- IT Asset Management practice -- Plans and manages the lifecycle of IT assets to maximize value and control cost and risk; supports ownership, inventory, lifecycle states, and retirement.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-02** | Business & Strategy Alignment | Prefer enterprise value over local optimization |
| **SRC-02** | Simplicity, Reuse & Consistency | Reuse before building new capabilities |

#### 5.2.2 Related Standard

- APP-02 — Applications must have a defined purpose and scope
- APP-05 — Applications must be designed to support change
- APP-06 — Application dependencies must be explicit
- APP-09 — Application lifecycle states must be managed
- GOV-08 — Significant decisions should be recorded and discoverable

#### 5.2.3 Satisfied by Patterns

- PAT-009 — Application Modernization Baseline Pattern
- PAT-016 — Customer Communications Generation and Archive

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
