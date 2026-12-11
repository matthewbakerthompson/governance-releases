# PAT-024 — Personal Data Lifecycle (v1)
This pattern is a **reference implementation approach** for designing privacy in: each system records why it processes personal data, assesses impact before new processing goes live, knows every copy it makes, and completes deletion across all of them.

---

## Pattern metadata

- **Pattern ID**: `PAT-024`
- **Name**: Personal Data Lifecycle
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Data Governance / Privacy
- **Primary domain**: Data Architecture & Information
- **TOGAF domain**: Data Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Personal data is processed for purposes nobody wrote down, new uses go live without an assessment, and deletion reaches the system of record but not the replicas, analytical copies, search indexes, caches and logs made since.

**Outcome**
- Each system's purposes for processing personal data are recorded, and processing outside them is refused.
- High-impact processing has a completed privacy impact assessment before it goes live.
- Every copy of personal data is known, and deletion is completed and evidenced across all of them.

---

## 2) When to use / when not to use

**Use this pattern when**
- A system collects, stores, copies or derives personal data, or changes how it does.

**Do not use this pattern when**
- The data is fully anonymized at collection and cannot be linked back to a person.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `DATA-12` — Personal data processing must have a documented purpose and privacy impact assessment
- `DATA-13` — Deletion of personal data must reach every copy, including derived stores

**Derived from principles (IDs)**
- `DEA-03` — Align data design with sensitivity and risk
- `DEA-04` — Design for responsible data use over time
- `DEA-02` — Ensure data is understandable, discoverable, and traceable

**External references (non-normative)**
- Regulation (EU) 2016/679, Articles 17, 25 and 35
- California Civil Code 1798.105
- NIST SP 800-53 Rev. 5: PT-3, RA-8, SI-12

---

## 4) Architecture (high-level design)

**Mermaid (Personal data lifecycle — purpose, assessment, copies, deletion)**

```mermaid
flowchart TD
  P[("Purpose register per system")] --> G{"High-impact processing?"}
  G -->|yes| A["Privacy impact assessment before go-live"]
  G -->|no| L["Go live"]
  A --> L
  L --> M[("Copy map: replicas, analytical copies, indexes, caches, logs")]
  R["Deletion request or retention event"] --> O["Deletion orchestrator"]
  M --> O
  O --> C["Completion recorded per store"]
  C --> E[("Evidence store")]
```

- **Purpose register**: per system, the purposes and basis for processing, linked to the data assets.
- **Assessment gate**: intake (`PROC-002`) requires a privacy impact assessment for high-impact processing before go-live.
- **Copy map**: lineage from each personal-data asset to every store that holds a copy (`DATA-04`, `DATA-10`).
- **Deletion orchestrator**: takes a request or retention event, fans it out along the copy map, and records completion per store.
- **Evidence store**: assessments, deletion completions and exceptions under the retention schedule.

---

## 5) Pattern steps (how to implement)

1. **Record purposes** for each system that processes personal data.
2. **Assess** new or materially changed high-impact processing before go-live.
3. **Map copies** whenever personal data is replicated, exported, indexed or cached.
4. **Orchestrate deletion** along the copy map within the defined period, including derived and AI stores (`PAT-022`).
5. **Evidence completion** per store; escalate stores that fail.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Purposes recorded per system
- Assessment before high-impact processing goes live
- Copy map maintained
- Deletion completed and evidenced across all copies

**Recommended**
- Minimization and pseudonymization at ingestion
- Automated detection of personal data in new stores

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.personal_data_purposes`, `systems.privacy_assessment_ref`, `systems.personal_data_copies`, `systems.deletion_procedure_ref`

**Evidence**
- Purpose register extract
- Completed assessments
- A deletion trace across every store in the copy map

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Monitor deletion backlog and age against the defined period; alert on stores missing from the copy map.

---

## 9) Security & risk considerations

- Deletion requests are authenticated and authorized; the orchestrator's own logs avoid storing the personal data they delete.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- Legal holds suspend deletion only through a recorded exception.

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
| Release Owner | EA / Data Governance / Privacy |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Data Governance / Privacy |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
