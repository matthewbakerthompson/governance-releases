---
standard_id: VEND-10
title: "Vendor continuity expectations should exist for critical services"
domain: "Vendor & External Dependency"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV, POL-TPRM]
derived_principles: [SRO-02, SRD-03]
related_standards: [OPS-04, PLAT-05, VEND-03, VEND-05, VEND-08]
reference_ids: [NIST800-53r5-CP-2, NIST800-53r5-SA-9, COBIT2019-DSS04, COBIT2019-APO10, ITIL4-SUPM, ITIL4-SACM]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Continuity posture documented for critical vendor dependencies"
---
# VEND-10 - Vendor continuity expectations should exist for critical services
## 1. Standard Statements

- R01 (should): Continuity expectations (BCP/DR posture) should be documented for critical vendor services; expectations should be in agreements.
- R02 (should): Continuity should be validated periodically through vendor attestation or testing; validation should be evidenced.

## 2. Purpose

### 2.1 Understanding This Standard

Vendor & External Dependency standards establish expectations for how external services are identified, owned, and governed.

Teams encounter this standard when new critical vendor services are onboarded, continuity expectations are documented or updated, or vendor attestation or continuity testing is performed.

This standard exists to operationalize the following architectural principles:

- SRO-02 — Expect failure and design for recovery
- SRD-03 — Make risk explicit and understandable

Teams can accelerate compliance by adopting approved patterns:

- PAT-006 — Vendor Onboarding & Risk Assessment Pattern

### 2.2 Practical Examples

**Compliant Example:** The payment gateway and CRM vendors provide annual continuity attestations covering RTO, RPO, and DR testing. Continuity posture is documented in the vendor register. A tabletop exercise last year validated the payment gateway's failover procedure. Evidence includes continuity posture documentation for critical vendor dependencies.

**Non-Compliant Example:** A critical billing SaaS has no documented continuity expectations. When the vendor had a regional outage, the organization did not know the vendor's RTO or failover capabilities. No attestation or testing has been performed. Auditors find no evidence of vendor continuity expectations for critical services.

## 3. Applicability

This standard applies to Vendor & External Dependency assets and changes. Compliance is required when: new critical vendor services are onboarded; continuity expectations are documented or updated; or vendor attestation or continuity testing is performed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Continuity posture documented for critical vendor dependencies

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-CP-2** (NIST) -- CP-2 Contingency Plan -- Requires contingency planning aligned to mission/business; supports DR/BCP standards.
- **NIST800-53r5-SA-9** (NIST) -- SA-9 External System Services -- Requires external service providers meet security requirements; define roles/responsibilities and continuous monitoring.
- **COBIT2019-DSS04** (COBIT) -- DSS04 Managed Continuity -- Establishes and maintains a business continuity plan enabling timely recovery; supports backup/restore, DR testing, and vendor continuity expectations.
- **COBIT2019-APO10** (COBIT) -- APO10 Managed Vendors -- Manages IT-related vendor relationships to minimize risk and ensure service quality; supports supplier inventory, contracts, and oversight.
- **ITIL4-SUPM** (ITIL) -- Supplier Management practice -- Ensures suppliers and their performance are managed appropriately to support seamless delivery; supports vendor inventory, contracts, SLAs, and exit planning.
- **ITIL4-SACM** (ITIL) -- Service Continuity Management practice -- Ensures service availability and performance are maintained at sufficient levels in the event of a disaster; supports DR, backup/restore, and vendor continuity.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |

#### 5.2.2 Related Standard

- OPS-04 — Critical systems must meet recovery expectations
- PLAT-05 — Backup and restore must be implemented for critical tiers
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
