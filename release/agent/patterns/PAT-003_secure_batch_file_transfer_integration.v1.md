# PAT-003 — Secure Batch / File Transfer Integration Pattern (v1)
This pattern is a **reference implementation approach** for integrations that move data via scheduled files (SFTP/MFT/object storage drops) with explicit contracts, ownership, security controls, and operational telemetry.

---

## Pattern metadata

- **Pattern ID**: `PAT-003`  
- **Name**: Secure Batch / File Transfer Integration Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Platform / InfoSec  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-02-04  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Some integrations are inherently file-based (vendor extracts, legacy cores, downstream batch processing). Teams still need a consistent way to implement them without reinventing ownership, contracts, classification, encryption, secrets, retention, failure handling, observability, and dependency documentation.

**Outcome**
- A discoverable, governed file-based interface with:
  - Clear producer/consumer ownership and dependency mapping
  - A versioned file contract (schema + naming + delivery semantics)
  - Documented classification and access controls
  - Encryption in transit and at rest (as required by classification)
  - Safe failure behavior (idempotency, retries, quarantine/DLQ-equivalent)
  - Operational telemetry sufficient for troubleshooting and audit

---

## 2) When to use / when not to use

**Use this pattern when**
- The integration is **scheduled** (hourly/daily/etc.) and file-based.
- The producer cannot (reasonably) support synchronous API or pub/sub streaming.
- The consumer needs controlled reprocessing/backfill by file.

**Do not use this pattern when**
- The integration is request/response and needs immediate outcome (use `PAT-001`).
- The integration is event streaming/pub-sub with near real-time fan-out (use `PAT-002`).

**Applicability rules (lightweight)**
- If `interfaces.protocol` is `SFTP`, `MFT`, `ObjectStorageDrop`, or similar, this pattern is recommended.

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
- `INT-11` — Interfaces should support safe retry and idempotency where appropriate
- `INT-12` — Interfaces must be reviewed and retired intentionally
- `APP-06` — Application dependencies must be explicit
- `SEC-01` — Identity and authentication must be defined for access paths
- `SEC-03` — Secrets and credentials must be managed securely
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `PLAT-10` — Cryptographic key management must be defined for sensitive assets
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `DATA-04` — Data movement must be intentional and documented
- `DATA-08` — Data retention and disposal must be managed
- `DATA-10` — Data lineage and traceability must be supported where required

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `BSA-04` — Align architecture to how the organization operates
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRO-02` — Expect failure and design for recovery
- `SRO-03` — Make operability a first-class concern
- `SRO-04` — Prefer automation over manual intervention

---

## 4) Architecture (high-level design)

**Core components**
- **Producer system**: generates files on a schedule (or by trigger)
- **Transfer mechanism**: SFTP server / managed file transfer (MFT) / object storage landing zone
- **Landing zone**: “drop” area with strict access controls and retention controls
- **Validation/quarantine**: checksum validation, optional malware scanning, quarantine for bad files
- **Consumer system**: pulls files, validates, processes, and archives
- **Key management**: encryption keys (platform-managed where possible)
- **Telemetry**: logs + metrics + alerts for delivery and processing

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Producer[Producer System] -->|upload file| Landing[(Landing Zone)]
  Landing -->|pull file| Consumer[Consumer System]

  Landing -->|archive/retention| Archive[(Archive / Retention Store)]
  Landing -->|quarantine| Quarantine[(Quarantine)]

  Producer -->|auth| IAM[(Identity / IAM)]
  Consumer -->|auth| IAM

  Landing -->|keys| KMS[(Key Management)]
  Archive -->|keys| KMS

  Producer -->|logs/metrics| Telemetry[(Telemetry / Observability)]
  Consumer -->|logs/metrics| Telemetry
  Landing -->|access logs| Telemetry
```

**Mermaid (delivery + processing sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant P as Producer System
  participant L as Landing Zone
  participant C as Consumer System
  participant Q as Quarantine
  participant A as Archive / Retention Store
  participant O as Telemetry / Observability

  P->>P: Build file (schema + naming)
  P->>P: Encrypt/sign as required by classification
  P->>L: Upload file + checksum/manifest (TLS)
  L-->>P: Ack (or error)

  C->>L: Poll/list new files
  L-->>C: Provide file metadata
  C->>L: Download file (TLS)
  C->>C: Validate checksum + decrypt + parse schema

  alt Validation success
    C->>C: Process file (idempotent)
    C->>A: Archive file + processing metadata
    C->>L: Mark complete / move to processed
  else Validation failure
    C->>Q: Move file to quarantine + reason
  end

  Note over P,C: Emit delivery and processing telemetry<br/>(interface_id, file_id, correlation_id, outcomes)
  P-->>O: Telemetry
  C-->>O: Telemetry
  L-->>O: Access logs / delivery metrics
```

**Data flows**
- Producer → Landing zone (upload)
- Consumer → Landing zone (download)
- Consumer → Archive (retention + replay support)
- Consumer → Quarantine (bad files + investigation)

**Key decisions**
- **Decision**: Treat files as **contracts** (schema + naming + delivery semantics) and version them intentionally.
  - **Rationale**: Prevents accidental breakage and supports controlled consumer migrations.
  - **Trade-offs**: Requires governance discipline and producer/consumer coordination.

- **Decision**: Make processing **idempotent** (or implement a replay-safe dedupe mechanism).
  - **Rationale**: Batch systems inevitably retry/replay; idempotency avoids duplicate effects.
  - **Trade-offs**: Requires a stable file identifier and dedupe state.

---

## 5) Pattern steps (how to implement)

1. **Define the file contract**
   - Define schema (columns/fields/types), encoding, compression, delimiters (if any).
   - Define naming convention including a stable file identifier (e.g., date + sequence + producer id).
   - Define delivery semantics: full vs delta, watermarking, late-arriving data handling.
   - Define a checksum/manifest mechanism (e.g., sidecar `.sha256` / manifest JSON).

2. **Create / update interface inventory records**
   - Represent the integration in the interface catalog (at minimum one interface record for producer→consumer via transfer mechanism).
   - Populate core fields: `interface_id`, `from_system`, `to_system`, `owner_org_id`, `status`
   - Populate: `protocol`, `frequency`, `direction`
   - Populate: `data_classification` and `auth_method` when applicable
   - Reference the file contract location/version in the interface description (or dedicated contract field if present)

3. **Implement authentication + encryption**
   - Enforce least-privilege access (producer can write only; consumer can read only; restrict by path/prefix/topic equivalent).
   - Ensure encryption in transit (TLS) for upload/download.
   - Ensure encryption at rest for sensitive/regulated data (landing + archive).
   - Manage credentials/keys via approved secret management and platform KMS.

4. **Design safe failure handling**
   - Implement bounded retries for download/processing.
   - Validate checksum/schema before processing.
   - Quarantine invalid files with a clear reason and escalation path.

5. **Implement idempotent processing**
   - Use a stable `file_id` and record processing state (received/validated/processed).
   - Ensure reprocessing does not duplicate side effects (dedupe keys, upserts, immutable append + reconciliation, etc.).

6. **Make the integration observable**
   - Log delivery and processing outcomes with `interface_id`, `file_id`, and correlation identifiers.
   - Create alerts for critical integrations (missing delivery, late delivery, high failure rates, quarantine spikes).
   - Ensure logs are retained per audit/IR expectations for critical assets.

7. **Plan lifecycle + review**
   - Define review cadence for critical batch integrations.
   - Retire unused feeds intentionally; update interface lifecycle status and archive handling.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Versioned contract reference is discoverable
- TLS for upload/download
- Authentication method declared and implemented
- Encryption at rest for sensitive/regulated data (landing + archive)
- Checksum/manifest validation before processing
- Quarantine mechanism for invalid files
- Idempotent processing or replay-safe dedupe mechanism
- Telemetry exists (logs/metrics; alerts for critical integrations)

**Recommended**
- Producer signing (integrity) for high-risk feeds
- Malware scanning on inbound files where applicable
- Automated schema compatibility checks during producer changes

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
- `systems.platform_service_dependencies` (transfer/landing zone dependencies)
- `data_assets.lineage_reference` (for critical datasets/feeds)
- `data_assets.governance_policy_ids` (retention/disposal policy reference for regulated datasets)

**Verification rules (suggested)**
- Presence: required interface fields are populated and ownership is present
- Cross-entity: producer/consumer exist as systems; platform dependency is declared
- Conditional:
  - If classification indicates regulated/sensitive, require encryption-in-transit + encryption-at-rest evidence
  - If feed is critical, require monitoring/alerting and log retention evidence
  - Require an idempotency/dedupe approach when retries/reprocessing are possible

**Evidence**
- Contract link (schema + naming + delivery semantics)
- IAM policy/role reference for producer/consumer access
- KMS/key management reference (where applicable)
- Dashboard/alert policy link(s)
- Runbook link(s) for critical feeds

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-003/`. Section 12 lists what a repository granted PAT-003 must contain. The checks read the claim, the catalog, the file contract (`contracts/file-contract.yaml`), the alert rules and the runbook, so they apply to a feed on any transfer platform. A feed counts as critical when its service tier is Tier 1 or Tier 2.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-003
  checks:
    - id: PAT-003.C01
      title: Claim is complete
      standards: [INT-01, INT-02, DATA-04]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Presence: required interface fields are populated and ownership is present"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-003.C02
      title: Producer, consumer and the transfer platform exist in the catalog
      standards: [INT-01, APP-06]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Cross-entity: producer/consumer exist as systems; platform dependency is declared"
      rules:
        - {type: catalog_ref, kind: System, refs: [interface_record.from_system, interface_record.to_system, systems.platform_service_dependencies]}
    - id: PAT-003.C03
      title: Sensitive feeds are encrypted in transit and at rest
      standards: [INT-03, INT-04, PLAT-04, SEC-01]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "If classification indicates regulated/sensitive, require encryption-in-transit + encryption-at-rest evidence; Ensure encryption at rest for sensitive/regulated data (landing + archive)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: sensitive}
    - id: PAT-003.C04
      title: The file contract defines schema, naming, delivery and checksums, and is versioned
      standards: [INT-07, INT-08]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Versioned contract reference is discoverable; Define schema (columns/fields/types), encoding, compression, delimiters (if any).; Define naming convention including a stable file identifier (e.g., date + sequence + producer id).; Define delivery semantics: full vs delta, watermarking, late-arriving data handling.; Define a checksum/manifest mechanism (e.g., sidecar .sha256 / manifest JSON)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: file_contract, file: contracts/file-contract.yaml}
    - id: PAT-003.C05
      title: The producer can only write and the consumer only read
      standards: [SEC-01, INT-03]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Enforce least-privilege access (producer can write only; consumer can read only; restrict by path/prefix/topic equivalent)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: access}
    - id: PAT-003.C06
      title: Credentials and keys are managed, and none are in code
      standards: [SEC-03, PLAT-10]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Manage credentials/keys via approved secret management and platform KMS.; Secrets management: no credentials in code; use approved secret store; scope secrets to least privilege"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: keys}
        - {type: no_secrets}
    - id: PAT-003.C07
      title: Files are validated before processing, and bad files quarantined
      standards: [INT-05]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Checksum/manifest validation before processing; Quarantine mechanism for invalid files; Implement bounded retries for download/processing."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: failure_handling}
    - id: PAT-003.C08
      title: Processing is idempotent on a stable file identifier
      standards: [INT-11]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Require an idempotency/dedupe approach when retries/reprocessing are possible; Use a stable file_id and record processing state (received/validated/processed)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: idempotency}
        - type: consistency
          agree:
            - [claim:reliability_controls.file_id, "yaml:contracts/file-contract.yaml:naming.file_id"]
    - id: PAT-003.C09
      title: Critical feeds alert on missed, late and failed deliveries and quarantine spikes
      standards: [OPS-02, INT-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "If feed is critical, require monitoring/alerting and log retention evidence; Create alerts for critical integrations (missing delivery, late delivery, high failure rates, quarantine spikes)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: monitoring}
        - {type: alerts_defined, file: observability/alerts.yaml, signals: [missing_delivery, late_delivery, failure_rate, quarantine_spike]}
    - id: PAT-003.C10
      title: Regulated feeds name their retention and disposal policy
      standards: [DATA-08]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "data_assets.governance_policy_ids (retention/disposal policy reference for regulated datasets)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: retention}
    - id: PAT-003.C11
      title: The contract states the feed's classification
      standards: [INT-09]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Data classification: minimize payload; avoid regulated fields unless justified; document classification"
      rules:
        - type: consistency
          agree:
            - [claim:interface_record.data_classification, "yaml:contracts/file-contract.yaml:classification"]
    - id: PAT-003.C12
      title: Critical feeds have a runbook for replay, quarantine and recovery
      standards: [INT-05, INT-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Runbooks: replay/backfill process; quarantine triage; consumer recovery steps"
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Replay and backfill, Quarantine triage, Consumer recovery]}
    - id: PAT-003.C13
      title: Critical feeds have a review cadence and a retirement procedure
      standards: [INT-12]
      level: declaration
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Define review cadence for critical batch integrations.; Retire unused feeds intentionally; update interface lifecycle status and archive handling."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: lifecycle}
    - id: PAT-003.C14
      title: Metadata agrees with the contract and the catalog
      standards: [INT-01, INT-07]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Reference the file contract location/version in the interface description (or dedicated contract field if present)"
      rules:
        - type: consistency
          agree:
            - [claim:interface_record.contract_version, "yaml:contracts/file-contract.yaml:version"]
            - [claim:interface_record.interface_id, "yaml:contracts/file-contract.yaml:interface_id"]
            - [claim:implementation_owner_org_id, "context:owner"]
    - id: PAT-003.C15
      title: Dashboard, alert policy and runbook links resolve
      standards: [INT-06, OPS-02]
      level: runtime
      checkpoints: [prod, operate]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "Dashboard/alert policy link(s); Runbook link(s) for critical feeds"
      rules:
        - {type: links_resolve, refs: [observability.dashboard_link, observability.alert_policy_link, observability.runbook_link]}
    - id: PAT-003.C16
      title: Critical feeds name their lineage
      standards: [DATA-10]
      level: declaration
      checkpoints: [pr, build]
      applies_when: "context.service_tier in ['Tier 1', 'Tier 2']"
      source_rule: "data_assets.lineage_reference (for critical datasets/feeds)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: lineage}
```

---

## 8) Operational considerations

- **Monitoring & alerting**: missed/late deliveries, failure rates, quarantine volume, processing latency
- **Logging**: delivery logs + processing logs + access logs for landing zone
- **Runbooks**: replay/backfill process; quarantine triage; consumer recovery steps
- **SLOs** (if applicable): delivery timeliness and processing completion windows
- **DR/backup** (if applicable): landing/archive durability follows platform posture

---

## 9) Security & risk considerations

- **Authentication / authorization**: least privilege; separate producer/consumer identities; rotate credentials
- **Data classification**: minimize payload; avoid regulated fields unless justified; document classification
- **Encryption**: protect in transit; encrypt at rest for sensitive feeds; follow approved crypto/key practices
- **Secrets management**: no credentials in code; use approved secret store; scope secrets to least privilege
- **Threats and mitigations**:
  - Tampered files → checksums/signatures + strict IAM + audit logging
  - Poison files → quarantine + alerts + runbooks
  - Duplicate processing → idempotency/dedupe + replay-safe design

---

## 10) Compliance notes / exceptions

- If a producer/consumer cannot meet encryption/auth requirements due to legacy constraints, a waiver may be required and the work routes to permitting.
- If a consumer cannot implement idempotency for replay/retry scenarios, document the risk and define compensating controls (and seek explicit approval where required).

---

## 11) Reference implementation (optional)

**No block template.** PAT-003 is applied to the repository that owns the feed by an apply-grant pull request (`backstage/templates/apply-grant/`, or `pattern_verify init --grant` locally). The pull request adds the approved claim (`.architecture/pattern-application.pat-003.yaml`, from `backstage/templates/pat-003-files/claims/`), the grant and the catalog identifiers. The first run lists what the repository does not yet do.

The worked example applies PAT-003 to `dispute-case-store` for Casewright's daily reconciliation file:
- **Sample interface record:** the claim, in `examples/governance-registry/initiatives/INIT-CARD-0057/claims/dispute-case-store/`.
- **Sample contract:** `examples/pattern-kits/pat-003/dispute-case-store.follow-up/contracts/file-contract.yaml`.
- **Idempotency approach:** the claim's `reliability_controls`, keyed on the contract's `file_id`.
- **Alerts and runbook sections:** in the same follow-up folder.

The landing zone configuration belongs to the platform's file transfer service.

## 12) Implementation contract

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.pat-003.yaml` | The section 7 capture fields, with ownership, access per identity, encryption, failure handling, idempotency, data assets and lifecycle. No placeholders. | C01, C03, C05–C08, C10, C13, C16 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Systems | the catalog | Producer and consumer are System records, and so is the transfer platform the claim depends on | C02 |
| File contract | `contracts/file-contract.yaml` | Interface ID, version, classification, format and encoding, fields, naming with a stable file identifier, delivery semantics, checksum mechanism; it agrees with the claim | C04, C08, C11, C14 |
| Secrets | whole repository | No credentials in source | C06 |
| Alerts as code (Tier 1–2) | `observability/alerts.yaml` | Missing delivery, late delivery, failure rate and quarantine spike alerts labelled with the interface ID | C09 |
| Runbook (Tier 1–2) | `docs/runbook.md` | Replay and backfill, quarantine triage and consumer recovery sections | C12 |
| Evidence links (Tier 1–2, Prod and Operate) | the claim's `observability` links | Dashboard, alert policy and runbook links resolve | C15 |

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
| Release Owner | EA / Platform / InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Platform / InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
