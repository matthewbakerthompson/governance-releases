# PAT-010 — Secrets & Cryptographic Key Management Pattern (v1)

This is a **reference pattern** for centralized secrets and cryptographic key lifecycle management: secure credential storage, rotation, key generation and distribution, certificate management, and defensible audit trails suitable for demos and production baselines.

---

## Pattern metadata

- **Pattern ID**: `PAT-010`  
- **Name**: Secrets & Cryptographic Key Management Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / InfoSec / Platform  
- **Primary domain**: Security & Risk Architecture  
- **TOGAF domain**: Technology Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**

- Credentials and keys scattered across repos, tickets, spreadsheets, and long-lived virtual machines create rotation blind spots, weak access boundaries, and poor forensic reconstruction. Certificate expiry surprises and ad hoc key distribution multiply outage and breach risk.

**Outcome**

- A single approved control plane for secrets retrieval, dynamic credentials where supported, cryptographic keys with documented lifecycle (generate, store, rotate, revoke), certificates under renewal governance, and tamper-evident audit logs that satisfy security and platform standards for sensitive workloads.

---

## 2) When to use / when not to use

**Use this pattern when**

- Applications, automation, or data services need database passwords, API keys, signing keys, TLS private keys, or workload identity bootstrap secrets.  
- You are demonstrating end-to-end secure delivery: vault paths, KMS-backed encryption, rotation, and audit export to SIEM.

**Do not use this pattern when**

- The material is non-sensitive configuration (use externalized configuration patterns; do not store in a secrets vault without justification).  
- You are defining only network segmentation or pure IAM role design without secret or key material (compose with identity patterns).

**Applicability rules (lightweight)**

- Any system classified as critical or handling sensitive/regulated data must implement this pattern for all machine credentials and production keys.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**

- `SEC-03` — Secrets and credentials must be managed securely  
- `SEC-10` — Secrets must be centrally managed and rotated for critical systems  
- `SEC-12` — Cryptographic key management should include lifecycle controls  
- `PLAT-04` — Sensitive data stores must use encryption at rest  
- `PLAT-10` — Cryptographic key management must be defined for sensitive assets  

**Derived from principles (IDs)**

- `SRD-01` — Address security and risk early  
- `SRD-02` — Design with least privilege and clear access boundaries  
- `SRD-03` — Make risk explicit and understandable  

---

## 4) Architecture (high-level design)

**Core components**

- **Secrets vault**: central store with access policies, versioning, and dynamic secrets engines where available.  
- **Applications & automation**: workloads authenticate with workload identity or approved auth method, then read secrets at runtime (never from source).  
- **Key management service (KMS/HSM)**: master keys, envelope encryption, and optional BYOK for regulated data.  
- **Rotation controller**: scheduled or event-driven rotation jobs, dual-credential cutover for databases, and API key rollover playbooks.  
- **Certificate authority pipeline**: issuance, renewal, distribution to ingress/mesh, and expiry monitoring.  
- **Audit & SIEM**: immutable audit stream from vault and KMS with retention aligned to policy.  

**Mermaid (secrets management architecture — vault, applications, KMS, rotation, audit)**

```mermaid
flowchart LR
  subgraph Apps["Applications & batch jobs"]
    A1[Service workloads]
    A2[CI/CD deploy roles<br/>read-only where possible]
  end

  V[(Secrets vault)]
  KMS[(KMS / HSM)]
  ROT[Rotation jobs + policy engine]
  CA[Certificate issuance + renewal monitor]
  AUD[(Audit log store)]
  SIEM[SIEM / analytics]

  A1 -->|authn workload identity| V
  A2 -->|scoped token| V
  V -->|unwrap / DEK| KMS
  ROT --> V
  ROT --> KMS
  CA --> V
  CA --> A1

  V --> AUD
  KMS --> AUD
  ROT --> AUD
  AUD --> SIEM
```

**Mermaid (secret retrieval and rotation — sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant W as Application workload
  participant I as Identity provider
  participant V as Secrets vault
  participant K as KMS / HSM
  participant R as Rotation controller
  participant A as Audit / SIEM

  W->>I: Authenticate (OIDC / mTLS / cloud)
  I-->>W: Short-lived identity token
  W->>V: Request secret (path + policy)
  V->>V: Evaluate policy + audit event
  V->>K: Unwrap data key (if envelope encrypted)
  K-->>V: Ephemeral key material in memory
  V-->>W: Secret payload (time-bounded / dynamic)
  W-->>A: App-level security event<br/>(no secret value)

  Note over R,A: Rotation window
  R->>V: Issue new secret version + dual-write
  R->>W: Signal consumers to pick up vN+1
  W->>V: Read latest allowed version
  V-->>W: New credential
  R->>V: Deprecate vN after grace
  R->>A: Rotation completion + exceptions
```

**Data flows**

- Identity → vault policy evaluation → optional KMS unwrap → short-lived credential to workload; audit events to central store.  
- Rotation → new versions in vault → coordinated consumer refresh → retirement of old versions; KMS key rotation events logged.

**Key decisions**

- **Decision**: Enforce workload identity (or equivalent) for vault access instead of shared static “vault admin” paths embedded in apps.  
  - **Rationale**: Aligns with `SEC-03` / `SRD-02` and reduces lateral movement if a node is compromised.  
  - **Trade-offs**: Requires platform support and onboarding for identity issuance.

- **Decision**: Prefer dynamic database credentials or short-lived tokens over permanent passwords where the platform supports them.  
  - **Rationale**: Satisfies `SEC-10` rotation objectives with less human toil.  
  - **Trade-offs**: Applications must handle credential refresh and connection pooling behavior carefully.

---

## 5) Pattern steps (how to implement)

1. **Classify secrets and keys**  
   - Inventory all machine credentials and key types (symmetric, asymmetric, TLS, signing). Tag by sensitivity and system criticality.

2. **Provision vault and KMS baselines**  
   - Create namespaces/paths per application and environment; separate prod from non-prod.  
   - Configure KMS keys: rotation policy, IAM/K8s access, and BYOK only where mandated (`PLAT-04`, `PLAT-10`).

3. **Define access policies**  
   - Map roles to least-privilege policies (read vs. renew vs. issue).  
   - Deny default; require explicit paths and optional CIDR / identity constraints.

4. **Integrate applications**  
   - Remove secrets from code and build artifacts; load at runtime from vault SDK or sidecar.  
   - Ensure logs never print secret values (`SEC-03`).

5. **Implement rotation**  
   - Choose strategy per secret type: API key rollover, DB dual-user, certificate auto-renewal.  
   - Automate with rotation controller; define grace periods and failure alerts (`SEC-10`, `SEC-12`).

6. **Certificate lifecycle**  
   - Centralize issuance; monitor expiry; integrate with ingress/service mesh renewal.  
   - Store private keys only in vault or platform-managed secret surfaces approved by InfoSec.

7. **Audit and attest**  
   - Stream vault and KMS audit logs to SIEM; retain per policy.  
   - Run periodic access reviews on policies and break-glass accounts (`SRD-03`).

---

## 6) Required configuration / standards-aligned defaults

**Required**

- Approved vault as system of record for machine credentials and private keys.  
- Encryption at rest for secret payloads and backing data stores (`PLAT-04`).  
- Documented key and secret rotation policies for critical systems (`SEC-10`, `PLAT-10`).  
- Audit logging enabled with tamper-evident retention.  
- No secrets in source control (enforced by scanning in CI).

**Recommended**

- Dynamic credentials for databases and cloud APIs where supported.  
- Automated certificate renewal with <30-day expiry alerting.  
- Emergency break-glass procedures with MFA, time limits, and post-incident review.

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**

- Vault namespace/path per application and environment.  
- KMS key identifiers used for envelope encryption or disk encryption linkage.  
- Rotation frequency and last successful rotation timestamp per critical secret.  
- List of identities authorized to read each path (role → policy mapping).  
- SIEM integration status for vault and KMS audit streams.

**Verification rules (suggested)**

- Secret scanning passes on repositories tied to the system.  
- Sample audit query demonstrates read and rotation events for a chosen path.  
- Certificate inventory shows no production cert below renewal threshold without an approved exception.

**Evidence**

- Screenshots or read-only demo of policy and path layout.  
- Link to rotation runbook and last drill record.  
- Export of redacted audit query used in compliance demos.

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-010/`. Section 11 lists what a secret-store repository must contain. The Terraform rules read the vault configuration (today, Azure Key Vault through `azurerm`). The drill and the audit-query demonstration are attested by a named person in the governance registry. The certificate-inventory rule is not encoded yet: the first kit's secret store holds no certificates.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-010
  settings: config/secrets.yaml
  rule_defaults:
    stack: terraform
    environments_from: vault.environments
    production: prod
  checks:
    - id: PAT-010.C01
      title: Claim is complete
      standards: [SEC-03, SEC-10, PLAT-10]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Required capture fields (minimum): Vault namespace/path per application and environment; Rotation frequency and last successful rotation timestamp per critical secret; List of identities authorized to read each path (role → policy mapping); SIEM integration status for vault and KMS audit streams"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-010.C02
      title: One vault per application and environment, with production apart
      standards: [SEC-10, PLAT-10]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Create namespaces/paths per application and environment; separate prod from non-prod."
      rules:
        - {type: tf_env_files}
        - {type: tf_policy, resources: azurerm_key_vault, inputs: {name: {equals_claim: vault.name, varies_by_environment: true}}}
    - id: PAT-010.C03
      title: Access is default-deny and least privilege
      standards: [SEC-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Map roles to least-privilege policies (read vs. renew vs. issue); Deny default; require explicit paths and optional CIDR / identity constraints."
      rules:
        - {type: tf_policy, resources: azurerm_key_vault, inputs: {enable_rbac_authorization: {equals: true}}}
        - {type: tf_policy, resources: azurerm_role_assignment, inputs: {role_definition_name: {one_of: [Key Vault Secrets User, Key Vault Secrets Officer]}, scope: {references: azurerm_key_vault}}}
        - type: consistency
          agree:
            - [claim:access.*.role, terraform:azurerm_role_assignment.role_definition_name]
    - id: PAT-010.C04
      title: No secret values in code or in the IaC
      standards: [SEC-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Secret scanning passes on repositories tied to the system; Remove secrets from code and build artifacts; load at runtime from vault SDK or sidecar."
      rules:
        - {type: no_secrets}
        - {type: tf_policy, resources: azurerm_key_vault_secret, require: 0, inputs: {value: {not_literal: true}}}
    - id: PAT-010.C05
      title: Every critical secret has a rotation schedule with a grace period and a failure alert
      standards: [SEC-10, SEC-12]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Documented key and secret rotation policies for critical systems (SEC-10, PLAT-10); Automate with rotation controller; define grace periods and failure alerts (SEC-10, SEC-12)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: rotation}
        - {type: claim_schema, schema: pattern-application.schema.json, def: schedule, file: rotation/schedule.yaml}
        - type: consistency
          agree:
            - [claim:secrets.*.name, yaml:rotation/schedule.yaml:secrets.*.name]
            - [claim:secrets.*.rotation_days, yaml:rotation/schedule.yaml:secrets.*.rotation_days]
    - id: PAT-010.C06
      title: Vault audit events stream to the SIEM
      standards: [SEC-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Stream vault and KMS audit logs to SIEM; retain per policy."
      rules:
        - {type: tf_policy, resources: azurerm_monitor_diagnostic_setting, inputs: {target_resource_id: {references: azurerm_key_vault}, log_analytics_workspace_id: {set: true}, enabled_log.category: {equals: AuditEvent}}}
    - id: PAT-010.C07
      title: Keys have a rotation policy
      standards: [SEC-12, PLAT-04, PLAT-10]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Configure KMS keys: rotation policy, IAM/K8s access, and BYOK only where mandated (PLAT-04, PLAT-10)."
      rules:
        - {type: tf_policy, resources: azurerm_key_vault_key, require: 0, inputs: {rotation_policy.expire_after: {set: true}, rotation_policy.automatic.time_before_expiry: {set: true}}}
    - id: PAT-010.C08
      title: The rotation runbook covers grace periods, failure alerts and break-glass
      standards: [SEC-10]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Automate with rotation controller; define grace periods and failure alerts (SEC-10, SEC-12); Human operations: document break-glass, on-call rotation for crypto incidents, and vendor support contacts for HSM/KMS."
      rules:
        - {type: markdown_sections, file: docs/rotation-runbook.md, sections: [Rotation, Grace periods, Failure alerts, Break-glass, Support contacts]}
    - id: PAT-010.C09
      title: Rotation has been drilled and the audit query demonstrated
      standards: [SEC-03, SEC-10]
      level: attestation
      checkpoints: [operate]
      source_rule: "Sample audit query demonstrates read and rotation events for a chosen path; Link to rotation runbook and last drill record."
      rules:
        - {type: attested, statement: rotation-drill, subject: application.component}
        - {type: attested, statement: audit-query-demonstrated, subject: application.component}
```

---

## 8) Operational considerations

- **Availability**: vault outages can block deployments; design HA replicas, caching where safe, and backoff for large fleets.  
- **Blast radius**: shard master keys and application paths so compromise of one path does not unlock all systems.  
- **Performance**: connection storms on rotation; stagger refreshes and pool sizing tests.  
- **Human operations**: document break-glass, on-call rotation for crypto incidents, and vendor support contacts for HSM/KMS.

---

## 9) Security & risk considerations

- **Least privilege**: default-deny policies; periodic review of stale roles and over-scoped CI tokens.  
- **Logging hygiene**: prohibit debug logging of headers or payloads that may contain secrets.  
- **Key custody**: HSM/BYOK decisions documented; export of private keys blocked where policy requires.  
- **Insider risk**: dual control for high-risk operations (policy changes, root tokens, mass rotation).

---

## 10) Compliance notes / exceptions

- Legacy systems that cannot adopt dynamic secrets immediately may use static secrets only with time-bound compensating controls, expedited rotation cadence, and an approved waiver referencing exit criteria.  
- Regulatory contexts may require customer-managed keys and geographic residency for KMS; document mapping to `PLAT-04` / `PLAT-10` evidence packs.  
- When certificate issuance cannot be centralized (e.g., third-party SaaS), record custodian, renewal owner, and monitoring source as part of the compliance narrative.

---

## 11) Reference implementation (optional)

**Template**: `backstage/templates/pat-010-secrets/` (stack: `terraform`, Azure Key Vault through `azurerm`). It generates the secret store for one application: a vault per environment, access by role, audit to the SIEM and a rotation schedule. Secret values are written by the rotation controller, never by Terraform, so they never enter code or Terraform state. A rendered example lives in `examples/pattern-kits/pat-010/casewright-secrets/`.

**Implementation contract (expected code and metadata)**

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.yaml` | The section 7 capture fields: the vault per application and environment, each critical secret's rotation frequency, the identities allowed to read and their roles, and the SIEM integration status. No placeholders. | C01, C05 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Vault per environment | `vault/main.tf`, `vault/envs/<env>.tfvars` | One vault per environment, named as the claim says, production's apart from the others | C02 |
| Access | `vault/access.tf` | RBAC on the vault, so nothing is allowed by default. Role assignments are scoped to the vault, use only the secrets-reader and secrets-officer roles, and match the claim. | C03 |
| No secret values | The whole repository and `vault/*.tf` | No credentials in source; no secret value written into the IaC | C04 |
| Rotation schedule | `rotation/schedule.yaml` | Every secret in the claim, with its rotation period, grace period and failure alert | C05 |
| Audit | `vault/audit.tf` | A diagnostic setting sending the vault's `AuditEvent` log to the SIEM workspace | C06 |
| Keys (when there are any) | `vault/*.tf` | Every key has a rotation policy | C07 |
| Runbook | `docs/rotation-runbook.md` | Rotation, grace periods, failure alerts, break-glass and support contacts | C08 |
| Drill and audit query (Operate) | `attestations/` in the governance registry | `rotation-drill` and `audit-query-demonstrated` attestations for the component, in force | C09 |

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
| Release Owner | EA / InfoSec / Platform |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / InfoSec / Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
