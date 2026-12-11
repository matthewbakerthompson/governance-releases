# PAT-025 — Important Business Service Resilience (v1)
This pattern is a **reference implementation approach** for operational resilience judged by the service a customer receives: each important business service mapped to everything it depends on, given a tolerance for disruption, and tested against severe but plausible scenarios.

---

## Pattern metadata

- **Pattern ID**: `PAT-025`
- **Name**: Important Business Service Resilience
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Operations / Business Continuity
- **Primary domain**: Operability Reliability & Lifecycle
- **TOGAF domain**: Business Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Recovery is planned system by system. Nobody can say how long a customer-facing service can be down, which suppliers and interfaces it really depends on, or whether the recovery plans of its parts add up to a service back within tolerance.

**Outcome**
- Each important business service has a dependency map across systems, interfaces, data and suppliers.
- Each has a stated maximum tolerable disruption.
- Scenario tests show whether the service stays within tolerance, and gaps are remediated.
- Supplier and dependency health is monitored for the services that rely on it.

---

## 2) When to use / when not to use

**Use this pattern when**
- The organization designates a business service as important, or a critical system or supplier changes under one.

**Do not use this pattern when**
- A system serves no important business service; `PAT-008` and `OPS-04` govern its recovery alone.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `OPS-09` — Dependency and supplier monitoring should be defined for critical services
- `OPS-13` — Recovery capabilities must be tested on a defined cadence for critical systems
- `OPS-14` — Important business services must have mapped dependencies and impact tolerances

**Derived from principles (IDs)**
- `SRO-02` — Expect failure and design for recovery
- `BSA-01` — Architecture decisions should support business outcomes
- `SRO-03` — Make operability a first-class concern

**External references (non-normative)**
- BCBS Principles for Operational Resilience (2021)
- Regulation (EU) 2022/2554, Article 24
- ISO 22301:2019, clause 8.5
- FFIEC Business Continuity Management booklet

---

## 4) Architecture (high-level design)

**Mermaid (Important business service — dependencies, tolerance, scenario tests)**

```mermaid
flowchart TD
  S["Important business service, owner, tolerance"] --> D[("Dependency map: systems, interfaces, data, suppliers")]
  D --> X["Scenario library: supplier failure, regional outage, cyber event, data corruption"]
  X --> T["Scenario tests and recovery drills on cadence"]
  T --> Q{"Within tolerance?"}
  Q -->|yes| K["Results recorded"]
  Q -->|no| R["Remediation with owner and date, then retest"]
  R --> T
  M["Dependency and supplier monitoring"] --> S
```

- **Service register**: important business services with owners and tolerances.
- **Dependency map**: from each service through capabilities to systems, interfaces, data and suppliers, built from the catalog.
- **Scenario library**: severe but plausible disruptions (supplier failure, regional outage, cyber event, data corruption).
- **Test programme**: scenario tests and recovery drills on cadence, results recorded against tolerance (`OPS-13`).
- **Dependency monitoring**: supplier and dependency health signals routed to the service owner (`OPS-09`).

---

## 5) Pattern steps (how to implement)

1. **Designate** important business services and owners.
2. **Map dependencies** from the catalog; close gaps where a dependency is undocumented.
3. **Set tolerance**: maximum tolerable disruption per service.
4. **Test** scenarios and recovery on cadence; record whether tolerance held.
5. **Remediate** gaps with owners and dates; retest.
6. **Monitor** dependencies and suppliers continuously.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Dependency map per important business service
- Tolerance stated
- Scenario tests on cadence with recorded results
- Remediation tracked

**Recommended**
- Exercises including key suppliers
- Board-level reporting of tolerance breaches

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `business_services.dependency_map_ref`, `business_services.impact_tolerance`, `systems.recovery_test_date`, `systems.recovery_test_result`

**Evidence**
- Service register with tolerances
- Dependency maps
- Scenario test reports against tolerance
- Remediation records

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Track tests overdue, tolerance breaches in tests, and unremediated gaps.

---

## 9) Security & risk considerations

- Cyber scenarios are part of the library, including loss of identity services and ransomware recovery.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- Tolerances are the organization's to set; this pattern records and tests them, it does not choose them.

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
| Release Owner | EA / Operations / Business Continuity |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Operations / Business Continuity |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
