# PAT-001 — Standard API Integration Pattern (v1)
This is a **reference pattern** teams can copy to implement a well-governed, observable integration between two internal systems using a versioned API contract.

---

## Pattern metadata

- **Pattern ID**: `PAT-001`  
- **Name**: Standard API Integration Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Platform  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-02-04  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Teams need a consistent way to integrate systems without reinventing how we do ownership, contracts, auth, classification, observability, and dependency documentation.

**Outcome**
- A discoverable interface record, with clear owners, defined protocol/frequency/direction, explicit contract reference, classification/auth, and operational telemetry sufficient for troubleshooting.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are creating or changing a system-to-system integration.
- You can represent the integration as an API-style interface with a clear consumer and producer.

**Do not use this pattern when**
- The integration is batch file transfer with offline scheduling (use a batch/file pattern instead).
- The integration is event streaming/pub-sub (use an event streaming pattern instead).

**Applicability rules (lightweight)**
- If a change introduces `interfaces.*` records, this pattern is recommended.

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
- `INT-11` — Interfaces should support safe retry and idempotency where appropriate
- `APP-06` — Application dependencies must be explicit
- `SEC-01` — Identity and authentication must be defined for access paths

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `BSA-04` — Align architecture to how the organization operates
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRD-01` — Address security and risk early
- `SRO-03` — Make operability a first-class concern

---

## 4) Architecture (high-level design)

**Core components**
- **Producer system**: serves the API (or publishes the endpoint)
- **Consumer system**: calls the API
- **Authn/Z**: enterprise identity provider + token validation (method depends on platform)
- **Telemetry**: logs + metrics + alerting for the integration

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Consumer[Consumer System] -->|API call| Producer[Producer System]

  Consumer -->|logs/metrics/traces| Telemetry[(Telemetry / Observability)]
  Producer -->|logs/metrics/traces| Telemetry

  Consumer -->|token request| IdP[(Enterprise IdP)]
  IdP -->|token| Consumer
  Consumer -->|token| Producer
```

**Mermaid (request sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant C as Consumer System
  participant I as Enterprise IdP
  participant P as Producer System
  participant O as Telemetry / Observability

  C->>I: Request token (per approved auth method)
  I-->>C: Token
  C->>P: Call API (TLS) + token
  P-->>C: Response (success/fail)

  Note over C,P: Emit integration logs/metrics/traces<br/>(include interface_id + correlation_id)
  C-->>O: Send telemetry
  P-->>O: Send telemetry
```

**Data flows**
- Consumer → Producer (request)
- Producer → Consumer (response)
- Both systems emit logs/metrics to enterprise telemetry stack

**Key decisions**
- **Decision**: Use a versioned contract (OpenAPI, JSON schema, etc.) stored in a repo and referenced from the interface record.
  - **Rationale**: Enables change safety and downstream impact analysis.
  - **Trade-offs**: Requires discipline for versioning/deprecation and keeping docs current.

---

## 5) Pattern steps (how to implement)

1. **Create / update `interfaces.csv` record**
   - Set `interface_id`, `from_system`, `to_system`, `owner_org_id`, `status`
   - Populate `protocol`, `frequency`, `direction`
   - Populate `data_classification` and `auth_method` where applicable
   - Add contract reference in the interface description (or a dedicated contract field if present)

2. **Implement authentication and encryption-in-transit**
   - Ensure auth method is implemented as described in `interfaces.auth_method`
   - Ensure TLS (or equivalent) for the chosen protocol

3. **Design safe failure behavior**
   - Define timeouts, bounded retries, and error handling behavior for expected failure modes
   - Where retries are possible, define an idempotency strategy (e.g., idempotency keys for POST-like operations)

4. **Make the integration observable**
   - Ensure logs include: interface identifier, correlation id, failure reason class
   - Create dashboards/alerts for critical integrations

5. **Version changes**
   - If the contract change is breaking: publish a migration plan + deprecation window

---

## 6) Required configuration / standards-aligned defaults

**Required**
- TLS enabled for the interface (as applicable)
- Authentication method declared and implemented
- Logging/monitoring artifacts exist for critical tiers

**Recommended**
- Idempotency/retry strategy for requests where repetition is possible
- Consumer timeouts and bounded retries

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
- `systems.platform_service_dependencies` (when integration introduces platform dependencies)

**Verification rules (suggested)**
- Presence: required interface fields are populated
- Cross-entity: `from_system` and `to_system` exist in `systems.csv`
- Conditional:
  - If `data_classification` indicates regulated/sensitive, require `auth_method` + encryption-in-transit evidence
  - If retries are used, require idempotency strategy evidence (header/key approach or equivalent)
  - If integration is critical, require observability evidence links

**Evidence**
- Contract link (OpenAPI/schema)
- Dashboard / alert policy link(s)
- Runbook link (for critical integrations)

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-001/`. Section 12 lists the code and metadata these checks expect.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-001
  checks:
    - id: PAT-001.C01
      title: Claim is complete
      standards: [INT-01, INT-02]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Presence: required interface fields are populated"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-001.C02
      title: Consumer and producer systems exist in the catalog
      standards: [INT-01, APP-06]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Cross-entity: from_system and to_system exist in systems.csv"
      rules:
        - {type: catalog_ref, kind: System, refs: [interface_record.from_system, interface_record.to_system]}
    - id: PAT-001.C03
      title: Sensitive interfaces declare authentication and encryption in transit
      standards: [INT-03, INT-04, SEC-01]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "If data_classification indicates regulated/sensitive, require auth_method + encryption-in-transit evidence"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: sensitive_auth}
    - id: PAT-001.C04
      title: Contract is versioned, TLS-only and secured
      standards: [INT-04, INT-07, INT-08, SEC-01]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Use a versioned contract (OpenAPI, JSON schema, etc.) stored in a repo and referenced from the interface record."
      rules:
        - {type: openapi, rules: [openapi-3, https-servers, security-schemes, global-security, versioned-paths, error-responses, correlation-header], public_operations: [health]}
    - id: PAT-001.C05
      title: Retries have an idempotency strategy and a timeout
      standards: [INT-05, INT-11]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "If retries are used, require idempotency strategy evidence (header/key approach or equivalent)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: retry_idempotency}
    - id: PAT-001.C06
      title: Dashboard, alert policy and runbook links resolve
      standards: [INT-06]
      level: runtime
      checkpoints: [prod, operate]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "If integration is critical, require observability evidence links"
      rules:
        - {type: links_resolve, refs: [observability.dashboard_link, observability.alert_policy_link, observability.runbook_link]}
    - id: PAT-001.C07
      title: Code implements exactly the operations in the contract
      standards: [INT-07, INT-08]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Use a versioned contract (OpenAPI, JSON schema, etc.) stored in a repo and referenced from the interface record."
      rules:
        - {type: routes_match_contract, stack: python-fastapi, code_root: src, public_operations: [health]}
    - id: PAT-001.C08
      title: Every secured operation rejects calls without a token
      standards: [SEC-01, INT-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Ensure auth method is implemented as described in interfaces.auth_method"
      rules:
        - {type: routes_require_dependency, stack: python-fastapi, code_root: src, dependency: verify_token, public_operations: [health]}
        - {type: conformance, probe: unauthenticated_rejected, public_operations: [health]}
    - id: PAT-001.C09
      title: Correlation ID is propagated and logged with the interface ID
      standards: [INT-06]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Ensure logs include: interface identifier, correlation id, failure reason class"
      rules:
        - {type: middleware_registered, stack: python-fastapi, code_root: src, middleware: CorrelationIdMiddleware}
        - {type: conformance, probe: correlation_logged, public_operations: [health]}
    - id: PAT-001.C10
      title: Outbound calls set a timeout and retries are bounded
      standards: [INT-05]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Define timeouts, bounded retries, and error handling behavior for expected failure modes"
      rules:
        - {type: http_clients_have_timeout, stack: python-fastapi, code_root: src}
        - {type: config_bounds, file: config/integration.yaml, path: outbound.retry.max_attempts, min: 1, max: 5}
    - id: PAT-001.C11
      title: POST operations require and honour an Idempotency-Key
      standards: [INT-11]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Where retries are possible, define an idempotency strategy (e.g., idempotency keys for POST-like operations)"
      rules:
        - {type: openapi, rules: [idempotency-header-on-post], public_operations: [health]}
        - {type: conformance, probe: idempotent_replay}
    - id: PAT-001.C12
      title: No credentials in source
      standards: [SEC-01]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Secrets management: no secrets in code; use approved secret store"
      rules:
        - {type: no_secrets}
    - id: PAT-001.C13
      title: Metadata agrees with the code
      standards: [INT-01, INT-07]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Add contract reference in the interface description (or a dedicated contract field if present)"
      rules:
        - {type: consistency}
    - id: PAT-001.C14
      title: Error-rate and latency alerts are defined as code
      standards: [INT-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Monitoring & alerting: dashboards for latency/error rate; alerts for sustained failures"
      rules:
        - {type: alerts_defined, file: observability/alerts.yaml, signals: [error_rate, latency]}
    - id: PAT-001.C15
      title: Runbook covers escalation and failure modes
      standards: [INT-05, INT-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Runbooks: escalation path + common failure modes"
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Escalation, Failure modes]}
```

---

## 8) Team implementation template (copy/paste)

Use this template to capture implementation-specific metadata and connect each applicable standard to proof.

```yaml
pattern_application:
  pattern_id: PAT-001
  implementation_name: "<integration name>"
  change_reference: "<ticket/epic/cr-id>"
  implementation_owner_org_id: "<ORG-ID>"
  implementation_owner_contact: "<team alias>"

  systems:
    consumer_system_id: "<maps to interfaces.from_system>"
    producer_system_id: "<maps to interfaces.to_system>"
    platform_service_dependencies:
      - "<optional maps to systems.platform_service_dependencies>"

  interface_record:
    interface_id: "<required>"
    from_system: "<required>"
    to_system: "<required>"
    owner_org_id: "<required>"
    status: "<required>"
    protocol: "<required>"
    frequency: "<required>"
    direction: "<required>"
    data_classification: "<required when sensitive>"
    auth_method: "<required when applicable>"
    contract_reference: "<required>"
    contract_version: "<required>"

  reliability_controls:
    timeout_policy: "<required>"
    retry_policy: "<none|bounded>"
    idempotency_strategy: "<required when retry_policy != none>"
    failure_modes_documented: true

  observability:
    logs_include_interface_id: true
    logs_include_correlation_id: true
    dashboard_link: "<required for critical integrations>"
    alert_policy_link: "<required for critical integrations>"
    runbook_link: "<required for critical integrations>"

  security:
    encryption_in_transit: true
    authn_authz_model: "<oauth2|mTLS|other approved method>"
    secrets_management_approach: "<approved secret store>"

  standards_assertions:
    - standard_id: "INT-01"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Presence: interfaces.interface_id, interfaces.owner_org_id"
      evidence_links:
        - "<interface catalog link>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "INT-03"
      applies: "<true when sensitive>"
      required_fields_satisfied: "<true|false>"
      verification_rule_refs:
        - "Conditional: sensitive classification -> auth_method present"
      evidence_links:
        - "<security control evidence link>"
      status: "PASS|WARN|FAIL|WAIVED"

  approval_and_exceptions:
    is_key_control_eligible: true
    waiver_required: false
    waiver_reference: "<required if waiver_required=true>"
```

**Standards completion checklist**
- `INT-01`: inventory + ownership captured in `interfaces.interface_id` and `interfaces.owner_org_id`.
- `INT-02`: protocol/frequency/direction populated.
- `INT-03` and `SEC-01`: classification/auth fields populated where applicable.
- `INT-04`: encryption-in-transit declared with evidence.
- `INT-05` and `INT-11`: failure handling, timeout/retry, and idempotency strategy documented.
- `INT-06`: observability evidence linked.
- `INT-07` and `INT-08`: contract reference + versioning and change communication captured.
- `APP-06`: platform dependency impacts captured in `systems.platform_service_dependencies` if introduced.

---

## 9) Operational considerations

- **Monitoring & alerting**: dashboards for latency/error rate; alerts for sustained failures
- **Logging**: structured logs with correlation id; no sensitive payload logging
- **Runbooks**: escalation path + common failure modes

---

## 10) Security & risk considerations

- **Authentication / authorization**: least privilege for integration principals; rotate credentials
- **Data classification**: ensure only required fields are exchanged; classify payloads
- **Encryption**: protect in transit; follow platform guidance for crypto
- **Secrets management**: no secrets in code; use approved secret store

---

## 11) Compliance notes / exceptions

- If a producer cannot meet encryption/auth requirements due to legacy constraints, a waiver may be required and the work routes to permitting.

---

## 12) Reference implementation (optional)

**Template**: `backstage/templates/pat-001/` (stack: `python-fastapi`). It generates a repository that passes every check in section 7 on its first run. A rendered example lives in `examples/pattern-kits/pat-001/dispute-status-api/`.

**Implementation contract (expected code and metadata)**

Every repository granted PAT-001 carries these artifacts. The template supplies them; `pattern-verify` keeps checking them on every change. Teams may change the code freely as long as the checks still pass.

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.yaml` | Section 8 completed: no placeholders, conditional fields present | C01, C03, C05 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Catalog entity | `catalog-info.yaml` | Component with owner, system, service tier and `architecturemethod.io/interface-id` | C02, C13 |
| API contract | `contract_reference` in the claim, e.g. `api/openapi.yaml` | OpenAPI 3; HTTPS servers only; security scheme applied globally; `/v{major}` paths matching `info.version`; 401 and 5xx responses; `X-Correlation-ID` header; `Idempotency-Key` on POST | C04, C11 |
| Routes | `src/**` | Exactly the operations in the contract, no more and no fewer | C07 |
| Authentication | `src/**` | Every operation the contract secures depends on `verify_token`; calls without a token get 401 | C08 |
| Correlation and logging | `src/**` | `CorrelationIdMiddleware` registered; each log line carries `interface_id` and `correlation_id` | C09 |
| Outbound calls | `src/**`, `config/integration.yaml` | Every HTTP client sets a timeout; retries bounded (at most 5 attempts) | C10 |
| Idempotency | `src/**` | POST without `Idempotency-Key` is rejected; a repeated key replays the first response | C11 |
| Secrets | whole repository | No credentials in source | C12 |
| Integration settings | `config/integration.yaml` | `interface_id`, retry and timeout values that agree with the claim | C10, C13 |
| Alerts as code (Tier 1–2) | `observability/alerts.yaml` | Error-rate and latency alerts labelled with the interface ID | C14 |
| Runbook (Tier 1–2) | `docs/runbook.md` | Escalation and failure-mode sections | C15 |

**Other stacks.** Declaration, reference, contract, configuration, alert and runbook checks are stack-neutral. The route, authentication, middleware and timeout checks above are written for `python-fastapi`. A template for another stack ships equivalent rules (for example Semgrep) under the same check IDs. A check with no rule for the repository's stack reports `SKIPPED`; it never passes silently.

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
