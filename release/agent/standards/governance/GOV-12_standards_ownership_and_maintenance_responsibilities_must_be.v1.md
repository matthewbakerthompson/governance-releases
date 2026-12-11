---
standard_id: GOV-12
title: "Standards ownership and maintenance responsibilities must be explicit"
domain: "Governance / Risk"
togaf_domain: "Business Architecture"
phase: "Phase 2"
is_key_control: false
severity: LOW
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [BSA-04]
related_standards: [GOV-01, GOV-05, GOV-06, GOV-09, APP-01]
reference_ids: [TOGAF10-EA-GOV, COBIT2019-APO03, ITIL4-ARCH, NISTCSF2-GV.RR, ISO38500-2024]
required_fields: []
evidence_types: [Attestation]
verification_summary: "Ownership and review cadence exist for the standards catalog"
---
# GOV-12 - Standards ownership and maintenance responsibilities must be explicit
## 1. Standard Statements

- R01 (must): Each standard must have documented owner, approver, and reviewer roles; responsibilities must be discoverable.
- R02 (must): Ownership changes must be communicated and reflected in the standards catalog within a defined timeframe.

## 2. Purpose

### 2.1 Understanding This Standard

Governance / Risk standards establish expectations for how eligible changes are evaluated, permitted, and governed.

Teams encounter this standard when changes are submitted or records are updated.

This standard exists to operationalize the following architectural principles:

- BSA-04 — Align architecture to how the organization operates

Teams can accelerate compliance by adopting approved patterns:

- PAT-012 — Governance & Compliance Baseline Pattern

### 2.2 Practical Examples

**Compliant Example:** Each standard in the catalog lists an owner (e.g., "InfoSec" for SEC-*, "EA" for GOV-*), approver (ARB), and review cadence. When the Data Architecture lead retires, ownership of DATA-* standards is formally transferred to the new lead and the catalog is updated within two weeks. Stakeholders can identify who to contact for interpretation or change requests.

**Non-Compliant Example:** The standards catalog has no ownership field. A security standard has not been updated in four years; the original author left and no one knows who is responsible. A team requests clarification on a standard and receives conflicting answers from different groups. An audit finds that 30% of standards have no documented owner or review responsibility.

## 3. Applicability

This standard applies to the enterprise standards catalog and all active standards records. It applies when standards are created, revised, approved, or when ownership and maintenance responsibilities change.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Ownership and review cadence exist for the standards catalog

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **TOGAF10-EA-GOV** (TOGAF) -- EA Capability & Governance — Architecture Compliance -- Describes architecture compliance reviews and levels of conformance within EA capability and governance; basis for key-control gating vs permitting.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **ITIL4-ARCH** (ITIL) -- Architecture Management practice -- Provides an understanding of all elements of the enterprise and how they interrelate; supports EA governance, standards management, and decision recording.
- **NISTCSF2-GV.RR** (NIST) -- GV.RR — Roles, Responsibilities, and Authorities -- Establishes and communicates cybersecurity roles, responsibilities, and authorities; supports ownership, stewardship, and accountability standards.
- **ISO38500-2024** (ISO) -- ISO/IEC 38500:2024 -- Provides principles for effective, efficient, and acceptable use of IT; establishes a framework for governance of IT covering evaluation, direction, and monitoring.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **BSA-04** | Business & Strategy Alignment | Align architecture to how the organization operates |

#### 5.2.2 Related Standard

- GOV-01 — Eligible changes must undergo standards evaluation
- GOV-05 — Standards and reference catalogs must be versioned and reviewed
- GOV-06 — Standards compliance should be measurable
- GOV-09 — Standards evaluation should be packaged by change type
- APP-01 — Application ownership must be defined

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
