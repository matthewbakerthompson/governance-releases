---
standard_id: SEC-19
title: "Third-party software components must come from approved sources and be assessed before use"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-04, SRC-02]
related_standards: [VEND-06, SEC-04, SEC-18, PLAT-13]
reference_ids: [NIST800-218-PW.4, NIST800-53r5-SR-3, NISTCSF2-GV.SC]
required_fields: [components.source_repository, components.assessment_ref]
evidence_types: [Link, Attestation]
verification_summary: "Builds resolve dependencies from approved repositories, and new components have a recorded assessment"
---
# SEC-19 - Third-party software components must come from approved sources and be assessed before use
## 1. Standard Statements

- R01 (must): Third-party and open-source components must be resolved from approved, organization-controlled repositories or mirrors, not fetched directly from public sources at build time.
- R02 (must): A component must be assessed for known vulnerabilities, licence and maintenance status before its first use in a critical system.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls. Most code in a modern system is someone else's; an approved source and a first-use assessment are the two points where a malicious or abandoned component can be stopped cheaply.

Teams encounter this standard when a new third-party or open-source component is introduced, or a build's dependency sources change.

This standard exists to operationalize the following architectural principles:

- SRD-04 — Prefer built-in and proven security capabilities
- SRC-02 — Reuse before building new capabilities

Teams can accelerate compliance by adopting approved patterns:

- PAT-023 — Software Supply Chain Assurance

## 3. Applicability

Applies to third-party and open-source components used in critical systems.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Builds resolve dependencies from approved repositories, and new components have a recorded assessment

### Required metadata fields

- `components.source_repository`
- `components.assessment_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-218-PW.4** (NIST) -- PW.4 (Reuse existing, well-secured software) -- Acquire and maintain well-secured third-party components from commercial or open-source sources and verify them before use.
- **NIST800-53r5-SR-3** (NIST) -- SR-3 Supply Chain Controls and Processes -- Establishes processes to identify and address weaknesses in the supply chain of systems and components.
- **NISTCSF2-GV.SC** (NIST) -- GV.SC — Supply Chain Risk Management -- Manages supply chain risks through establishing processes with external parties; supports vendor identification, agreements, and third-party tracking.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-04** | Security & Risk by Design | Prefer built-in and proven security capabilities |
| **SRC-02** | Simplicity, Reuse & Consistency | Reuse before building new capabilities |

#### 5.2.2 Related Standard

- VEND-06 — Third-party components should be tracked for critical systems
- SEC-04 — Vulnerability monitoring and scanning should be performed
- SEC-18 — Software artifacts must carry a bill of materials and verifiable build provenance
- PLAT-13 — Technology components must run on supported versions with end of life tracked

#### 5.2.3 Satisfied by Patterns

- PAT-023 — Software Supply Chain Assurance

---

> Classification Notice: This document is intended for internal governance, architecture, and operational stakeholders. Distribution should follow approved enterprise information handling controls.

## Version Control Record

| Field | Value |
|---|---|
| Document Version | v0.1 |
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
| Approval Status | Draft |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
