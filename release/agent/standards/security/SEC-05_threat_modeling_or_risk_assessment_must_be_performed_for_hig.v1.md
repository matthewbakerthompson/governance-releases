---
standard_id: SEC-05
title: "Threat modeling or risk assessment must be performed for high-impact changes"
domain: "Security & Risk Architecture"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-03, BSA-03]
related_standards: [APP-05, INT-13, INT-14, SEC-08, VEND-04]
reference_ids: [NIST800-53r5-RA-3, COBIT2019-APO12, ITIL4-ISM, ITIL4-RM, NISTCSF2-ID.RA, ISO31000-2018]
required_fields: []
evidence_types: [Link, Attestation]
verification_summary: "Risk assessment artifact exists for high-risk changes"
---
# SEC-05 - Threat modeling or risk assessment must be performed for high-impact changes
## 1. Standard Statements

- R01 (must): Risk assessment (and threat model where appropriate) must be performed for high-impact changes; output must be documented.
- R02 (must): Assessment findings must be linked to remediation actions; remediation must be tracked to closure before release.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when new high-impact applications or features are introduced, significant architectural changes are proposed, or new sensitive data flows are created.

This standard exists to operationalize the following architectural principles:

- SRD-03 — Make risk explicit and understandable
- BSA-03 — Make trade-offs explicit

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-007 — Identity & Access Management Pattern

### 2.2 Practical Examples

**Compliant Example:** A new payment API handling cardholder data underwent a threat model before design finalization. The assessment identified 8 threats; 6 were mitigated in design, 2 documented as accepted risks with compensating controls. The artifact is linked to the change request and remediation actions are tracked. A similar assessment was performed for a major CRM upgrade handling PII.

**Non-Compliant Example:** A new customer data export feature was deployed without threat modeling. The feature allowed bulk export without rate limiting; it was abused for data exfiltration. No risk assessment was performed. A post-breach review found that threat modeling would have identified the risk. No assessment artifacts exist for high-impact changes in the last 12 months.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: new high-impact applications or features are introduced; significant architectural changes are proposed; or new sensitive data flows are created.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Risk assessment artifact exists for high-risk changes

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-RA-3** (NIST) -- RA-3 Risk Assessment -- Requires periodic risk assessments considering threats/vulnerabilities and updating for significant changes; supports threat modeling/risk review standards.
- **COBIT2019-APO12** (COBIT) -- APO12 Managed Risk -- Identifies, assesses, and reduces IT-related risk within tolerance levels; supports threat modeling, vulnerability management, and waiver governance.
- **ITIL4-ISM** (ITIL) -- Information Security Management practice -- Protects information needed by the organization to conduct business; supports identity, access control, secrets management, and security logging.
- **ITIL4-RM** (ITIL) -- Risk Management practice -- Ensures the organization understands and effectively handles risk; supports threat modeling, vulnerability management, and risk-based decision-making.
- **NISTCSF2-ID.RA** (NIST) -- ID.RA — Risk Assessment -- Understands cybersecurity risk to the organization, assets, and individuals; supports threat modeling, vulnerability management, and remediation SLAs.
- **ISO31000-2018** (ISO) -- ISO 31000:2018 -- Provides principles, framework, and process for managing risk; supports threat modeling, waiver governance, and risk-based architectural decision-making.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |

#### 5.2.2 Related Standard

- APP-05 — Applications must be designed to support change
- INT-13 — External SaaS integrations must enforce trust boundary controls
- INT-14 — SaaS integrations must follow the enterprise control profile
- SEC-08 — Security testing should be performed for high-impact application changes
- VEND-04 — ICT supply chain risk should be managed for critical vendors

#### 5.2.3 Satisfied by Patterns

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern
- PAT-007 — Identity & Access Management Pattern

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
