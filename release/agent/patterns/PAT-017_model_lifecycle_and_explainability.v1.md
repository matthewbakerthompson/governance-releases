# PAT-017 — Model Lifecycle and Decision Explainability (v1)
This pattern is a **reference implementation approach** for building, registering, serving and monitoring models that affect customers, so that any decision a model made can be explained after the fact from what the registry holds, and a drifting model is found by monitoring rather than by a regulator.

---

## Pattern metadata

- **Pattern ID**: `PAT-017`  
- **Name**: Model Lifecycle and Decision Explainability  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Credit Risk / Data Governance / Model Risk  
- **Primary domain**: Data Architecture & Information  
- **TOGAF domain**: Data Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Credit, fraud, collections-treatment and marketing models are built by different teams on different data, served from wherever was convenient — a notebook, a vendor's engine, a container somebody owns — and changed without the systems that call them noticing. When a customer asks why they were declined, or a model risk reviewer asks what a model was trained on, the answer is reconstructed from memory. Drift is discovered when outcomes move.

**Outcome**
- Every model that affects a customer is:
  - **Trained** on data the catalog describes, with lineage to the source
  - **Registered** with its version, training set, intended use, owner and approval
  - **Served** only from the registry, with the version on every response
  - **Monitored** for input drift, output drift and performance against the population it was built on
  - **Explainable**: a decision can be traced to the version, the features and the reason codes that produced it

---

## 2) When to use / when not to use

**Use this pattern when**
- A model's output decides or materially influences an outcome for a customer (approve, decline, price, treat, contact).
- The model changes more often than the systems that call it.
- Model risk management or adverse-action requirements apply.

**Do not use this pattern when**
- The analytics inform a person rather than decide for one; a dashboard is a dashboard, and the registry adds ceremony with no decision to explain.
- The logic is a rule or a lookup table written and reviewed as such; calling it a model gives it a lifecycle it does not need and hides that someone could just read it.

**Applicability rules (lightweight)**
- If a `systems.*` record serves scores to a decision engine, authorization path or treatment strategy, this pattern applies.
- If a work package introduces or replaces a model in a customer-affecting flow, this pattern applies.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `DATA-01` — Data ownership and stewardship must be defined
- `DATA-02` — Data must be classified and handled appropriately
- `DATA-03` — Authoritative sources of data must be identified
- `DATA-05` — Data duplication must be minimized and understood
- `DATA-06` — Data structures and definitions must be understandable
- `DATA-09` — Analytical and operational data uses must be delineated
- `DATA-10` — Data lineage and traceability must be supported where required
- `DATA-11` — Data quality expectations should be defined for critical datasets
- `APP-04` — Configuration must be externalized from application code
- `APP-05` — Applications must be designed to support change
- `APP-08` — Application logging must support operations and risk management
- `APP-09` — Application lifecycle states must be managed
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-05` — Operational changes must be automated and traceable
- `OPS-11` — Release and operational change procedures should support safe rollback
- `SEC-07` — Security logging and audit trails must support investigation for critical assets
- `SEC-11` — Regulated data should not be used in non-production without controls
- `GOV-04` — Governance evidence must be retained for auditability
- `GOV-08` — Significant decisions should be recorded and discoverable
- `AI-05` — AI systems must be evaluated before release and monitored in production
- `AI-10` — Customer-affecting AI decisions must be explainable and contestable
- `AI-11` — Consequential AI models must be validated under model risk management
- `AI-17` — Fairness and bias must be assessed for consequential use cases
- `AI-18` — AI incidents must have response, rollback, and post-incident review
- `AI-19` — AI systems must maintain model or system cards and intended-use documentation

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `SRD-03` — Make risk explicit and understandable
- `DEA-01` — Treat data as a shared enterprise asset
- `DEA-02` — Ensure data is understandable, discoverable, and traceable
- `DEA-03` — Align data design with sensitivity and risk
- `DEA-04` — Design for responsible data use over time
- `SRO-04` — Prefer automation over manual intervention

**Where derived (references)**
- Supervisory guidance on model risk management (SR 26-2 / OCC Bulletin 2026-13, which superseded SR 11-7 / OCC 2011-12 in April 2026); adverse action notice requirements (specific reasons for a decline); fair lending expectations on disparate impact monitoring.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: model output decides or materially influences a customer outcome.
- `required_fields`: the model registry as a system with owner and tier; the feature store as a data asset with classification, owner and lineage; `interfaces.*` records caller → serving with `auth_method` and `data_classification`; model version on every decision record.
- `verification_rules`: every served model is registered with training set, intended use and approval; monitoring exists and findings are owned; decision records carry version and reason codes; feature store data is classified and lineage is recorded.
- `evidence_requirements`: registry entry; approval record; monitoring dashboard and finding dispositions; sample decision trace.
- `waiver_policy` trigger: a model served outside the registry, or without monitoring.

---

## 4) Architecture (high-level design)

**Core components**
- **Feature store**: curated features from the landing zone, classified, with lineage; the same features for training and serving.
- **Training environment**: builds models from the feature store; records the training set.
- **Model registry**: versions, training sets, intended use, owner, approval state, promotion history.
- **Model serving**: serves registered versions behind an internal endpoint; returns version and reason codes.
- **Monitoring**: input drift, output drift, performance, fairness metrics; findings to the model owner.
- **Decision records**: kept by the calling systems, carrying version, feature snapshot and reason codes.
- **Catalog**: describes the feature store and the model as governed assets.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Landing[(Data Landing Zone)] -->|curated, lineage recorded| FS[(Feature Store)]
  FS --> Train[Training Environment]
  Train -->|version + training set| Reg[(Model Registry)]
  Reg -->|approved versions only| Serve[Model Serving]
  FS -->|serving features| Serve
  Callers[Decision Engines / Scorers] -->|score request| Serve
  Serve -->|score, version, reason codes| Callers
  Serve --> Mon[Monitoring]
  FS --> Mon
  Mon -->|findings| Owner[Model Owner]
  FS --> Cat[(Catalog)]
  Reg --> Cat
```

**Mermaid (promotion and a decision)**

```mermaid
sequenceDiagram
  autonumber
  participant DS as Data Scientist
  participant R as Registry
  participant A as Model Risk Approver
  participant S as Serving
  participant C as Calling System
  participant M as Monitoring

  DS->>R: Register version (training set, intended use, metrics)
  R->>A: Request approval
  A-->>R: Approved (or returned)
  R->>S: Promote version (shadow, then live)
  C->>S: Score request (features)
  S-->>C: Score, model_version, reason codes
  C->>C: Store decision record
  S-->>M: Inputs, outputs
  M-->>DS: Drift finding (owned, dispositioned)
```

**Data flows**
- Landing zone → feature store (curated, lineage recorded).
- Feature store → training → registry (version with training set).
- Registry → serving; feature store → serving; serving → callers (score with version).
- Serving and feature store → monitoring → owner (findings).

**Key decisions**
- **Decision**: Serve only from the registry.
  - **Rationale**: A model nobody registered cannot be explained or rolled back.
  - **Trade-offs**: Registration is a gate; a model that cannot say what it was trained on is stopped at the gate.
- **Decision**: One feature store for training and serving.
  - **Rationale**: Training/serving skew is the most common silent failure.
  - **Trade-offs**: A second copy of operational data with classification, masking and retention obligations.
- **Decision**: Monitoring findings are owned and dispositioned.
  - **Rationale**: A drift finding nobody acts on is a documented defect.
  - **Trade-offs**: Model owners carry an operational duty.

---

## 5) Pattern steps (how to implement)

1. **Inventory models** — every model affecting a customer: owner, use, caller, data, approval state.
2. **Stand up the registry** — version, training set reference, intended use, owner, approval, promotion state.
3. **Build the feature store** — from the landing zone, with lineage; classify it; register it in the catalog.
4. **Gate serving** — serving loads only approved versions; the version is on every response.
5. **Wire callers** — `interfaces.*` records caller → serving; decision records carry version, snapshot and reason codes.
6. **Monitor** — input and output drift, performance against baseline, fairness metrics; route findings to the owner.
7. **Define rollback** — previous approved version restorable within the caller's tolerance.
8. **Retain evidence** — registry history, approvals, monitoring findings and dispositions under the retention schedule.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Registry with approval state; serving gated on approval
- Model version and reason codes on every response
- Feature store classified, lineage recorded, registered in the catalog
- Monitoring with owned findings
- Rollback to the previous approved version

**Recommended**
- Shadow serving before promotion
- Fairness monitoring on protected-class proxies where regulation requires
- Masked or synthetic data for non-production training environments (`SEC-11`)

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.*` for the registry, serving and feature platform, with owner and tier
- `data_assets.data_asset_id` for the feature store, with `classification`, owner and lineage reference
- `interfaces.*` caller → serving, with `auth_method` and `data_classification`

**Verification rules (suggested)**
- Presence: every scoring interface targets the serving system; the serving system depends on the registry.
- Cross-entity: the feature store is read by training and serving and is governed by the data quality control.
- Conditional: if a model drives adverse action, reason codes are present on decision records.

**Evidence**
- Registry entry and approval; monitoring dashboard; finding dispositions; sample decision trace from a stored decision to the registered version.

---

## 8) Operational considerations

- **Monitoring & alerting**: drift metrics, serving latency and errors, version mix in production, finding backlog.
- **Logging**: score requests with correlation id and version; no raw personal data in logs.
- **Runbooks**: rollback, feature store rebuild, drift finding triage, emergency model suspension.
- **SLOs**: serving availability and latency per caller's budget (`PAT-013` where inline).
- **DR/backup**: registry and feature store backed up; serving recoverable with the last approved version.

---

## 9) Security & risk considerations

- **Authentication / authorization**: workload identity for callers; registry promotion restricted to approvers; training environments isolated from production serving.
- **Data classification**: feature store contains derived personal data; classify as the source requires; mask in non-production.
- **Encryption**: in transit and at rest for feature store and registry artifacts.
- **Threats and mitigations**:
  - Unregistered model in production → serving gate
  - Training/serving skew → one feature store
  - Silent drift → monitoring with owned findings
  - Data leakage into training → classification + masking controls

---

## 10) Compliance notes / exceptions

- A vendor-hosted model affecting customers is registered with the vendor's version identifier and monitored on our side; its training set is recorded as "vendor-held" and the exposure is recorded as a risk.
- A model served outside the registry is an exception with a dated migration plan and compensating monitoring.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `governed-model-lifecycle` (`27_PATTERNS/decisioning.yaml`), made of the `model-platform` and `data-governance` blocks; applied by the originations and fraud scoring interfaces into the model platform, and the feature refresh from the data platform, in the reference model.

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
| Release Owner | EA / Credit Risk / Data Governance / Model Risk |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Credit Risk / Data Governance / Model Risk |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
