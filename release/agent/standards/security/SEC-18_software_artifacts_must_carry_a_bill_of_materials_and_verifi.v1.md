---
standard_id: SEC-18
title: "Software artifacts must carry a bill of materials and verifiable build provenance"
domain: "Security & Risk Architecture"
togaf_domain: "Technology Architecture"
phase: "Phase 2"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: InfoSec
policy_ids: [POL-ARCH-GOV, POL-INFOSEC]
derived_principles: [SRD-04, SRD-01]
related_standards: [VEND-06, SEC-04, PLAT-12, OPS-05, SEC-19]
reference_ids: [NIST800-218-PS.3, SLSA-1.0, NTIA-SBOM-MIN, NIST800-53r5-SR-4]
required_fields: [artifacts.sbom_ref, artifacts.provenance_ref]
evidence_types: [Link, Attestation]
verification_summary: "Deployable artifacts of critical systems have a retained SBOM and signed build provenance"
---
# SEC-18 - Software artifacts must carry a bill of materials and verifiable build provenance
## 1. Standard Statements

- R01 (must): Every deployable artifact of a critical system must be built by an automated, version-controlled pipeline that produces signed provenance naming its source revision and build inputs.
- R02 (must): Every such artifact must have a machine-readable software bill of materials, generated at build time and retained with the artifact.

## 2. Purpose

### 2.1 Understanding This Standard

Security & Risk Architecture standards establish expectations for identity, access, and security controls. Knowing exactly what was built, from what, and by which process is what makes a vulnerability disclosure answerable in hours rather than weeks, and what makes a tampered build detectable.

Teams encounter this standard when a build pipeline is created or changed, or an artifact is promoted to a critical environment.

This standard exists to operationalize the following architectural principles:

- SRD-04 — Prefer built-in and proven security capabilities
- SRD-01 — Address security and risk early

Teams can accelerate compliance by adopting approved patterns:

- PAT-023 — Software Supply Chain Assurance

## 3. Applicability

Applies to software built or packaged for critical systems, including container images and infrastructure code.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Deployable artifacts of critical systems have a retained SBOM and signed build provenance

### Required metadata fields

- `artifacts.sbom_ref`
- `artifacts.provenance_ref`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-218-PS.3** (NIST) -- PS.3 (Archive and protect each software release) -- Archive each release and collect, safeguard and share provenance data for all of its components, for example in a software bill of materials.
- **SLSA-1.0** (OPENSSF) -- Build track (provenance levels) -- Levels of assurance that a software artifact was built from the expected source by the expected build process, evidenced by provenance.
- **NTIA-SBOM-MIN** (NTIA) -- Minimum elements (data fields, automation support, practices and processes) -- Defines the minimum data fields and practices for a software bill of materials, including supplier, component, version and dependency relationship.
- **NIST800-53r5-SR-4** (NIST) -- SR-4 Provenance -- Documents, monitors and maintains valid provenance of systems, components and associated data.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-04** | Security & Risk by Design | Prefer built-in and proven security capabilities |
| **SRD-01** | Security & Risk by Design | Address security and risk early |

#### 5.2.2 Related Standard

- VEND-06 — Third-party components should be tracked for critical systems
- SEC-04 — Vulnerability monitoring and scanning should be performed
- PLAT-12 — Patch and vulnerability remediation expectations should be defined
- OPS-05 — Operational changes must be automated and traceable
- SEC-19 — Third-party software components must come from approved sources and be assessed before use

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
