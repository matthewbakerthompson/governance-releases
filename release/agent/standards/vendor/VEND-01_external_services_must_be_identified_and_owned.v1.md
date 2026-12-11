---
standard_id: VEND-01
title: "External services must be identified and owned"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [BSA-03, SRD-03]
related_standards: [APP-06, INT-01, GOV-10, VEND-02, VEND-07]
reference_ids: [NIST800-53r5-SA-9, NIST800-161r1, COBIT2019-APO10, ITIL4-SUPM, NISTCSF2-GV.SC, NISTCSF2-ID.AM]
required_fields: [systems.provider, systems.owner_org_id]
evidence_types: [ReferenceId, Link]
verification_summary: "Presence checks; evidence-based for critical dependencies"
---
# VEND-01 - External services must be identified and owned
## 1. Standard Statements

- R01 (must): External service dependencies must be recorded in the vendor catalog with owner assigned; records must be complete.
- R02 (must): Ownership must be discoverable and updated when vendor relationship or responsibility changes.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new external services are onboarded, existing vendor relationships are modified, or vendor catalog records are created or updated.

This standard exists to operationalize the following architectural principles:

- BSA-03 — Make trade-offs explicit
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The payment API depends on a payment gateway and a fraud detection service; both are registered in the vendor catalog with provider name and owner (Platform team). The CRM uses an external email delivery service; it is owned by the Marketing Technology team. A vendor outage alert is routed to the correct owner within minutes. Evidence includes the vendor catalog with presence checks for critical dependencies.

**Non-Compliant Example:** A billing system uses an external tax calculation service that is not in any catalog. When the vendor has a security incident, no one knows who owns the relationship or whether the system is affected. Multiple teams use the same SaaS without coordinated ownership. Auditors find 15 external dependencies with no documented owner.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new external services are onboarded; existing vendor relationships are modified; or vendor catalog records are created or updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Presence checks; evidence-based for critical dependencies

### Required metadata fields

- `systems.provider`
- `systems.owner_org_id`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SA-9** (NIST) -- SA-9 External System Services -- Requires external service providers meet security requirements; define roles/responsibilities and continuous monitoring.
- **NIST800-161r1** (NIST) -- NIST SP 800-161r1 -- Supply chain risk management practices for identifying and managing third-party dependencies; supports APP-06.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.
- **NISTCSF2-GV.SC** (NIST) -- GV.SC — Supply Chain Risk Management -- Manages supply chain risks through establishing processes with external parties; supports vendor identification, agreements, and third-party tracking.
- **NISTCSF2-ID.AM** (NIST) -- ID.AM — Asset Management -- Identifies and manages assets (data, hardware, software, systems, facilities, services, people) to enable risk management; supports ownership, inventory, and lifecycle.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- APP-06 — Application dependencies must be explicit
- INT-01 — Interfaces must be inventoried and owned
- GOV-10 — Critical asset records must be reviewed on a defined cadence
- VEND-02 — Supplier agreements must include security requirements
- VEND-07 — Supplier relationships should be inventoried and risk-tiered

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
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
