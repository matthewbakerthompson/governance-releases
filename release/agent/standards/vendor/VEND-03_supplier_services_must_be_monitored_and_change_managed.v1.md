---
standard_id: VEND-03
title: "Supplier services must be monitored and change-managed"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [SRO-03, SRD-03]
related_standards: [OPS-02, OPS-09, VEND-08, VEND-10, VEND-12]
reference_ids: [ISO27002-2022-5.22, NIST800-53r5-SA-9, COBIT2019-APO10, ITIL4-SUPM]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Monitoring/review cadence defined for critical suppliers"
---
# VEND-03 - Supplier services must be monitored and change-managed
## 1. Standard Statements

- R01 (must): Supplier services must be monitored per criticality; monitoring scope and cadence must be documented.
- R02 (must): Vendor-initiated changes must be assessed for impact before acceptance; assessment and approval must be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical supplier relationships are established, monitoring or review cadence is defined or changed, or vendor-initiated changes are assessed or accepted.

This standard exists to operationalize the following architectural principles:

- SRO-03 — Make operability a first-class concern
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation

### 2.2 Practical Examples

**Compliant Example:** The payment gateway is monitored for availability and latency; a quarterly review assesses service health and upcoming changes. When the vendor announced an API version deprecation, the team assessed impact, planned migration, and documented the change in the vendor register. Evidence includes monitoring/review cadence documentation for critical suppliers.

**Non-Compliant Example:** A CRM depends on an external email service with no monitoring; a vendor outage was discovered only when customers complained. The vendor pushed a breaking API change with 30 days' notice; the integration failed in production. No change assessment process exists for vendor-initiated changes. Critical suppliers have no defined monitoring or review cadence.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical supplier relationships are established; monitoring or review cadence is defined or changed; or vendor-initiated changes are assessed or accepted.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Monitoring/review cadence defined for critical suppliers

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-5.22** (ISO) -- Control 5.22 (Monitoring review and change management of supplier services) -- Requires monitoring and change management of supplier services; supports ongoing vendor oversight standards.
- **NIST800-53r5-SA-9** (NIST) -- SA-9 External System Services -- Requires external service providers meet security requirements; define roles/responsibilities and continuous monitoring.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-03** | Scalability, Resilience & Operability | Make operability a first-class concern |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- OPS-02 — Critical systems must have monitoring alerting and log retention
- OPS-09 — Dependency and supplier monitoring should be defined for critical services
- VEND-08 — Supplier service levels and support expectations should be defined for critical dependencies
- VEND-10 — Vendor continuity expectations should exist for critical services
- VEND-12 — Vendor change notification expectations should exist for critical dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-011 — Third-Party SaaS Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation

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
