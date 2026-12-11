---
standard_id: GOV-03
title: "Waivers must be explicit approved and time-boxed"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-03, BSA-03]
related_standards: [GOV-01, GOV-02, GOV-04, GOV-11, SEC-05]
reference_ids: [COBIT2019-APO12, NISTCSF2-GV.RM, ISO31000-2018]
required_fields: []
evidence_types: [ReferenceId]
verification_summary: "Waiver record includes approver + expiry"
---
# GOV-03 - Waivers must be explicit approved and time-boxed
## 1. Standard Statements

- R01 (must): Waivers must be explicitly approved by the designated role and include an expiry date; approval must be evidenced.
- R02 (must): Expired waivers must trigger re-evaluation or remediation; status must be tracked in the exception register.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when waivers are requested, waivers are approved, or waivers approach or pass expiry.

This standard exists to operationalize the following architectural principles:

- SRD-03 — Make risk explicit and understandable
- BSA-03 — Make trade-offs explicit

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** A team receives a waiver for missing encryption-at-rest on a legacy database. The waiver record includes the ARB approver, expiry date (90 days), and remediation plan. Before expiry, the team implements encryption and the waiver is closed. The record remains for audit.

**Non-Compliant Example:** A team obtains verbal approval to skip a standard. No waiver record exists. Six months later, an auditor asks for evidence. The team cannot produce it. The waiver is treated as non-compliant, and the underlying gap must be remediated or a formal waiver obtained retroactively.

## 3. Applicability

This standard applies to all standards waivers. It applies when: waivers are requested; waivers are approved; or waivers approach or pass expiry. Compliance is required for every waiver to be valid.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Waiver record includes approver + expiry

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **COBIT2019-APO12** (COBIT) -- APO12 Managed Risk -- Identifies, assesses, and reduces IT-related risk within tolerance levels; supports threat modeling, vulnerability management, and waiver governance.
- **NISTCSF2-GV.RM** (NIST) -- GV.RM — Risk Management Strategy -- Establishes and communicates the organization's risk management priorities, constraints, and appetite; supports permitting, waivers, and risk-based gating.
- **ISO31000-2018** (ISO) -- ISO 31000:2018 -- Provides principles, framework, and process for managing risk; supports threat modeling, waiver governance, and risk-based architectural decision-making.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **BSA-03** | Business & Strategy Alignment | Make trade-offs explicit |

#### 5.2.2 Related Standard

- GOV-01 — Eligible changes must undergo standards evaluation
- GOV-02 — Permitting must be used when deviations are required
- GOV-04 — Governance evidence must be retained for auditability
- GOV-11 — Exceptions must be recorded in a centralized register
- SEC-05 — Threat modeling or risk assessment must be performed for high-impact changes

#### 5.2.3 Satisfied by Patterns

- PAT-012 — Governance & Compliance Baseline Pattern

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
