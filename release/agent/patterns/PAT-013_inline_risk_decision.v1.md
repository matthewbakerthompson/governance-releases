# PAT-013 — Inline Risk Decision in the Transaction Path (v1)
This pattern is a **reference implementation approach** for producing a fraud or risk decision inside a real-time transaction flow, against a time budget the calling system enforces, with a stated default when the decision does not arrive in time.

---

## Pattern metadata

- **Pattern ID**: `PAT-013`  
- **Name**: Inline Risk Decision in the Transaction Path  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Fraud Risk / Platform  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- A card authorization, a payment, or an application submission has to be scored for fraud or risk while the customer waits. The scoring system is operated by a different team, on a different release cadence, with models that change weekly. Without a pattern, each product wires its own scorer into its own path, with its own idea of what happens when the scorer is slow, and the business cannot say what its exposure is when the scorer is down.

**Outcome**
- One documented way to call a risk decision inline:
  - A **time budget** owned by the calling system and enforced by it
  - A **stated default** (approve, decline, or route to review) applied when the budget is exhausted, owned by the business, recorded as a decision
  - Features **precomputed** before the transaction arrives, so the budget is spent scoring, not computing
  - Every decision **traceable** to the model version and feature snapshot that produced it
  - Telemetry that shows budget consumption and default rate as first-class signals

---

## 2) When to use / when not to use

**Use this pattern when**
- A decision has to be made while a customer or counterparty waits, and the wait has a hard ceiling (authorization network timeouts, checkout abandonment).
- The decision is produced by a model or rule set that changes more often than the calling system does.
- The business can state what should happen when no decision arrives.

**Do not use this pattern when**
- The decision has no time budget: an application underwritten over a day should call the model platform directly (`PAT-017`) and does not need a scorer tuned for milliseconds.
- Neither default is acceptable. If the business cannot tolerate approving without a score **or** declining without a score, the pattern is being asked for an availability guarantee it cannot give; the calling system's own rules must carry the decision.
- The "decision" is a lookup with no model behind it, which is a rule in the calling system, not an inline scorer.

**Applicability rules (lightweight)**
- If an `interfaces.*` record has `frequency = Realtime` and the target system's purpose is fraud, risk or decision scoring, this pattern is recommended.
- If a work package introduces a model into an authorization or payment path, this pattern applies.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `INT-01` — Interfaces must be inventoried and owned
- `INT-02` — Interfaces must declare protocol frequency and direction
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-04` — Interfaces must protect data in transit
- `INT-05` — Interfaces must be designed for safe failure modes
- `INT-06` — Integrations must be observable
- `INT-10` — Critical interfaces should define throughput and protection expectations
- `INT-11` — Interfaces should support safe retry and idempotency where appropriate
- `APP-06` — Application dependencies must be explicit
- `APP-07` — Applications must handle errors and failures predictably
- `DATA-09` — Analytical and operational data uses must be delineated
- `DATA-10` — Data lineage and traceability must be supported where required
- `OPS-01` — Critical systems must have service tiering and operational ownership
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-04` — Critical systems must meet recovery expectations
- `OPS-07` — Critical systems should define SLOs and escalation expectations
- `OPS-08` — Capacity and performance expectations should be considered for critical systems
- `SEC-01` — Identity and authentication must be defined for access paths

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `SRD-03` — Make risk explicit and understandable
- `DEA-03` — Align data design with sensitivity and risk
- `SRO-01` — Design for sustainable scale
- `SRO-02` — Expect failure and design for recovery
- `SRO-03` — Make operability a first-class concern

**Where derived (references)**
- Card scheme authorization timeout rules (scheme operating regulations), as the origin of the time budget.
- Model risk management guidance (SR 26-2 / OCC Bulletin 2026-13, which superseded SR 11-7 / OCC 2011-12 in April 2026), as the origin of the traceability requirement.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: Realtime interface whose target scores fraud or risk; any model placed in an authorization or payment path.
- `required_fields`: `interfaces.interface_id`, `from_system`, `to_system`, `owner_org_id`, `protocol`, `frequency`, `direction`, `auth_method`, `data_classification`; the time budget and the default, recorded in the interface description or a dedicated field; `systems.service_tier` on the scorer.
- `verification_rules`: scorer tier equals or exceeds the caller's; a default is stated; budget consumption and default rate are emitted as metrics; model version is present on every decision record.
- `evidence_requirements`: the decision record naming the default and its owner; dashboard link showing budget and default rate; model registry link for the serving version.
- `waiver_policy` trigger: no stated default, or a scorer tiered below its caller.

---

## 4) Architecture (high-level design)

**Core components**
- **Calling system** (authorization switch, payment gateway, originations engine): owns the time budget and the default.
- **Inline scorer**: stateless service that assembles a feature vector from the cache, calls model serving, returns a score and a reason code.
- **Feature cache**: precomputed features keyed by customer, card or merchant, refreshed by a stream processor from the event feed.
- **Model serving**: versioned models from the registry (`PAT-017`), served behind an internal endpoint.
- **Stream processor**: consumes transaction events and maintains the feature cache ahead of the next transaction.
- **Telemetry**: budget consumption, default rate, score distribution, model version mix.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Caller[Calling System<br/>owns time budget + default] -->|score request<br/>mTLS| Scorer[Inline Scorer]
  Scorer -->|feature lookup| Cache[(Feature Cache)]
  Scorer -->|score| Serving[Model Serving]
  Serving -->|versions| Registry[(Model Registry)]
  Events[(Transaction Events)] --> Stream[Stream Processor]
  Stream -->|precomputed features| Cache
  Caller -->|budget consumed, default applied| Telemetry[(Telemetry)]
  Scorer -->|latency, score, model version| Telemetry
```

**Mermaid (decision within the budget)**

```mermaid
sequenceDiagram
  autonumber
  participant C as Calling System
  participant S as Inline Scorer
  participant F as Feature Cache
  participant M as Model Serving
  participant O as Telemetry

  C->>S: Score request (correlation_id, budget_ms)
  S->>F: Get features (key)
  F-->>S: Feature vector (snapshot_id)
  S->>M: Score (features, model=current)
  M-->>S: Score, reason codes, model_version
  alt Answer inside budget
    S-->>C: Decision (score, model_version, snapshot_id)
  else Budget exhausted
    C->>C: Apply stated default
    C-->>O: default_applied = true
  end
  C-->>O: budget_consumed_ms
  S-->>O: latency, model_version
```

**Data flows**
- Transaction events → stream processor → feature cache (ahead of time, asynchronous).
- Calling system → scorer → cache and model serving → calling system (inline, synchronous, bounded).
- Decision record (score, model version, feature snapshot, default applied) → the calling system's own store, for explainability and dispute handling.

**Key decisions**
- **Decision**: The calling system owns the time budget and enforces it; the scorer never blocks the caller.
  - **Rationale**: Only the caller knows the network's timeout and the business's tolerance.
  - **Trade-offs**: The scorer cannot "finish anyway"; a slow answer is discarded.
- **Decision**: The default is a written, owned business decision, not a code path nobody chose.
  - **Rationale**: Fail-open and fail-closed each have a loss; the business must pick one knowingly and revisit it as scorer availability changes.
  - **Trade-offs**: Requires a decision owner outside technology.
- **Decision**: Features are precomputed, not assembled inline.
  - **Rationale**: The budget is spent on scoring, and the features that need joins would blow it.
  - **Trade-offs**: Feature freshness lags the event stream; some signals are unavailable inline.

---

## 5) Pattern steps (how to implement)

1. **Write the budget and the default**
   - Record the time budget in milliseconds and its source (network timeout, checkout study).
   - Record the default (approve / decline / review) and its business owner.
   - Record both as an architecture decision; reference it from the interface record.

2. **Register the interface**
   - Create the `interfaces.*` record caller → scorer with `frequency = Realtime`, `protocol`, `direction`, `auth_method`, `data_classification`.
   - Reference the decision and the budget in the description (or dedicated fields where present).

3. **Tier the scorer**
   - Set `systems.service_tier` on the scorer to at least the caller's tier; the scorer's outage rate is the default rate.

4. **Build the feature path**
   - Identify the features the model needs; move every join to the stream processor; keep the cache keyed for a single lookup.
   - Record the cache as a data asset with its classification; it is a second copy of operational data.

5. **Serve models from the registry**
   - Serve only registered versions (`PAT-017`); put the model version on every response.

6. **Instrument the budget**
   - Emit budget consumed, default applied, score, model version and correlation id on every decision.
   - Alert on default rate and p99 budget consumption, not only on scorer errors.

7. **Rehearse the default**
   - Exercise the default in a controlled test at least annually; a default that has never fired is a claim.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Time budget and default recorded and owned
- Scorer tiered at or above the caller
- mTLS or equivalent between caller and scorer; least-privilege access to cache and serving
- Model version and feature snapshot on every decision record
- Default-rate and budget-consumption telemetry with alerts

**Recommended**
- Shadow scoring for new model versions before they take the decision
- Reason codes on every score, for adverse-action and dispute handling
- Regional cache placement with the caller

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.interface_id`, `from_system`, `to_system`, `owner_org_id`, `status`
- `interfaces.protocol`, `frequency`, `direction`, `auth_method`, `data_classification`
- `systems.service_tier` (scorer), `systems.platform_service_dependencies` (cache, serving, stream)
- Decision reference for the budget and the default

**Verification rules (suggested)**
- Presence: budget and default referenced from the interface record.
- Cross-entity: scorer tier ≥ caller tier; model serving references a registered model.
- Conditional: if the default is "approve", require the loss estimate and review cadence in the decision record.

**Evidence**
- Decision record link; dashboard link (default rate, budget p99); registry entry for the serving model; test record for the default rehearsal.

---

## 8) Operational considerations

- **Monitoring & alerting**: default rate, p99 budget consumption, cache hit rate, model version mix, scorer error rate.
- **Logging**: decision record per transaction with correlation id; no raw card numbers in logs.
- **Runbooks**: scorer degradation (what the default costs per hour), cache rebuild, model rollback.
- **SLOs**: scorer availability and latency SLOs derived from the budget.
- **DR/backup**: cache is rebuildable from the event stream; document rebuild time against the default rate it implies.

---

## 9) Security & risk considerations

- **Authentication / authorization**: mTLS caller → scorer; workload identity for cache and serving; no shared secrets.
- **Data classification**: feature cache holds derived data about cardholders; classify and protect accordingly.
- **Encryption**: in transit everywhere; cache encrypted at rest.
- **Model risk**: every decision traceable to a version; a model change is a change to the authorization path and follows that change process.
- **Threats and mitigations**:
  - Scorer unavailability → stated default + telemetry + tiering
  - Feature poisoning → stream processor input validation, cache write restricted to the processor
  - Model drift → monitoring (`PAT-017`), shadow scoring before promotion

---

## 10) Compliance notes / exceptions

- A scorer that cannot be tiered at the caller's level requires a waiver and a documented default-rate expectation.
- A default of "approve" above an agreed exposure threshold requires risk committee approval recorded as a decision.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `inline-risk-decision` (`27_PATTERNS/decisioning.yaml`), made of the `realtime-decision` block; applied by the authorization-to-fraud-scoring and originations-to-application-fraud interfaces in the reference model.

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
| Release Owner | EA / Fraud Risk / Platform |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Fraud Risk / Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
