# PAT-002 — Event Streaming Integration Pattern (v1)
This pattern is a **reference implementation approach** for integrating systems using an event bus (pub/sub) with explicit contracts, ownership, security controls, and operational telemetry.

---

## Pattern metadata

- **Pattern ID**: `PAT-002`  
- **Name**: Event Streaming Integration Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Platform  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-02-04  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Teams need to publish and consume domain events without creating fragile point-to-point integrations, while still preserving governance basics: **ownership, contracts, classification, authentication/authorization, failure handling, observability, and change management**.

**Outcome**
- A discoverable, governed event stream with:
  - Explicit owners for producers/consumers and the stream
  - A versioned schema/contract
  - Documented classification and access controls
  - Safe failure behavior (retries, DLQ [Dead-letter Queue] strategy)
  - Measurable operational telemetry (dashboards/alerts/runbooks as applicable)

---

## 2) When to use / when not to use

**Use this pattern when**
- You need one-to-many distribution of business events (multiple consumers).
- You want to decouple producers from consumer release cycles.
- You need replay/backfill capability (or at least controlled reprocessing).

**Do not use this pattern when**
- The interaction is a request/response operation requiring immediate synchronous outcome (use `PAT-001`).
- You are transferring large batch files on a schedule (use a batch/file pattern).

**Applicability rules (lightweight)**
- If an integration is **pub/sub** (Kafka topics, queues, AMQP exchanges, SNS/SQS fanout, etc.), this pattern is recommended.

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
- `INT-10` — Critical interfaces should define throughput and protection expectations
- `INT-11` — Interfaces should support safe retry and idempotency where appropriate
- `INT-12` — Interfaces must be reviewed and retired intentionally
- `APP-06` — Application dependencies must be explicit
- `SEC-01` — Identity and authentication must be defined for access paths

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `BSA-04` — Align architecture to how the organization operates
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRO-02` — Expect failure and design for recovery
- `SRO-03` — Make operability a first-class concern

---

## 4) Architecture (high-level design)

**Core components**
- **Producer system**: emits domain events (immutable facts) to the bus
- **Event bus / broker**: managed platform service that stores and delivers events
- **Schema registry / contract store**: versioned event schema (or equivalent) for producer/consumer alignment
- **Consumer system(s)**: subscribe and process events
- **Telemetry**: logs/metrics/traces for producer, broker, and consumers
- **Authn/Z**: platform identity/IAM for producer/consumer principals

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Producer[Producer System] -->|publish events| Bus[(Event Bus / Broker)]
  Bus -->|deliver events| ConsumerA[Consumer A]
  Bus -->|deliver events| ConsumerB[Consumer B]

  Producer -->|schema publish / reference| Schema[(Schema Registry / Contract Store)]
  ConsumerA -->|schema fetch| Schema
  ConsumerB -->|schema fetch| Schema

  Producer -->|logs/metrics/traces| Telemetry[(Telemetry / Observability)]
  ConsumerA -->|logs/metrics/traces| Telemetry
  ConsumerB -->|logs/metrics/traces| Telemetry
  Bus -->|platform telemetry| Telemetry

  Producer -->|auth/IAM| IAM[(Identity / IAM)]
  ConsumerA -->|auth/IAM| IAM
  ConsumerB -->|auth/IAM| IAM
```

**Mermaid (delivery + failure handling sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant P as Producer System
  participant B as Event Bus / Broker
  participant C as Consumer System
  participant D as Dead-letter Queue (DLQ)
  participant O as Telemetry / Observability

  P->>B: Publish event (TLS) + auth
  B-->>P: Ack (or error)

  B->>C: Deliver event
  alt Consumer success
    C-->>B: Ack/commit offset
  else Consumer failure
    C-->>B: Nack / retry (bounded)
    Note over B,C: Retry policy applies (backoff, max attempts)
    B->>D: After max attempts, send to DLQ
  end

  Note over P,C: Emit logs/metrics/traces<br/>(include interface_id + correlation_id + event_type)
  P-->>O: Telemetry
  C-->>O: Telemetry
  B-->>O: Telemetry
```

**Data flows**
- Producer → Bus (publish)
- Bus → Consumers (delivery)
- Optional: DLQ for poison messages and bounded retries

**Key decisions**
- **Decision**: Treat events as **contracts** (schemas) and version them intentionally.
  - **Rationale**: Consumers can evolve safely; enables backward/forward compatibility practices.
  - **Trade-offs**: Requires schema governance discipline and planned breaking changes.

- **Decision**: Model the event bus as a **platform service dependency** and represent integrations as interface records.
  - **Rationale**: Preserves “from/to system” modeling while capturing pub/sub topology.
  - **Trade-offs**: Requires a consistent convention for topics/streams in interface metadata.

---

## 5) Pattern steps (how to implement)

1. **Define the event stream**
   - Define event names, semantics, and ownership (producer owner + stream owner).
   - Define classification (regulated/sensitive vs not).
   - Define retention and replay expectations (where supported by platform).

2. **Publish a versioned contract**
   - Create/update an event schema (e.g., Avro/JSON schema/Protobuf).
   - Adopt compatibility rules (e.g., backward compatible by default; breaking changes require migration plan + deprecation window).

3. **Create / update interface inventory records**
   - Represent the integration in the interface catalog (at minimum):
     - Producer → Bus (publish interface)
     - Bus → Consumer (consume interface) for each consumer (or one per consumer group, per your modeling convention)
   - Populate core fields: `interface_id`, `from_system`, `to_system`, `owner_org_id`, `status`
   - Populate: `protocol`, `frequency`, `direction`
   - Populate: `data_classification` and `auth_method` when applicable
   - Reference topic/stream name + schema version in the interface description (or dedicated fields if present)

4. **Implement authentication + encryption**
   - Use platform-supported auth (service principals/roles, short-lived tokens, mTLS where supported).
   - Enforce encryption in transit (TLS).
   - Implement least-privilege publish/subscribe permissions.

5. **Design safe failure handling**
   - Use **bounded retries** (attempt caps + exponential backoff).
   - Define poison message handling and DLQ behavior.
   - Ensure consumer processing is **idempotent** where replay/retry is possible.

6. **Make the stream observable**
   - Log/trace event processing with: `interface_id`, `event_type`, `correlation_id`, outcome classification.
   - Implement dashboards/alerts for critical streams (lag, DLQ depth, error rates, throughput).

7. **Plan lifecycle + review**
   - Define review cadence for critical streams.
   - Retire unused topics/consumers intentionally; update interface lifecycle status.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Authentication method declared and implemented (publish + subscribe)
- TLS (or equivalent) for broker connections
- Versioned schema/contract reference is discoverable
- Bounded retries and a defined poison-message strategy for critical streams
- Telemetry exists (logs/metrics; alerts for critical streams)

**Recommended**
- Schema registry with compatibility enforcement
- DLQ for poison messages on critical streams
- Consumer lag SLOs for critical streams

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.interface_id`
- `interfaces.from_system`
- `interfaces.to_system`
- `interfaces.owner_org_id`
- `interfaces.status`
- `interfaces.protocol`
- `interfaces.frequency`
- `interfaces.direction`
- `interfaces.data_classification` (when sensitive)
- `interfaces.auth_method` (when applicable)
- `systems.platform_service_dependencies` (event bus dependency for producer/consumers)

**Verification rules (suggested)**
- Presence: required interface fields are populated for producer→bus and bus→consumer relationships per modeling convention
- Cross-entity: referenced systems exist; event bus exists as a platform service/system record
- Conditional:
  - If classification indicates regulated/sensitive, require `auth_method` + encryption-in-transit evidence
  - If stream is critical, require observability evidence (dashboards/alerts) and a failure handling strategy (retry/DLQ)
  - If retries/replay are enabled, require idempotency evidence for consumer processing

**Evidence**
- Schema/contract link (registry entry or repo artifact)
- IAM policy/role reference for publish/subscribe
- Dashboard/alert policy link(s)
- Runbook link(s) for critical streams

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-002/`. Section 11 lists what an event stream repository must contain. The contract rules read AsyncAPI 3. The Terraform rules read the topics, access control lists and schema registry settings (today, Kafka through the `confluent` provider). A stream is critical when its service tier is Tier 1 or Tier 2. The compatibility check compares the contract with the one at the pull request's base.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-002
  settings: config/stream.yaml
  rule_defaults:
    stack: terraform
    environments_from: settings.environments
    production: prod
  checks:
    - id: PAT-002.C01
      title: Claim is complete
      standards: [INT-01, INT-02]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Presence: required interface fields are populated for producer→bus and bus→consumer relationships per modeling convention; Define retention and replay expectations (where supported by platform)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-002.C02
      title: The systems and the event bus exist in the catalog
      standards: [INT-01, APP-06]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Cross-entity: referenced systems exist; event bus exists as a platform service/system record"
      rules:
        - {type: catalog_ref, kind: System, refs: [interfaces.*.from_system, interfaces.*.to_system, systems.event_bus_system_id, systems.platform_service_dependencies]}
    - id: PAT-002.C03
      title: Sensitive streams declare authentication and encryption in transit
      standards: [INT-03, INT-04, SEC-01]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "If classification indicates regulated/sensitive, require auth_method + encryption-in-transit evidence"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: sensitive_auth}
    - id: PAT-002.C04
      title: The contract is versioned and every event has a schema
      standards: [INT-07, INT-08]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Versioned schema/contract reference is discoverable; Create/update an event schema (e.g., Avro/JSON schema/Protobuf)."
      rules:
        - {type: asyncapi, rules: [asyncapi-3, versioned, payload-schemas]}
    - id: PAT-002.C05
      title: Broker connections use TLS
      standards: [INT-04]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "TLS (or equivalent) for broker connections; Enforce encryption in transit (TLS)."
      rules:
        - {type: asyncapi, rules: [tls-servers]}
    - id: PAT-002.C06
      title: Publish and subscribe are authenticated, with least privilege
      standards: [SEC-01, INT-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Authentication method declared and implemented (publish + subscribe); Implement least-privilege publish/subscribe permissions."
      rules:
        - {type: asyncapi, rules: [server-security]}
        - {type: tf_policy, resources: confluent_kafka_acl, inputs: {permission: {equals: ALLOW}, pattern_type: {equals: LITERAL}, operation: {one_of: [READ, WRITE]}, resource_type: {one_of: [TOPIC, GROUP]}}}
        - {type: tf_stream_access, scope: publish_subscribe}
    - id: PAT-002.C07
      title: Contract changes stay compatible, or are planned breaks
      standards: [INT-07, INT-08]
      level: artifact
      checkpoints: [pr]
      source_rule: "Adopt compatibility rules (e.g., backward compatible by default; breaking changes require migration plan + deprecation window)."
      rules:
        - {type: asyncapi, rules: [compatibility]}
        - {type: tf_policy, resources: confluent_subject_config, require: 0, inputs: {compatibility_level: {equals_claim: contract.compatibility}}}
    - id: PAT-002.C08
      title: Critical streams have bounded retries and a dead-letter topic per consumer
      standards: [INT-05]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Bounded retries and a defined poison-message strategy for critical streams; Use bounded retries (attempt caps + exponential backoff); Define poison message handling and DLQ behavior."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: failure_handling}
        - {type: tf_stream_access, scope: dead_letter}
    - id: PAT-002.C09
      title: Consumers deduplicate on a key every event carries
      standards: [INT-11, INT-05]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "If retries/replay are enabled, require idempotency evidence for consumer processing; Ensure consumer processing is idempotent where replay/retry is possible."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: idempotency}
        - {type: asyncapi, rules: [idempotency-keys], keys: interfaces.*.consumer.idempotency_key}
    - id: PAT-002.C10
      title: Critical streams alert on lag, dead letters, errors and throughput
      standards: [INT-06, INT-10]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "If stream is critical, require observability evidence (dashboards/alerts) and a failure handling strategy (retry/DLQ); Implement dashboards/alerts for critical streams (lag, DLQ depth, error rates, throughput)."
      rules:
        - {type: alerts_defined, file: observability/alerts.yaml, signals: [consumer_lag, dlq_depth, error_rate, throughput], label: topic, value: stream.topic}
    - id: PAT-002.C11
      title: Events carry a correlation ID, and processing logs the stream's identifiers
      standards: [INT-06]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Log/trace event processing with: interface_id, event_type, correlation_id, outcome classification."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: logging}
        - {type: asyncapi, rules: [correlation-id]}
    - id: PAT-002.C12
      title: No credentials in source
      standards: [SEC-01]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Secrets management: no secrets in code; use approved secret store"
      rules:
        - {type: no_secrets}
    - id: PAT-002.C13
      title: Metadata agrees with the contract and the code
      standards: [INT-01, INT-07]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Reference topic/stream name + schema version in the interface description (or dedicated fields if present)"
      rules:
        - {type: asyncapi, rules: [matches-claim]}
        - type: consistency
          agree:
            - [claim:stream.topic, claim:interfaces.*.topic, "entities:Resource:topic"]
            - [claim:contract.version, claim:interfaces.*.schema_version]
            - [claim:contract.registry_subject, terraform:confluent_schema.subject_name]
            - [claim:implementation_owner_org_id, component:spec.owner]
            - [claim:systems.producer_system_id, component:spec.system]
    - id: PAT-002.C14
      title: Critical streams have a runbook for replay, dead letters and recovery
      standards: [INT-05, INT-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Runbooks: replay/backfill procedures; DLQ triage; consumer recovery steps"
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Replay and backfill, DLQ triage, Consumer recovery]}
    - id: PAT-002.C15
      title: Dashboard, alert policy and runbook links resolve
      standards: [INT-06]
      level: runtime
      checkpoints: [prod, operate]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Dashboard/alert policy link(s); Runbook link(s) for critical streams"
      rules:
        - {type: links_resolve, refs: [observability.dashboard_link, observability.alert_policy_link, observability.runbook_link]}
    - id: PAT-002.C16
      title: Events carry only declared fields, and the contract states their classification
      standards: [INT-09]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Data classification: minimize payload to required fields; avoid sensitive data unless justified; document classification"
      rules:
        - {type: asyncapi, rules: [closed-payloads, classification], classification: stream.data_classification}
    - id: PAT-002.C17
      title: Critical streams have a review cadence and a retirement procedure
      standards: [INT-12]
      level: declaration
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Define review cadence for critical streams; Retire unused topics/consumers intentionally; update interface lifecycle status."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: lifecycle}
```

---

## 8) Operational considerations

- **Monitoring & alerting**: consumer lag, DLQ depth, error rate, publish failures, throughput
- **Logging**: structured event processing logs; avoid sensitive payload logging
- **Runbooks**: replay/backfill procedures; DLQ triage; consumer recovery steps
- **SLOs** (if applicable): lag/latency expectations for critical consumers
- **DR/backup** (if applicable): follow platform posture for broker durability

---

## 9) Security & risk considerations

- **Authentication / authorization**: least privilege publish/subscribe rights; prefer short-lived credentials
- **Data classification**: minimize payload to required fields; avoid sensitive data unless justified; document classification
- **Encryption**: in transit; follow platform key management guidance if applicable
- **Secrets management**: no secrets in code; use approved secret store
- **Threats and mitigations**:
  - Poison messages → bounded retries + DLQ (Dead-letter Queue) + runbooks
  - Unauthorized subscriptions → IAM policy controls + audit logging
  - Schema drift → schema registry + compatibility rules + change communication

---

## 10) Compliance notes / exceptions

- If a producer/consumer cannot meet encryption/auth requirements due to legacy constraints, a waiver may be required and the work routes to permitting.
- If a consumer cannot be made idempotent for replay/retry scenarios, document the risk and define compensating controls (and seek explicit approval where required).

---

## 11) Reference implementation (optional)

**Template**: `backstage/templates/pat-002-stream/` (stack: `terraform`, Kafka through the `confluent` provider, contract in AsyncAPI 3). It generates the repository that owns one stream: the topic and a dead-letter topic per consumer, the publish and subscribe grants, the contract and its event schema registered under a compatibility rule, alerts and a runbook. Consumers join by pull request to that repository. A rendered example, with sample interface records for one producer and two consumers, lives in `examples/pattern-kits/pat-002/casewright-case-events/`. The schema evolution examples are in `scripts/testing/pattern_verify/test_pat002_kit.py` and `docs/governance/PAT-002_EVENT_STREAM_KIT_WALKTHROUGH.md`. The producer and consumer code lives in their own repositories and is not checked here.

**Implementation contract (expected code and metadata)**

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.yaml` | The section 7 capture fields, as one interface record per relationship: producer to bus (`Publish`, with the producer's service account) and bus to each consumer (`Subscribe`, with its service account, consumer group, retry policy, dead-letter topic and deduplication key). The stream's topic, classification, retention and replay; the contract's version and compatibility rule; review cadence and retirement. No placeholders. | C01, C03, C08, C09, C11, C17 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Systems | the catalog | The producer, every consumer and the event bus are System records | C02 |
| Contract | `api/asyncapi.yaml` | AsyncAPI 3; `info.version` semantic; TLS servers (`kafka-secure`) with security on each; a channel at the claim's topic; every message with a payload schema, a `correlationId` it declares, and the deduplication key required; `info.x-data-classification` as the claim says | C04, C05, C06, C09, C11, C13, C16 |
| Event schema | `api/schemas/*.json` | JSON Schema, closed at every level (`additionalProperties: false`). On a pull request, compatible with the base under the claim's rule, or a new major version with `contract.breaking_change` (migration plan, deprecation window) in the claim | C07, C16 |
| Topics and registry | `stream/main.tf` | The topic, a dead-letter topic per consumer, the schema subject named in the claim, with the claim's compatibility level | C06, C07, C08, C13 |
| Access | `stream/access.tf` | Literal `ALLOW` grants of `READ` or `WRITE` on topics and consumer groups only, to service accounts looked up by name. The grants match the interface records: the producer writes the topic; each consumer reads the topic and its group and writes its dead-letter topic; a retired consumer has none | C06, C08 |
| Secrets | whole repository | No credentials in source; cluster credentials come from the pipeline's environment | C12 |
| Alerts as code (Tier 1–2) | `observability/alerts.yaml` | Consumer lag, dead-letter, error-rate and throughput alerts labelled with the topic | C10 |
| Runbook (Tier 1–2) | `docs/runbook.md` | Replay and backfill, DLQ triage and consumer recovery sections | C14 |
| Evidence links (Tier 1–2, Prod and Operate) | the claim's `observability` links | Dashboard, alert policy and runbook links resolve | C15 |

**Other stacks.** The claim, catalog, contract, alert and runbook checks are stack-neutral. The topic and access rules are written for Kafka through the `confluent` provider. A template for another broker (for example Azure Service Bus or Amazon SNS and SQS) ships equivalent rules under the same check IDs. Until it does, those checks report `SKIPPED`, never `PASS`.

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
| Release Owner | EA / Platform |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
