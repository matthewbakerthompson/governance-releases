---
standard_id: VEND-12
title: "Vendor change notification expectations should exist for critical dependencies"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [BSA-04, SRD-03]
related_standards: [OPS-11, GOV-08, VEND-03, VEND-05, VEND-08]
reference_ids: [ISO27002-2022-5.22, NIST800-53r5-SA-9, COBIT2019-APO10, ITIL4-SUPM]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Vendor change notification expectations exist for critical dependencies"
---
# VEND-12 - Vendor change notification expectations should exist for critical dependencies
## 1. Standard Statements

- R01 (should): Change notification expectations (material changes, outages, security events) should be defined for critical vendor services.
- R02 (should): Notification expectations should be documented in the vendor agreement and communicated to relationship owners.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical vendor dependencies are established, vendor agreements are negotiated or renewed, or change notification expectations are documented or updated.

This standard exists to operationalize the following architectural principles:

- BSA-04 — Align architecture to how the organization operates
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern

### 2.2 Practical Examples

**Compliant Example:** The payment gateway agreement specifies 30-day notice for material changes, 72-hour notice for planned outages, and 24-hour notification for security events. The CRM contract includes similar clauses. Notification expectations are documented in the vendor register. Evidence includes vendor change notification expectations for critical dependencies.

**Non-Compliant Example:** A critical billing SaaS provided no advance notice of a major API change; the integration broke in production. Security incidents are not communicated in a defined timeframe. No change notification expectations exist in vendor agreements. The organization learns of vendor changes and outages only when services fail.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical vendor dependencies are established; vendor agreements are negotiated or renewed; or change notification expectations are documented or updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Vendor change notification expectations exist for critical dependencies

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
| **BSA-04** | Business & Strategy Alignment | Align architecture to how the organization operates |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- OPS-11 — Release and operational change procedures should support safe rollback
- GOV-08 — Significant decisions should be recorded and discoverable
- VEND-03 — Supplier services must be monitored and change-managed
- VEND-05 — Exit plans must exist for critical external dependencies
- VEND-08 — Supplier service levels and support expectations should be defined for critical dependencies

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern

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
