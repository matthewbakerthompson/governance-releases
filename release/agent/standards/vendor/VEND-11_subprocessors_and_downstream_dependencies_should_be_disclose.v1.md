---
standard_id: VEND-11
title: "Subprocessors and downstream dependencies should be disclosed for critical vendors"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [SRD-03]
related_standards: [VEND-01, VEND-02, VEND-04, APP-06, INT-14]
reference_ids: [ISO27002-2022-5.19, NIST800-161r1, COBIT2019-APO10, ITIL4-SUPM, NISTCSF2-GV.SC]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Subprocessor disclosures exist for critical vendors"
---
# VEND-11 - Subprocessors and downstream dependencies should be disclosed for critical vendors
## 1. Standard Statements

- R01 (should): Key subprocessors and downstream dependencies should be disclosed for critical vendors; disclosure should be documented.
- R02 (should): Subprocessor changes should be communicated and assessed for impact; assessment and approval should be recorded.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical vendors are onboarded, subprocessor disclosures are obtained or updated, or subprocessor changes are communicated or assessed.

This standard exists to operationalize the following architectural principles:

- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern

### 2.2 Practical Examples

**Compliant Example:** The CRM vendor provides an annual subprocessor list; the payment gateway discloses cloud infrastructure and payment network dependencies. When the CRM added a new analytics subprocessor, the change was communicated and assessed for data handling impact. Evidence includes subprocessor disclosures for critical vendors.

**Non-Compliant Example:** A critical customer data processor does not disclose subprocessors; the organization learned of a subprocessor breach from a news article. No process exists for subprocessor change notification or assessment. Auditors find no evidence of subprocessor disclosure for critical vendors.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical vendors are onboarded; subprocessor disclosures are obtained or updated; or subprocessor changes are communicated or assessed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Subprocessor disclosures exist for critical vendors

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-5.19** (ISO) -- Control 5.19 (Information security in supplier relationships) -- Requires managing information security risks in supplier relationships; supports vendor dependency standards.
- **NIST800-161r1** (NIST) -- NIST SP 800-161r1 -- Supply chain risk management practices for identifying and managing third-party dependencies; supports APP-06.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.
- **NISTCSF2-GV.SC** (NIST) -- GV.SC — Supply Chain Risk Management -- Manages supply chain risks through establishing processes with external parties; supports vendor identification, agreements, and third-party tracking.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- VEND-01 — External services must be identified and owned
- VEND-02 — Supplier agreements must include security requirements
- VEND-04 — ICT supply chain risk should be managed for critical vendors
- APP-06 — Application dependencies must be explicit
- INT-14 — SaaS integrations must follow the enterprise control profile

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
