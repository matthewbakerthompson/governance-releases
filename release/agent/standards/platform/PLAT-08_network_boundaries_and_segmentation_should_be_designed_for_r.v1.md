---
standard_id: PLAT-08
title: "Network boundaries and segmentation should be designed for risk"
domain: "Platform Infrastructure & Hosting"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01]
related_standards: [INT-04, INT-13, DATA-07, SEC-01, PLAT-07]
reference_ids: [NIST800-53r5-SC-7, COBIT2019-DSS05, NISTCSF2-PR.PS, ISO27001-2022]
required_fields: []
evidence_types: [Attestation, Link]
verification_summary: "Network segmentation approach exists for regulated/sensitive zones"
---
# PLAT-08 - Network boundaries and segmentation should be designed for risk
## 1. Standard Statements

- R01 (should): Network segmentation should be designed based on risk and data classification; design should be documented.
- R02 (should): Segmentation rules should be documented and reviewed when network topology or risk profile changes.

## 2. Purpose

### 2.1 Understanding This Standard

Platform Infrastructure & Hosting standards establish expectations for hosting, configuration, and platform dependencies.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-019 — Tokenization and Cardholder Data Scope Reduction

### 2.2 Practical Examples

**Compliant Example:** The DMZ, application tier, and data tier are segmented. Rules are documented; access between zones follows least privilege. A regulated data zone has additional controls. A network change triggers a review of segmentation rules. Evidence is available for audit.

**Non-Compliant Example:** All systems share a flat network. A compromised web server can reach the database directly. Lateral movement is trivial. A breach spreads quickly. Segmentation was never designed for risk; remediation requires network redesign.

## 3. Applicability

This standard applies to network architecture for systems with defined risk and criticality profiles. It applies when network zones are created, connectivity rules are changed, or segmentation controls are reviewed.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Network segmentation approach exists for regulated/sensitive zones

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-7** (NIST) -- SC-7 Boundary Protection -- Monitors and controls communications at system boundaries and key interfaces; supports network segmentation and boundary controls.
- **COBIT2019-DSS05** (COBIT) -- DSS05 Managed Security Services -- Protects enterprise information assets to maintain acceptable risk levels; supports identity, access control, encryption, key management, and security logging.
- **NISTCSF2-PR.PS** (NIST) -- PR.PS — Platform Security -- Manages hardware, software, and services of physical and virtual platforms consistent with risk strategy; supports configuration, baselines, segmentation, and key management.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- INT-04 — Interfaces must protect data in transit
- INT-13 — External SaaS integrations must enforce trust boundary controls
- DATA-07 — Data access must be controlled and appropriate
- SEC-01 — Identity and authentication must be defined for access paths
- PLAT-07 — Environment separation must be maintained for critical systems

#### 5.2.3 Satisfied by Patterns

- PAT-019 — Tokenization and Cardholder Data Scope Reduction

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
