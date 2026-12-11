# PAT-023 — Software Supply Chain Assurance (v1)
This pattern is a **reference implementation approach** for knowing and controlling what goes into deployed software: dependencies from approved sources, every artifact with a bill of materials and signed provenance, vulnerabilities matched and remediated against defined timelines, and components kept on supported versions.

---

## Pattern metadata

- **Pattern ID**: `PAT-023`
- **Name**: Software Supply Chain Assurance
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Information Security / Platform Engineering
- **Primary domain**: Security & Risk Architecture
- **TOGAF domain**: Technology Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Builds pull dependencies straight from public registries, artifacts carry no record of what they contain or how they were built, a new vulnerability disclosure becomes a manual hunt across repositories, and components run past their support dates unnoticed.

**Outcome**
- Dependencies resolve only through approved, organization-controlled repositories.
- Every artifact for a critical system has a bill of materials and signed build provenance.
- Vulnerabilities are matched against the bills of materials continuously and remediated within the tier's timeline.
- Every component's support end date is known, and upgrades are planned before it.

---

## 2) When to use / when not to use

**Use this pattern when**
- Software is built, packaged or deployed for a critical system, including container images and infrastructure code.

**Do not use this pattern when**
- A SaaS product with no artifact the organization builds; `PAT-011` governs it.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `SEC-04` — Vulnerability monitoring and scanning should be performed
- `SEC-08` — Security testing should be performed for high-impact application changes
- `SEC-09` — Vulnerability remediation SLAs should be defined for critical tiers
- `SEC-18` — Software artifacts must carry a bill of materials and verifiable build provenance
- `SEC-19` — Third-party software components must come from approved sources and be assessed before use
- `PLAT-06` — Vulnerability monitoring and remediation expectations should exist
- `PLAT-12` — Patch and vulnerability remediation expectations should be defined
- `PLAT-13` — Technology components must run on supported versions with end of life tracked

**Derived from principles (IDs)**
- `SRD-04` — Prefer built-in and proven security capabilities
- `SRD-01` — Address security and risk early
- `SRO-04` — Prefer automation over manual intervention

**External references (non-normative)**
- NIST SP 800-218 (SSDF)
- SLSA v1.0
- NTIA minimum elements for an SBOM
- NIST SP 800-53 Rev. 5: SR-3, SR-4, SA-22

---

## 4) Architecture (high-level design)

**Mermaid (Software supply chain — approved sources to signed, admitted artifacts)**

```mermaid
flowchart LR
  R[("Approved artifact repository and mirrors")] --> B["Build pipeline"]
  I["Component intake assessment"] --> R
  B --> T["Security testing: static, dependency, dynamic for high impact"]
  T --> A["Artifact with SBOM and signed provenance"]
  A --> C{"Admission control"}
  C -->|signed, approved pipeline| E["Critical environment"]
  A --> V["Vulnerability service: advisories matched to SBOMs"]
  V --> W["Remediation within tier timeline"]
  L[("Lifecycle register: versions, support end dates")] --> W
```

- **Artifact repository and mirrors**: the only source of third-party packages and base images at build time.
- **Component intake**: first use of a component triggers an assessment of known vulnerabilities, licence and maintenance status (`SEC-19`).
- **Build pipeline**: version-controlled, automated, producing a bill of materials and signed provenance for every artifact (`SEC-18`).
- **Security testing stage**: static and dependency analysis on every change; dynamic testing for high-impact changes (`SEC-08`).
- **Vulnerability service**: matches new advisories against stored bills of materials and opens remediation with the tier's timeline (`SEC-04`, `SEC-09`, `PLAT-06`, `PLAT-12`).
- **Lifecycle register**: each component's version and support end date, with alerts ahead of end of life (`PLAT-13`).
- **Admission control**: environments accept only signed artifacts with provenance from the approved pipeline.

---

## 5) Pattern steps (how to implement)

1. **Route resolution** through the artifact repository; block public registries from build agents.
2. **Assess first use** of each new component and record the result.
3. **Generate the bill of materials and provenance** in the pipeline; sign and store them with the artifact.
4. **Test**: static and dependency analysis on every change, dynamic testing for high-impact changes.
5. **Admit only signed artifacts** to critical environments.
6. **Match advisories continuously** and track remediation to the tier's timeline.
7. **Track support end dates** and schedule upgrades; run past one only under a time-boxed waiver (`GOV-03`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Approved repositories only at build time
- Bill of materials and signed provenance for critical-system artifacts
- Admission control on signed artifacts
- Remediation timelines per tier
- Support end dates recorded

**Recommended**
- Provenance at SLSA Build level 2 or higher
- Reproducible builds for the most critical artifacts

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `artifacts.sbom_ref`, `artifacts.provenance_ref`, `components.source_repository`, `components.assessment_ref`, `components.version`, `components.support_end_date`

**Evidence**
- Pipeline run showing bill of materials and provenance generated and signed
- Admission policy
- Vulnerability backlog against timelines
- Component end-of-life report

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Monitor remediation against timelines, unsigned-artifact admission denials and components approaching end of life.

---

## 9) Security & risk considerations

- Signing keys in managed key storage with rotation (`PLAT-10`); build agents ephemeral and isolated.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- A component past its support end date without a waiver is a finding, not a backlog item.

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
| Release Owner | EA / Information Security / Platform Engineering |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Information Security / Platform Engineering |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
