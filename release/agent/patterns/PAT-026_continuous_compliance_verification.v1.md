# PAT-026 — Continuous Compliance Verification (v1)
This pattern is a **reference implementation approach** for verifying compliance continuously rather than at review time: automated checks against the catalog and the patterns' rules, critical asset records re-attested on cadence, and results published as evidence.

---

## Pattern metadata

- **Pattern ID**: `PAT-026`
- **Name**: Continuous Compliance Verification
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Governance / Platform Engineering
- **Primary domain**: Governance / Risk
- **TOGAF domain**: Business Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Compliance is checked once, at design review, and then drifts. Catalog records go stale, owners change without anyone noticing, and the evidence an auditor asks for is assembled by hand weeks after the fact.

**Outcome**
- Automated checks run continuously against the catalog and the pattern rules for critical assets.
- Critical asset records are re-attested by their owners on a defined cadence.
- Results feed the compliance measures and are retained as evidence.

---

## 2) When to use / when not to use

**Use this pattern when**
- An asset is tiered critical, or a pattern with machine-readable checks applies to it.

**Do not use this pattern when**
- The asset is non-critical and covered by sampling in the review cycle.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `GOV-10` — Critical asset records must be reviewed on a defined cadence
- `OPS-06` — Compliance verification should be continuous for critical assets

**Derived from principles (IDs)**
- `SRO-04` — Prefer automation over manual intervention
- `SRD-03` — Make risk explicit and understandable

**External references (non-normative)**
- COBIT 2019: MEA01 Managed Performance and Conformance Monitoring
- NIST CSF 2.0

---

## 4) Architecture (high-level design)

**Mermaid (Continuous compliance — checks, attestations, evidence)**

```mermaid
flowchart LR
  R["Rules from patterns and standards"] --> C["Check runner: scheduled and on change"]
  K[("Catalog records and repositories")] --> C
  C --> S[("Results store")]
  A["Owner attestation on cadence"] --> S
  S --> M["Compliance and staleness measures"]
  M --> F["Recurring failures fed back to standards and patterns"]
```

- **Check runner**: evaluates presence, cross-entity and conditional rules against catalog records and repositories on a schedule and on change.
- **Attestation workflow**: prompts owners to re-attest critical records on cadence; overdue attestations escalate.
- **Results store**: check results and attestations keyed by asset and standard, retained as evidence (`GOV-04`).
- **Measures**: compliance and staleness by standard and domain, feeding `GOV-06`.

---

## 5) Pattern steps (how to implement)

1. **Select** the rules that apply to each critical asset from its patterns and standards.
2. **Schedule** checks continuously and on change; publish failures to owners.
3. **Run attestations** on cadence; escalate overdue ones.
4. **Retain** results and attestations as evidence.
5. **Report** compliance and staleness measures; feed recurring failures back to the standard or pattern.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Continuous checks for critical assets
- Owner re-attestation on cadence
- Results retained as evidence

**Recommended**
- Checks run in delivery pipelines as well as on schedule
- Dashboards by domain for the review board

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.last_reviewed`, `systems.owner_org_id`, check results keyed by asset and standard

**Evidence**
- Check run history
- Attestation records
- Compliance measures by standard

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Monitor check failures by age and attestation backlog.

---

## 9) Security & risk considerations

- The runner has read-only access to the systems it checks; results are tamper-evident.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- A failed check on a standard in force is either remediated or covered by a recorded exception.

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
| Release Owner | EA / Governance / Platform Engineering |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Governance / Platform Engineering |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
