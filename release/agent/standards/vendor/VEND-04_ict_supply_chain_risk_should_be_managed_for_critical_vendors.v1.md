---
standard_id: VEND-04
title: "ICT supply chain risk should be managed for critical vendors"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [SRD-01, SRD-03]
related_standards: [VEND-02, VEND-06, VEND-07, SEC-05, SEC-04]
reference_ids: [ISO27002-2022-5.21, NIST800-161r1, COBIT2019-APO10, ITIL4-SUPM, NISTCSF2-GV.SC]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Vendor risk tiering and controls applied"
---
# VEND-04 - ICT supply chain risk should be managed for critical vendors
## 1. Standard Statements

- R01 (should): ICT supply chain risk assessment should be performed for critical vendors; findings should be documented.
- R02 (should): Risk assessments should be reviewed when vendor relationships or criticality change; review should be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical vendors are onboarded, vendor criticality or relationships change, or supply chain risk assessments are performed or updated.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern

### 2.2 Practical Examples

**Compliant Example:** The payment gateway and CRM are tiered as critical; both underwent supply chain risk assessments covering software provenance, subprocessors, and security practices. The payment gateway provides SBOMs; the CRM vendor completed a security questionnaire. Assessments are reviewed annually and when criticality changes. Evidence includes vendor risk tiering and control application documentation.

**Non-Compliant Example:** A critical SaaS vendor was never assessed for supply chain risk; the vendor's upstream dependency was compromised in a supply chain attack. No risk tiering exists for vendors; no controls are applied based on criticality. Vendor relationships have changed without risk reassessment. Auditors find no evidence of ICT supply chain risk management for critical vendors.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical vendors are onboarded; vendor criticality or relationships change; or supply chain risk assessments are performed or updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Vendor risk tiering and controls applied

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-5.21** (ISO) -- Control 5.21 (Managing information security in the ICT supply chain) -- Requires managing ICT supply chain security risks; supports vendor/supply chain standards.
- **NIST800-161r1** (NIST) -- NIST SP 800-161r1 -- Supply chain risk management practices for identifying and managing third-party dependencies; supports APP-06.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.
- **NISTCSF2-GV.SC** (NIST) -- GV.SC — Supply Chain Risk Management -- Manages supply chain risks through establishing processes with external parties; supports vendor identification, agreements, and third-party tracking.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- VEND-02 — Supplier agreements must include security requirements
- VEND-06 — Third-party components should be tracked for critical systems
- VEND-07 — Supplier relationships should be inventoried and risk-tiered
- SEC-05 — Threat modeling or risk assessment must be performed for high-impact changes
- SEC-04 — Vulnerability monitoring and scanning should be performed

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
| Release Owner | InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
