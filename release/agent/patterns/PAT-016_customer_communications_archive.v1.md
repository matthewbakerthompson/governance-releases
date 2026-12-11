# PAT-016 — Customer Communications Generation and Archive (v1)
This pattern is a **reference implementation approach** for producing every regulated customer communication from reviewed templates through one service, delivering it, and archiving it with the evidence of delivery for as long as the retention schedule requires.

---

## Pattern metadata

- **Pattern ID**: `PAT-016`  
- **Name**: Customer Communications Generation and Archive  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Customer Servicing / Compliance  
- **Primary domain**: Application Architecture  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Statements, adverse action notices, change-in-terms notices, collections letters and dispute determinations are the most regulated output a consumer finance business produces. Left to each product, they are rendered by the system that decided they were due, sent through whatever channel that system had, and kept — if at all — in that system's own store. The question an examiner asks, "show me what this customer was told and when", has no single place to be answered from, and a notice that cannot be produced was never sent.

**Outcome**
- One communications service that:
  - Renders from **reviewed templates** under a governed change process
  - Receives **facts, not documents**, from the systems that decide a communication is due
  - **Delivers** through the customer's channel of record and records the delivery evidence
  - **Archives** the rendered document, the facts and the evidence together, under the retention schedule
  - Serves any past communication to servicing, disputes and examiners from the archive

---

## 2) When to use / when not to use

**Use this pattern when**
- The communication has regulatory content, a required timing, or a retention obligation.
- More than one system decides communications are due to the same customer.
- Delivery evidence may be required later (disputes, complaints, examinations).

**Do not use this pattern when**
- The message is operational with no regulatory content or retention requirement — a one-time passcode, a delivery notification — which the archive would keep for years for no reason anyone can name.
- A vendor is contracted to produce and archive the communication; the pattern then applies to the evidence we receive back, not to the production.

**Applicability rules (lightweight)**
- If a system emits a communication governed by a notice-content or retention control, it emits an event to the communications service rather than rendering.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `DATA-01` — Data ownership and stewardship must be defined
- `DATA-02` — Data must be classified and handled appropriately
- `DATA-04` — Data movement must be intentional and documented
- `DATA-07` — Data access must be controlled and appropriate
- `DATA-08` — Data retention and disposal must be managed
- `DATA-10` — Data lineage and traceability must be supported where required
- `APP-01` — Application ownership must be defined
- `APP-02` — Applications must have a defined purpose and scope
- `APP-03` — Application responsibilities must be clearly separated
- `APP-10` — Redundant application capabilities must be evaluated
- `INT-01` — Interfaces must be inventoried and owned
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-08` — Interfaces must have an explicit contract appropriate to protocol
- `SEC-06` — Data leakage prevention controls must exist for regulated flows
- `SEC-07` — Security logging and audit trails must support investigation for critical assets
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-12` — Operational documentation should be discoverable for critical services
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `GOV-04` — Governance evidence must be retained for auditability

**Derived from principles (IDs)**
- `BSA-04` — Align architecture to how the organization operates
- `SRC-02` — Reuse before building new capabilities
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRC-04` — Avoid creating isolated or one-off solutions
- `SRD-03` — Make risk explicit and understandable
- `DEA-04` — Design for responsible data use over time
- `SRO-04` — Prefer automation over manual intervention

**Where derived (references)**
- Periodic statement and change-in-terms notice requirements under consumer credit regulation; adverse action notice requirements; statutory debt collection notices; records retention schedules.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: regulated content, required timing or retention obligation.
- `required_fields`: `interfaces.*` records deciding system → communications service with `integration_style`, `auth_method`, `data_classification`; template identity and version on every archived document; the archive as a data asset with retention and owner.
- `verification_rules`: no regulated communication rendered outside the service; template changes approved under the change process; delivery evidence present for every archived document; archive retention matches the schedule.
- `evidence_requirements`: template approval record; archive entry with document, facts and delivery evidence; retention policy on the archive.
- `waiver_policy` trigger: a regulated communication produced outside the service.

---

## 4) Architecture (high-level design)

**Core components**
- **Deciding systems**: ledger, originations, collections, disputes — emit "communication due" events with the facts.
- **Communications orchestration**: decides channel, timing and template version; enforces notice timing.
- **Template management**: governed templates with review and approval.
- **Rendering**: produces the document from template and facts.
- **Delivery**: print, email, in-app, SMS, through providers, returning evidence.
- **Archive**: immutable store of document, facts, template version and delivery evidence, under retention.
- **Retrieval**: serving past communications to servicing, disputes and examiners.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Ledger[Ledger] -->|communication due + facts| Orch[Communications Orchestration]
  Orig[Originations] -->|event| Orch
  Coll[Collections] -->|event| Orch
  Disp[Disputes] -->|event| Orch
  Orch --> Tmpl[(Template Management)]
  Orch --> Render[Rendering]
  Tmpl --> Render
  Render --> Deliver[Delivery Providers]
  Deliver -->|evidence| Archive[(Archive)]
  Render -->|document + facts + template version| Archive
  Archive --> Retrieve[Retrieval]
  Retrieve --> Servicing[Servicing / Disputes / Examiners]
```

**Mermaid (one notice)**

```mermaid
sequenceDiagram
  autonumber
  participant D as Deciding System
  participant O as Orchestration
  participant T as Templates
  participant R as Rendering
  participant P as Delivery Provider
  participant A as Archive

  D->>O: Communication due (type, facts, due-by)
  O->>T: Resolve approved template version
  T-->>O: Template v
  O->>R: Render (template v, facts)
  R-->>O: Document
  O->>A: Archive document + facts + template v
  O->>P: Deliver via channel of record
  P-->>O: Delivery evidence
  O->>A: Attach evidence
  O-->>D: Sent (archive id, delivered-at)
```

**Data flows**
- Deciding systems → orchestration (facts, by event).
- Orchestration → rendering → delivery (document).
- Rendering and delivery → archive (document, facts, template version, evidence).
- Archive → retrieval (served on request).

**Key decisions**
- **Decision**: Deciding systems send facts; the service renders.
  - **Rationale**: Templates are governed once; a rendered document from a product is an ungoverned template.
  - **Trade-offs**: A contract per communication type, maintained centrally.
- **Decision**: Archive before delivery, attach evidence after.
  - **Rationale**: The archive is the record even if delivery fails; the failure is itself evidence.
  - **Trade-offs**: Archive entries without delivery evidence must be monitored.
- **Decision**: Templates are change-managed artifacts.
  - **Rationale**: Notice content is a control.
  - **Trade-offs**: Slower than editing a string, deliberately.

---

## 5) Pattern steps (how to implement)

1. **Inventory communications** — type, regulation, timing, channel, retention, deciding system.
2. **Define the event contract** — per type: facts required, due-by, customer and account references.
3. **Govern templates** — ownership, review, approval, versioning; map each type to a template.
4. **Register interfaces** — deciding system → service as events; service → providers; service → archive.
5. **Build the archive** — immutable, encrypted, retention-managed; document, facts, template version, evidence together.
6. **Wire delivery evidence** — per provider; alert on archive entries without evidence past the timing obligation.
7. **Expose retrieval** — to servicing, disputes and examiners with access control.
8. **Migrate producers** — one communication type at a time; retire product-side rendering.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Template versioning and approval
- Archive immutability, encryption at rest, retention schedule applied
- Delivery evidence per communication
- Event contract per communication type, with classification and authentication

**Recommended**
- Notice timing monitoring (due-by vs delivered-at) as a control metric
- Channel-of-record management with consent and preference history
- Accessibility variants produced from the same template version

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.*` deciding system → communications service, with `integration_style = Event`
- `data_assets.data_asset_id` for the archive, with `classification` and retention
- `systems.*` record for the communications service with owner and tier

**Verification rules (suggested)**
- Presence: every system governed by a notice-content control has an interface to the communications service.
- Cross-entity: the archive asset is mastered by the service and governed by the retention control.
- Conditional: if a type has a timing obligation, timing metrics exist.

**Evidence**
- Template approval records; archive entries with evidence; timing reports; retention policy configuration.

---

## 8) Operational considerations

- **Monitoring & alerting**: due-by breaches, rendering failures, provider delivery failures, archive entries without evidence.
- **Logging**: communication lifecycle per archive id; no document content in logs.
- **Runbooks**: provider outage (re-route channel), template rollback, re-delivery with evidence, archive retrieval for examination.
- **SLOs**: delivered within the type's timing obligation; retrieval within the examination response window.
- **DR/backup**: archive replicated; retention survives restore.

---

## 9) Security & risk considerations

- **Authentication / authorization**: workload identity for deciding systems; role-based retrieval with audit trail.
- **Data classification**: communications contain regulated personal and account data; archive is Restricted.
- **Encryption**: in transit and at rest; provider connections authenticated and encrypted.
- **Threats and mitigations**:
  - Wrong template version → approval gate + version on every archive entry
  - Missing evidence → archive-first + evidence monitoring
  - Unauthorized retrieval → access control + audit trail

---

## 10) Compliance notes / exceptions

- A regulated communication produced outside the service is an exception with a migration date.
- A template change outside the approval process is a finding against the notice-content control.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `customer-communication-archive` (`27_PATTERNS/communications.yaml`), made of the `document-services` block; applied by the originations, ledger, collections and statements interfaces into the document platform in the reference model.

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
| Release Owner | EA / Customer Servicing / Compliance |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Customer Servicing / Compliance |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
