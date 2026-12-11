# PAT-014 — Regulatory File Furnishing and Reconciliation (v1)
This pattern is a **reference implementation approach** for producing a file a regulation or an industry rule prescribes, sending it on the prescribed schedule, reconciling what was acknowledged against what was sent, and handling the disputes that come back through the same channel.

---

## Pattern metadata

- **Pattern ID**: `PAT-014`  
- **Name**: Regulatory File Furnishing and Reconciliation  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Compliance / Data Governance  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Data Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Several outbound files are not integrations the business chose: the monthly furnishing to the credit bureaus, regulatory transaction reports, and scheme-mandated submissions arrive with a format, a schedule and a penalty for getting them wrong. Treated as ordinary batch exports, they are produced from whichever system has the data, sent by whichever job was convenient, and never reconciled against what the recipient actually accepted. Consumer disputes returned through the same channel land in a mailbox with a statutory clock already running.

**Outcome**
- One gateway per prescribed exchange that:
  - **Produces** the file from the system of record through a validated transformation
  - **Validates** the file against the prescribed format before it leaves
  - **Sends** on the schedule and records the acknowledgment
  - **Reconciles** records sent against records accepted, and raises differences as findings
  - **Receives** disputes and returns, creating a case the moment a file lands

---

## 2) When to use / when not to use

**Use this pattern when**
- The format and schedule are prescribed by a regulator, a bureau or a scheme rather than negotiated.
- A missed or inaccurate file is a compliance failure, not a service-level matter.
- The recipient returns acknowledgments, rejects or disputes that must be acted on within a defined period.

**Do not use this pattern when**
- The exchange is with a commercial partner under a contract (`PAT-003`), where the format is negotiated and a late file is a service-level conversation.
- The submission is a form or a report produced by a reporting platform under a certification control, which has its own pattern of review and sign-off.
- The data can be served over an API the recipient supports (`PAT-001`); a file where an API exists adds latency and a reconciliation that would not otherwise be needed.

**Applicability rules (lightweight)**
- If an `interfaces.*` record has `frequency` of Monthly or Daily, the target is a bureau, regulator or scheme, and the format is externally prescribed, this pattern applies.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `INT-01` — Interfaces must be inventoried and owned
- `INT-02` — Interfaces must declare protocol frequency and direction
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-04` — Interfaces must protect data in transit
- `INT-05` — Interfaces must be designed for safe failure modes
- `INT-06` — Integrations must be observable
- `INT-07` — Interface changes must be versioned and communicated
- `INT-08` — Interfaces must have an explicit contract appropriate to protocol
- `INT-09` — Interfaces must minimize data exposure
- `INT-12` — Interfaces must be reviewed and retired intentionally
- `DATA-01` — Data ownership and stewardship must be defined
- `DATA-03` — Authoritative sources of data must be identified
- `DATA-04` — Data movement must be intentional and documented
- `DATA-08` — Data retention and disposal must be managed
- `DATA-10` — Data lineage and traceability must be supported where required
- `DATA-11` — Data quality expectations should be defined for critical datasets
- `SEC-03` — Secrets and credentials must be managed securely
- `SEC-06` — Data leakage prevention controls must exist for regulated flows
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-05` — Operational changes must be automated and traceable
- `GOV-04` — Governance evidence must be retained for auditability
- `VEND-01` — External services must be identified and owned
- `VEND-03` — Supplier services must be monitored and change-managed

**Derived from principles (IDs)**
- `BSA-04` — Align architecture to how the organization operates
- `SRD-01` — Address security and risk early
- `SRD-03` — Make risk explicit and understandable
- `DEA-02` — Ensure data is understandable, discoverable, and traceable
- `DEA-04` — Design for responsible data use over time
- `SRO-03` — Make operability a first-class concern
- `SRO-04` — Prefer automation over manual intervention

**Where derived (references)**
- Fair Credit Reporting Act furnisher accuracy and dispute-response obligations; the Metro 2 format published by the Consumer Data Industry Association; the e-OSCAR dispute exchange.
- Scheme operating regulations for mandated submissions.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: prescribed format and schedule; bureau, regulator or scheme recipient.
- `required_fields`: `interfaces.interface_id`, `from_system`, `to_system`, `owner_org_id`, `protocol`, `frequency`, `direction`, `auth_method`, `data_classification`; the format version and schedule in the interface record; the data asset for the file.
- `verification_rules`: file validated before send; acknowledgment recorded; reconciliation run per cycle with differences raised as findings; returned disputes create cases with the landing timestamp.
- `evidence_requirements`: validation report, acknowledgment, reconciliation result and finding list per cycle; case ids for returned disputes.
- `waiver_policy` trigger: a file sent without validation, or a cycle without reconciliation.

---

## 4) Architecture (high-level design)

**Core components**
- **System of record**: the ledger or platform that holds the facts being furnished.
- **Furnishing gateway**: extracts, transforms to the prescribed format, validates, sends, receives, reconciles. The only system that speaks to the recipient.
- **Managed file transfer**: the transport, with key-based authentication and a schedule.
- **Orchestration**: knows when a file is due and when one is late.
- **Reconciliation store**: records sent, records acknowledged, differences and their disposition.
- **Case management**: receives returned disputes as cases with the statutory clock started at landing.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  SoR[(System of Record)] -->|extract| GW[Furnishing Gateway]
  GW -->|validate format| GW
  GW -->|prescribed file| MFT[Managed File Transfer]
  MFT -->|scheduled send| Recipient[Bureau / Regulator / Scheme]
  Recipient -->|acknowledgment, rejects| MFT
  Recipient -->|disputes, returns| MFT
  MFT --> GW
  GW -->|sent vs accepted| Recon[(Reconciliation Store)]
  GW -->|dispute cases| Cases[Case Management]
  Orch[Orchestration] -->|due / late| GW
  GW -->|cycle status| Telemetry[(Telemetry)]
```

**Mermaid (one furnishing cycle)**

```mermaid
sequenceDiagram
  autonumber
  participant O as Orchestration
  participant G as Furnishing Gateway
  participant S as System of Record
  participant R as Recipient
  participant C as Case Management

  O->>G: Cycle due
  G->>S: Extract (cycle window)
  S-->>G: Records
  G->>G: Transform + validate against format version
  alt Validation fails
    G-->>O: Cycle blocked (finding)
  else Valid
    G->>R: Send file (key-based auth, TLS)
    R-->>G: Acknowledgment / rejects
    G->>G: Reconcile sent vs accepted
    G-->>O: Differences as findings
  end
  R->>G: Dispute file lands
  G->>C: Create case (landing timestamp starts the clock)
```

**Data flows**
- System of record → gateway → recipient (prescribed file, outbound).
- Recipient → gateway → reconciliation store (acknowledgment, inbound).
- Recipient → gateway → case management (disputes, inbound).

**Key decisions**
- **Decision**: One gateway per prescribed exchange; the system of record never speaks to the recipient.
  - **Rationale**: Format changes, credentials and reconciliation have one owner and one place.
  - **Trade-offs**: An extra system to tier, operate and recover.
- **Decision**: Validation blocks the send.
  - **Rationale**: An invalid file accepted in part is harder to correct than a late one.
  - **Trade-offs**: A format change can stop a cycle; this is intended.
- **Decision**: A returned dispute is a case at landing, not at opening.
  - **Rationale**: The statutory clock runs from receipt.
  - **Trade-offs**: Cases are created before a person has looked; triage follows.

---

## 5) Pattern steps (how to implement)

1. **Name the obligation** — regulation or rule, format version, schedule, recipient, penalty for failure, business owner.
2. **Register the interfaces** — system of record → gateway, gateway → recipient, recipient → case management; `frequency`, `protocol`, `auth_method`, `data_classification`; the format version in the description.
3. **Register the data asset** — the file as a data asset with classification, retention and owner; lineage from the system of record.
4. **Build validation** — against the published format; block on failure; version the validator with the format.
5. **Build reconciliation** — compare sent and accepted per record; raise differences as findings with a disposition workflow.
6. **Wire the return path** — landing creates a case with the landing timestamp; route to the owning team.
7. **Instrument the cycle** — due, late, blocked, sent, acknowledged, reconciled, differences; alert on late and blocked.
8. **Retain the evidence** — validation report, acknowledgment, reconciliation per cycle for the retention period.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Key-based authentication and TLS on the transfer
- Validation before send; reconciliation after acknowledgment
- Case creation on dispute landing
- Evidence retained per cycle
- Alerts on late and blocked cycles

**Recommended**
- Format-version negotiation and a test exchange before the first live cycle after a change
- Encryption of the file at rest in the gateway and the transfer landing zone
- Automated disposition for known-benign differences, with the rule recorded

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.interface_id`, `from_system`, `to_system`, `owner_org_id`, `status`, `protocol`, `frequency`, `direction`, `auth_method`, `data_classification`
- `data_assets.data_asset_id` for the file, with `classification` and retention
- Interface → data asset transport relationship

**Verification rules (suggested)**
- Presence: gateway system exists and is the only source for the recipient interface.
- Cross-entity: the file data asset exists and is transported by the gateway interface.
- Conditional: if the cycle is Monthly, require reconciliation evidence per month.

**Evidence**
- Validation report, acknowledgment, reconciliation result, findings and dispositions per cycle; case ids for disputes with landing timestamps.

---

## 8) Operational considerations

- **Monitoring & alerting**: cycle late, cycle blocked, reject rate, difference count, dispute landing without case.
- **Logging**: per-record outcomes without reproducing the regulated payload in logs.
- **Runbooks**: format change, recipient outage, re-send after partial acceptance, dispute backlog.
- **SLOs**: cycle completed by the prescribed deadline; dispute case created within one hour of landing.
- **DR/backup**: the gateway is recoverable within one cycle; the reconciliation store is retained for the regulatory period.

---

## 9) Security & risk considerations

- **Authentication / authorization**: key-based transfer credentials in the secrets manager; rotation on schedule; least privilege on the landing zone.
- **Data classification**: furnishing files are regulated personal data; minimize to the prescribed fields.
- **Encryption**: in transit and at rest; files purged from the transfer zone after acknowledgment.
- **Threats and mitigations**:
  - Wrong file sent → validation + four-eyes on format change
  - Silent partial acceptance → per-record reconciliation
  - Dispute missed → case at landing + alert on landing without case

---

## 10) Compliance notes / exceptions

- A cycle sent without validation or reconciled late must be recorded as an exception with the compliance owner's acknowledgment.
- Any manual edit to a file before sending requires a recorded approval and is reported as a finding.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `regulatory-file-furnishing` (`27_PATTERNS/integration.yaml`), made of the `file-exchange` and `batch-tier` blocks; applied by the ledger-to-bureau-gateway, gateway-to-bureau and gateway-to-CRM interfaces in the reference model.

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
| Release Owner | EA / Compliance / Data Governance |

## Approval Record

| Field | Value |
|---|---|
| Circulated To | Not circulated yet |
| Review Window | Not set |
| Approval Status | Approved |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Compliance / Data Governance |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
