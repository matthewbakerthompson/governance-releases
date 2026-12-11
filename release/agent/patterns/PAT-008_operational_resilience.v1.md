# PAT-008 — Operational Resilience & Observability Pattern (v1)

This is a **reference pattern** for making critical services resilient and operable at enterprise scale. It covers service tiering, the observability baseline (metrics, logs, traces, SLOs), alerting hygiene, incident response and communications, backup/restore and disaster recovery drills, and living operational documentation that teams can execute under stress.

---

## Pattern metadata

- **Pattern ID**: `PAT-008`  
- **Name**: Operational Resilience & Observability Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / SRE / Platform  
- **Primary domain**: Operability Reliability & Lifecycle  
- **TOGAF domain**: Technology Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Services reach production with uneven monitoring: noisy alerts, missing golden signals, no owner on-call, undocumented dependencies, and runbooks that were never tested. Incidents stretch because engineers cannot tell user impact from internal noise, and recovery steps are improvised—lengthening outages and eroding customer trust.

**Outcome**
- A declared service tier with explicit SLOs and error budgets, an observability stack that answers “what broke, for whom, and why” quickly, alert routes to accountable on-call rotations, a rehearsed incident response path (including comms and post-incident learning), and recovery procedures validated by game days or table-top exercises.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are launching or materially changing a customer-facing or revenue-impacting service.  
- You are promoting a system to a higher criticality tier or onboarding it to centralized on-call.  
- You are consolidating monitoring after a migration (e.g., datacenter to cloud) and need a consistent baseline.

**Do not use this pattern when**
- The artifact is a one-off research spike with no production SLA (still follow minimal logging for security, but full tiering may be waived explicitly).  
- Observability is owned entirely by a shared platform that already certifies the workload pattern—in that case reference the platform’s validated blueprint and only document deltas.

**Applicability rules (lightweight)**
- If `systems.service_tier` is Tier 1 or Tier 2 (or equivalent), this pattern’s verification checklist is expected before production promotion.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**

- `OPS-01` — Critical systems must have service tiering and operational ownership
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-03` — Critical systems must have incident response readiness
- `OPS-04` — Critical systems must meet recovery expectations
- `OPS-07` — Critical systems should define SLOs and escalation expectations
- `OPS-10` — Post-incident reviews should be performed for high-impact incidents
- `OPS-11` — Release and operational change procedures should support safe rollback
- `OPS-12` — Operational documentation should be discoverable for critical services
- `OPS-13` — Recovery capabilities must be tested on a defined cadence for critical systems

**Derived from principles (IDs)**
- `SRO-01` — Design for sustainable scale  
- `SRO-02` — Expect failure and design for recovery  
- `SRO-03` — Make operability a first-class concern  
- `SRO-04` — Prefer automation over manual intervention  

---

## 4) Architecture (high-level design)

**Core components**
- **Service**: the workload emitting telemetry from code and runtime (sidecars/agents as needed).  
- **Metrics store**: time-series backend for SLIs, SLO burn alerts, and capacity signals.  
- **Log pipeline**: structured logs with `trace_id` / `span_id` / `correlation_id`, redaction, and retention tiers.  
- **Trace backend**: distributed tracing for cross-service latency diagnosis.  
- **Alerting & notification**: alert rules with routing to on-call, severity model, and deduplication/grouping.  
- **Incident management**: ticketing or incident workflow tool integrated with chat for comms and timeline.

**Mermaid (observability stack — demo context)**

```mermaid
flowchart LR
  subgraph Workload
    SVC[Service / APIs]
  end

  subgraph Telemetry
    M[Metrics / SLIs]
    L[Structured Logs]
    T[Distributed Traces]
  end

  subgraph Operations
    A[Alerting / On-call]
    I[Incident Management]
    RB[Runbooks / Dashboards]
  end

  SVC -->|scrape / push| M
  SVC -->|agent / forwarder| L
  SVC -->|OTel exporter| T

  M --> A
  L --> A
  T --> A

  A -->|page / ticket| I
  RB --> I
  RB --> A
```

**Mermaid (incident response flow — sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant Mon as Monitoring / Alerting
  participant OC as On-call Engineer
  participant IM as Incident Commander / IM Tool
  participant Svc as Service Team
  participant Cust as Customer Comms (status page)

  Mon->>OC: Fire alert (severity, SLO burn, or synthetic failure)
  OC->>IM: Open incident + set severity + assign roles
  IM->>Svc: Notify owning team + stakeholders
  OC->>Svc: Triage using dashboards / logs / traces
  Svc-->>OC: Hypothesis + mitigation (rollback / feature flag / scale)
  OC->>IM: Update timeline + customer impact statement
  IM->>Cust: Post status update (initial + steady + resolved)
  Note over OC,Cust: Post-incident: blameless review, action items, error budget review
  IM-->>Mon: Tune alerts / SLO thresholds if needed
```

**Data flows**
- Service → metrics/logs/traces collectors → backends → dashboards and alert rules.  
- Alert → on-call → incident record → remediation actions logged with timestamps and links to graphs.  
- Post-incident → action items tracked to completion; SLO/error budget review in service review.

**Key decisions**
- **Decision**: Adopt OpenTelemetry for traces and (where practical) metrics to avoid vendor lock-in at the instrumentation layer.  
  - **Rationale**: Consistent context propagation and easier migration between observability vendors.  
  - **Trade-offs**: Requires library upgrades and training; some legacy stacks need bridges.  
- **Decision**: Tie alert severity to customer impact and SLO burn, not only infrastructure CPU.  
  - **Rationale**: Reduces alert fatigue and aligns response to actual harm.  
  - **Trade-offs**: Requires good SLI definitions and occasional recalibration after architecture changes.

---

## 5) Pattern steps (how to implement)

1. **Declare tier, ownership, and SLOs**  
   - Assign tier (e.g., 1–3), name technical and business owners, and document SLOs with SLIs and measurement windows (`OPS-07`).  
   - Set error budget policy: what happens when budget is exhausted (feature freeze, reliability sprint).

2. **Instrument golden signals and health**  
   - Expose `/health` and `/ready` meaningful to dependencies (`OPS-02`).  
   - Capture RED/USE style metrics appropriate to the workload (request rate, latency percentiles, errors, saturation).

3. **Standardize logs and traces**  
   - Structured JSON logs with stable field names; inject trace context (`OPS-02`).  
   - Define sampling for high-volume services with documented tail-sampling for errors.

4. **Build dashboards and SLO monitors**  
   - One-click “service overview” dashboard: SLO, dependencies, deployments, error budget burn (`OPS-02`, `OPS-07`).  
   - Synthetic checks for user-critical journeys where applicable.

5. **Configure alerting and on-call**  
   - Route pages to a named rotation; include backup escalation (`OPS-02`, `OPS-03`, `OPS-07`).  
   - Add runbook links directly on alerts; require multi-window burn alerts for SLOs to reduce flapping.

6. **Prepare incident response**  
   - Lightweight severity matrix, comms templates, and roles (incident commander, scribe, customer liaison) (`OPS-03`).  
   - Integrate with incident tool for timeline and post-incident review.

7. **Validate recovery**  
   - Document RTO/RPO; run restore test or failover drill on a schedule (`OPS-04`).  
   - Document rollback and feature-flag kill switches (`OPS-11`).

8. **Keep operational docs current**  
   - Dependency map, rate limits, known sharp edges, and “first 15 minutes” triage checklist (`OPS-12`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Service tier and owning team in the system catalog.  
- Health/readiness endpoints for orchestrated workloads.  
- Centralized log shipping with retention class aligned to data handled.  
- On-call routing for tier 1/2 production.  
- Incident command channel and severity rubric documented.

**Recommended**
- Automated canaries after deploy; automatic rollback on SLO regression where safe.  
- Error budget reporting in monthly service review.  
- Game days twice yearly for tier 1 services.

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `service_tier`, `service_owner`, `oncall_rotation_id`.  
- SLO definitions: SLI query, target, window.  
- Dashboard URL(s), alert policy IDs, synthetic check IDs (if any).  
- Runbook URLs linked from alerts.  
- Last backup/restore or failover drill date and outcome.

**Verification rules (suggested)**
- **Tier 1/2**: Must have traces on primary request path, SLO monitors, and paging alerts wired to a live rotation.  
- **Logs**: Spot-check presence of `correlation_id` or trace IDs on sampled requests.  
- **Incidents**: Random audit of last three incidents for timeline quality and linked dashboards.  
- **DR**: If RPO < 24h, require evidence of successful restore within policy.

**Evidence**
- Exported (sanitized) dashboard JSON or link, alert rule export, drill report PDF, post-incident review links.

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-008/`. Section 12 lists what a repository granted PAT-008 must contain. The checks read the claim, the catalog, the alert rules and the operational documents, so they apply to a service on any stack. Drills, audits and spot checks are attested by a named person in the governance registry. A service counts as Tier 1 or Tier 2 by its catalog record.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-008
  checks:
    - id: PAT-008.C01
      title: Claim is complete
      standards: [OPS-01, OPS-07, OPS-03]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Required capture fields (minimum): service_tier, service_owner, oncall_rotation_id; SLO definitions: SLI query, target, window; Dashboard URL(s), alert policy IDs, synthetic check IDs (if any); Runbook URLs linked from alerts; Last backup/restore or failover drill date and outcome"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-008.C02
      title: The service's tier and owner are the catalog's
      standards: [OPS-01]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Service tier and owning team in the system catalog."
      rules:
        - type: consistency
          agree:
            - [claim:tiering.service_tier, "context:service_tier"]
            - [claim:tiering.technical_owner, "context:owner"]
            - [claim:implementation_owner_org_id, "context:owner"]
    - id: PAT-008.C03
      title: Health and readiness are declared
      standards: [OPS-02]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Health/readiness endpoints for orchestrated workloads."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: health}
    - id: PAT-008.C04
      title: SLOs and an error budget policy are defined
      standards: [OPS-07]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Assign tier (e.g., 1–3), name technical and business owners, and document SLOs with SLIs and measurement windows (OPS-07); Set error budget policy: what happens when budget is exhausted (feature freeze, reliability sprint)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: slos}
    - id: PAT-008.C05
      title: SLO burn alerts page a named rotation, with runbook links
      standards: [OPS-02, OPS-03, OPS-07]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Tier 1/2: Must have traces on primary request path, SLO monitors, and paging alerts wired to a live rotation.; Route pages to a named rotation; include backup escalation (OPS-02, OPS-03, OPS-07).; Add runbook links directly on alerts; require multi-window burn alerts for SLOs to reduce flapping."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: oncall}
        - {type: alert_policy, file: observability/alerts.yaml}
    - id: PAT-008.C06
      title: Logs and traces carry shared correlation
      standards: [OPS-02]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Structured JSON logs with stable field names; inject trace context (OPS-02).; Centralized log shipping with retention class aligned to data handled."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: telemetry}
    - id: PAT-008.C07
      title: Incident response is prepared
      standards: [OPS-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Incident command channel and severity rubric documented.; Lightweight severity matrix, comms templates, and roles (incident commander, scribe, customer liaison) (OPS-03)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: incidents}
        - {type: markdown_sections, file: docs/incident-response.md, sections: [Severity, Roles, Communications]}
    - id: PAT-008.C08
      title: Recovery objectives and the drill schedule are stated
      standards: [OPS-04]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Document RTO/RPO; run restore test or failover drill on a schedule (OPS-04)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: recovery}
    - id: PAT-008.C09
      title: A successful restore is attested where RPO is under a day
      standards: [OPS-04]
      level: attestation
      checkpoints: [prod, operate]
      applies_when: "resilience.rpo_hours < 24"
      source_rule: "DR: If RPO < 24h, require evidence of successful restore within policy."
      rules:
        - {type: attested, statement: restore-drill, subject: tiering.component}
    - id: PAT-008.C10
      title: Rollback and kill switches are documented
      standards: [OPS-11]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Document rollback and feature-flag kill switches (OPS-11)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: rollback}
        - {type: markdown_sections, file: docs/runbook.md, sections: [Rollback]}
    - id: PAT-008.C11
      title: The operational documents are current
      standards: [OPS-12]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Dependency map, rate limits, known sharp edges, and “first 15 minutes” triage checklist (OPS-12)."
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Dependencies, Rate limits, Known sharp edges, First 15 minutes]}
    - id: PAT-008.C12
      title: The dashboard and the alerts' runbooks resolve
      standards: [OPS-02, OPS-12]
      level: runtime
      checkpoints: [prod, operate]
      source_rule: "Dashboard URL(s), alert policy IDs, synthetic check IDs (if any).; Runbook URLs linked from alerts."
      rules:
        - {type: links_resolve, refs: [observability.service_dashboard_url, alerting.alert_policies.*.runbook_url]}
    - id: PAT-008.C13
      title: Logs and incidents pass their audits
      standards: [OPS-02, OPS-03]
      level: attestation
      checkpoints: [operate]
      source_rule: "Logs: Spot-check presence of correlation_id or trace IDs on sampled requests.; Incidents: Random audit of last three incidents for timeline quality and linked dashboards."
      rules:
        - {type: attested, statement: log-correlation-spot-check, subject: tiering.component}
        - {type: attested, statement: incident-audit, subject: tiering.component}
```

---

## 8) Team implementation template (copy/paste)

Use this template to capture implementation-specific metadata and connect each applicable standard to proof.

```yaml
pattern_application:
  pattern_id: PAT-008
  implementation_name: "<service name>"
  change_reference: "<ticket/epic/cr-id>"
  implementation_owner_org_id: "<ORG-ID>"
  implementation_owner_contact: "<team alias>"

  tiering:
    service_tier: "<1|2|3>"
    business_owner: "<name or group>"
    technical_owner: "<name or group>"

  slos:
    - name: "<availability|latency|success rate>"
      sli_query_ref: "<link or id>"
      target: "<e.g., 99.9% monthly>"
      window: "<28d rolling|calendar month>"

  observability:
    metrics_platform: "<required>"
    logs_platform: "<required>"
    traces_platform: "<required for tier 1/2>"
    service_dashboard_url: "<required>"
    deployment_annotation: true

  alerting:
    oncall_rotation_id: "<required for tier 1/2>"
    alert_policies:
      - id: "<alert policy>"
        runbook_url: "<required>"
    noise_review_cadence: "monthly"

  incidents:
    im_tool_project: "<required>"
    status_page_component: "<if customer facing>"
    last_tabletop_date: "<iso date>"

  resilience:
    rto_rpo: "<documented>"
    last_restore_drill_date: "<iso date>"
    rollback_mechanism: "<blue/green|canary|flag|other>"

  standards_assertions:
    - standard_id: "OPS-07"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "SLO monitors attached to dashboards"
      evidence_links:
        - "<dashboard + SLO panel>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "OPS-03"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Playbook link on incident template"
      evidence_links:
        - "<incident response doc>"
      status: "PASS|WARN|FAIL|WAIVED"

  approval_and_exceptions:
    waiver_required: false
    waiver_reference: "<required if waiver_required=true>"
```

**Standards completion checklist**
- `OPS-01`: Tier and ownership in the system catalog.  
- `OPS-02`: Health signals, golden metrics, structured logs, traces and tuned alerts.  
- `OPS-02`: Incident readiness, on-call ownership, SLOs and escalation.  
- `OPS-02`, `OPS-04`, `OPS-11`, `OPS-12`: Tested recovery, post-incident review, safe change paths, current ops docs.

---

## 9) Operational considerations

- **Toil budget**: allocate time each sprint for alert tuning and dashboard debt—unowned dashboards rot quickly.  
- **Vendor incidents**: if observability SaaS is impaired, have a minimal fallback (e.g., local retention buffer, alternate region).  
- **Cost**: review high-cardinality metrics and log volumes; use sampling and aggregation deliberately, not by accident.  
- **Ownership churn**: runbook and on-call handover checklist when teams reorganize.

---

## 10) Security & risk considerations

- **Log content**: avoid PII in debug logs; use field-level redaction in the pipeline.  
- **Access to telemetry**: treat dashboards and trace UIs as sensitive— they can leak customer behavior; enforce RBAC and SSO.  
- **Alert channels**: protect webhook secrets; validate sources to prevent spoofed pages.  
- **Incident data**: classify incident tickets; restrict customer-identifying details in public status posts.

---

## 11) Compliance notes / exceptions

- Regulated workloads may require longer log retention and immutability—document the retention bucket and legal hold process.  
- If a startup path cannot meet full tracing on day one, record a time-bound waiver with explicit milestone to adopt `OPS-02`, approved by EA/SRE.

---

## 12) Reference implementation (optional)

- Demo: small three-service mesh with OTel, pre-built Grafana boards for RED metrics, SLO burn alerts, PagerDuty routing, and a scripted incident timeline in the IM tool (repository TBD).

**No block template.** PAT-008 applies to a service that exists or is being built, so it is applied to the service's repository by an apply-grant pull request (`backstage/templates/apply-grant/`, or `pattern_verify init --grant` locally). The claim comes from `backstage/templates/pat-008-resilience/claims/`. The worked example applies PAT-008 to `dispute-status-api`. Its first run's backlog, and the follow-up work that closes it, are in `examples/pattern-kits/pat-008/dispute-status-api.follow-up/`.

**Implementation contract**

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.pat-008.yaml` | Section 8 completed: tier and owners, health endpoints, SLOs and the error budget policy, telemetry, on-call and escalation rotations, alert policies with runbooks, incident tool and channel, RTO, RPO and the drill schedule, rollback. No placeholders. | C01, C03–C06, C08, C10 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Catalog entity | `catalog-info.yaml` | The service tier and owner the claim states | C02 |
| Alerts as code (Tier 1–2) | `observability/alerts.yaml` | Every alert links a runbook; paging alerts carry the claim's rotation; each SLO has burn-rate alerts over at least two windows | C05 |
| Incident response | `docs/incident-response.md` | Severity, roles and communications sections | C07 |
| Runbook | `docs/runbook.md` | Rollback; dependencies, rate limits, known sharp edges and the first 15 minutes | C10, C11 |
| Attestations (governance registry) | `attestations/` | A restore drill in force when RPO is under 24 hours (Prod); log spot checks and incident audits (Operate) | C09, C13 |
| Evidence links (Prod and Operate) | the claim's links | The dashboard and the alerts' runbooks resolve | C12 |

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
| Release Owner | EA / SRE / Platform |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / SRE / Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
