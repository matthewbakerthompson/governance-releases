---
standard_id: SEC-11
title: "Regulated data should not be used in non-production without controls"
domain: "Security & Risk Architecture"
togaf_domain: "Data Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [DEA-03, SRD-02]
related_standards: [DATA-02, DATA-07, SEC-06, PLAT-07, GOV-11]
reference_ids: [ISO27002-2022-5.12, ISO27002-2022-8.12, COBIT2019-APO13, DMBOK2-DS, NISTCSF2-PR.DS]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Non-prod data handling controls exist for regulated datasets"
---
# SEC-11 - Regulated data should not be used in non-production without controls
## 1. Standard Statements

- R01 (should): Use of regulated data in non-production should be justified and documented; masking, synthetic data, or equivalent controls should be applied.
- R02 (should): Non-production environments should apply access controls equivalent to production; controls should be verified.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls.

Teams encounter this standard when egulated data is provisioned to non-production, new dev/test environments are created, or data masking or synthetic data policies are established or updated.

This standard exists to operationalize the following architectural principles:

- DEA-03 — Align data design with sensitivity and risk
- SRD-02 — Design with least privilege and clear access boundaries

Teams can accelerate compliance by adopting approved patterns:

- PAT-005 — Data Pipeline Governance Pattern
- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** The CRM dev environment uses masked PII; production data is never copied. A test database for the payment API uses synthetic transaction data. Access to non-prod environments with any regulated data requires the same approval as production. Evidence includes data handling policy and masking/synthetic data implementation documentation.

**Non-Compliant Example:** A developer copied a production customer database to a laptop for "testing"; the data was unencrypted and the laptop was later stolen. No masking or synthetic data policy exists. Non-prod environments have weaker access controls. A compliance audit finds regulated data in non-production without documented controls.

## 3. Applicability

This standard applies to access paths, interfaces, and systems handling sensitive data. It applies when: regulated data is provisioned to non-production; new dev/test environments are created; or data masking or synthetic data policies are established or updated.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Non-prod data handling controls exist for regulated datasets

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO27002-2022-5.12** (ISO) -- Control 5.12 (Classification of information) -- Requires classifying information based on business and security needs; supports DATA-02.
- **ISO27002-2022-8.12** (ISO) -- Control 8.12 (Data leakage prevention) -- Controls to prevent unauthorized access/transmission/extraction of information; supports DLP/egress guardrails.
- **COBIT2019-APO13** (COBIT) -- APO13 Managed Security -- Defines, operates, and monitors an information security management system; supports classification, access control, DLP, and encryption governance.
- **DMBOK2-DS** (DAMA) -- Ch. 7 — Data Security -- Defines practices for ensuring data privacy and confidentiality, controlling access, and preventing unauthorized disclosure; supports classification, access control, and retention.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |
| **SRD-02** | Security & Risk by Design | Design with least privilege and clear access boundaries |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-07 — Data access must be controlled and appropriate
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- PLAT-07 — Environment separation must be maintained for critical systems
- GOV-11 — Exceptions must be recorded in a centralized register

#### 5.2.3 Satisfied by Patterns

- PAT-005 — Data Pipeline Governance Pattern
- PAT-017 — Model Lifecycle and Decision Explainability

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
