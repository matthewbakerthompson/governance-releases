# PAT-011 — Third-Party SaaS Integration Pattern (v1)
This is a **reference pattern** teams can copy to integrate third-party SaaS services with clear ownership, contractual security posture, ongoing monitoring, controlled change management, exit planning, and explicit trust-boundary controls.

---

## Pattern metadata

- **Pattern ID**: `PAT-011`  
- **Name**: Third-Party SaaS Integration Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / InfoSec / Procurement  
- **Primary domain**: Vendor & External Dependency  
- **TOGAF domain**: Business Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- SaaS adoption often outpaces governance: supplier identity is unclear, agreements lack enforceable security clauses, operational dependencies are invisible, and exit or data-return obligations are deferred until renewal or incident.

**Outcome**
- A single, auditable thread from supplier identification through contract, technical integration, monitoring, and exit—so critical external services are owned, classified, observable, and recoverable without heroic effort.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are onboarding, expanding, or materially changing use of a third-party SaaS that processes, stores, or transits enterprise data (including metadata used for decisions about people, customers, or regulated topics).
- The SaaS touches enterprise identity (federation, SCIM, SSO) or exchanges data across a trust boundary.
- Procurement needs a repeatable security and operational baseline before signature or before production traffic.

**Do not use this pattern when**
- The relationship is a one-off purchase with no technical integration and no enterprise data (use lightweight procurement guidance only).
- The integration is purely internal system-to-system API or batch transfer with no external SaaS operator (use `PAT-001` / `PAT-003` instead).

**Applicability rules (lightweight)**
- If a change introduces or updates `vendor_relationships.*`, `external_services.*`, or cross-boundary `interfaces.*` to a non-enterprise domain, this pattern is recommended.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `VEND-01` — External services must be identified and owned
- `VEND-02` — Supplier agreements must include security requirements
- `VEND-03` — Supplier services must be monitored and change-managed
- `VEND-05` — Exit plans must exist for critical external dependencies
- `VEND-06` — Third-party components should be tracked for critical systems
- `VEND-07` — Supplier relationships should be inventoried and risk-tiered
- `VEND-08` — Supplier service levels and support expectations should be defined for critical dependencies
- `VEND-09` — Vendor data return and deletion expectations must be defined for regulated data
- `INT-01` — Interfaces must be inventoried and owned
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-13` — External SaaS integrations must enforce trust boundary controls
- `INT-14` — SaaS integrations must follow the enterprise control profile
- `SEC-14` — Third-party SaaS access must use enterprise federation

**Derived from principles (IDs)**
- `BSA-04` — Align architecture to how the organization operates
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRC-03` — Favor consistent approaches across the enterprise

---

## 4) Architecture (high-level design)

**Core components**
- **Enterprise zone**: corporate users, internal apps, egress controls, corporate IdP, logging/SIEM, and DLP where applicable.
- **Trust boundary**: explicit demarcation where enterprise policy ends and supplier responsibility begins (contracts, shared responsibility model, data residency).
- **SaaS provider zone**: tenant, APIs, admin consoles, supplier SOC/support processes.
- **Identity federation**: SSO (SAML/OIDC), optional SCIM for lifecycle, conditional access aligned to data classification.
- **Integration path**: approved egress (proxy, CASB, or managed connector), secrets in approved vault, no ad-hoc service accounts in code.
- **Monitoring & assurance**: uptime/SLA telemetry, security posture signals (CASB, IdP risk events), periodic reassessment and access reviews.

**Mermaid (SaaS integration architecture — context / trust boundary)**

```mermaid
flowchart TB
  subgraph Enterprise["Enterprise network"]
    Users[Users / workstations]
    Apps[Internal apps & integration services]
    Egress[Egress / API gateway / approved connector]
    IdP[(Enterprise IdP)]
    Mon[(Monitoring / SIEM / CASB signals)]
    Users --> Apps
    Apps --> Egress
    Users --> IdP
    Apps --> IdP
    Egress --> Mon
    IdP --> Mon
  end

  TB(("Trust boundary\n(contract + shared responsibility)"))

  subgraph SaaS["SaaS provider"]
    Tenant[Tenant / APIs / admin console]
    Fed[Federation endpoints]
    Tenant --> Fed
  end

  Egress -->|TLS, allow-listed endpoints| TB
  TB --> Tenant
  IdP -->|SAML/OIDC federation| Fed
  Tenant -->|Audit / usage / health APIs| Mon
```

**Mermaid (SaaS onboarding workflow — sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant B as Business sponsor
  participant P as Procurement
  participant S as InfoSec / risk
  participant A as EA / architecture
  participant I as Identity team
  participant T as Technical integrator
  participant V as SaaS vendor

  B->>P: Request vendor + scope + data classes
  P->>V: NDA / RFP / baseline security questionnaire
  S->>V: Security & privacy review (DPA, subprocessors, certs)
  A->>A: Pattern fit + interface + dependency record draft
  P->>V: Contract incl. security schedules + SLAs + exit/data clauses
  S-->>P: Security sign-off (or conditional permit)
  I->>V: Configure federation (SAML/OIDC) + lifecycle (SCIM if used)
  T->>V: Integrate via approved egress + secrets management
  T-->>A: Publish interface inventory + monitoring hooks
  Note over B,V: Go-live only after monitoring, runbook,<br/>and exit/data-return rehearsal checklist complete
```

**Data flows**
- User or system → enterprise IdP → federated assertion → SaaS session (no long-lived passwords in spreadsheets).
- Application → egress control → SaaS API (payload classification drives DLP/CASB policy).
- SaaS → enterprise telemetry (webhooks, SIEM forwarding, or scheduled export) for security and operational evidence.

**Key decisions**
- **Decision**: Treat the SaaS tenant as a first-class dependency with named owners in procurement, security, and engineering.
  - **Rationale**: Satisfies `VEND-01`, `VEND-07`, and `INT-01` with one coherent ownership chain.
  - **Trade-offs**: Slower initial onboarding; fewer “shadow” integrations.
- **Decision**: Encode data return, deletion, and portability in the agreement before production data lands (`VEND-09`).
  - **Rationale**: Exit and regulator inquiries are cheaper when obligations are testable upfront.
  - **Trade-offs**: May exclude vendors who refuse contractual language; escalate to executive risk acceptance if needed.

---

## 5) Pattern steps (how to implement)

1. **Identify and inventory the supplier and service**
   - Create or update vendor relationship records (`VEND-07`), external service identifiers (`VEND-01`, `VEND-06`), and link to the consuming product or capability.
   - Assign a business owner, technical owner, and procurement coordinator.

2. **Classify data and interfaces**
   - Declare data classes handled by the SaaS; map all integration interfaces and directions (`INT-01`, `INT-03`).
   - Document subprocessors and regions if personal or regulated data applies.

3. **Security in agreements before deep integration**
   - Ensure schedules cover encryption, access logging, incident notification, subprocessors, audits, and liability (`VEND-02`).
   - Define measurable SLAs and support tiers (`VEND-08`).

4. **Implement trust-boundary controls**
   - Federation via enterprise IdP; enforce MFA and conditional access commensurate with classification.
   - Secrets in approved vault; egress via approved paths only; least-privilege service principals.

5. **Operationalize monitoring and change management**
   - Health checks, usage dashboards, and security signals wired to SIEM or CASB (`VEND-03`).
   - Vendor change notifications triaged; breaking API or auth changes go through CAB or equivalent.

6. **Exit and continuity**
   - Maintain an exit plan for critical dependencies: alternate suppliers, export formats, runbooks (`VEND-05`).
   - Schedule periodic tests of data export and account deletion workflows (`VEND-09`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Named owners for vendor relationship, security assessment, and technical integration (`VEND-01`, `VEND-07`).
- Written security requirements in the executed agreement or approved addendum (`VEND-02`).
- Federation or equivalent enterprise-grade authentication for human access; documented machine-to-machine auth (`INT-03`).
- Interface inventory entries for every production integration path (`INT-01`).
- Monitoring hooks for production SaaS dependencies at tier-appropriate depth (`VEND-03`).

**Recommended**
- SCIM or equivalent automated deprovisioning for workforce SaaS.
- CASB or egress inspection where data classification warrants deeper inspection.
- Quarterly access reviews for privileged SaaS roles.

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- Vendor relationship id, service name, and criticality tier.
- Agreement references (MSA, DPA, security schedule) and SLA summary (`VEND-02`, `VEND-08`).
- Data classification, regions, and subprocessor acknowledgment where applicable.
- Interface records: endpoints, direction, authentication method, owning org (`INT-01`, `INT-03`).
- Exit plan reference and last exercise date for critical services (`VEND-05`).
- Evidence of data return/deletion clause and last test (`VEND-09`).

**Verification rules (suggested)**
- Presence: vendor + service + owners populated.
- Conditional: if criticality is high, require exit plan artifact and dated drill.
- Conditional: if regulated/sensitive data, require DPA, encryption statements, and IdP integration evidence.
- Cross-entity: interface records reference valid internal systems or integration accounts.

**Evidence**
- Executed contract artifacts (or secure links with access control).
- IdP configuration export or change ticket.
- Dashboard and alert policy links; CASB or gateway policy IDs.
- Export/deletion test log or ticket.

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-011/`. Section 12 lists the code and metadata these checks expect. The first kit covers the SaaS's identity application, the repository where federation, MFA and provisioning are configured as code. The governance registry (`--registry-dir`) supplies the vendor's PAT-006 record and the attestations for what no pipeline can see: executed contracts and completed rehearsals. Without it, those checks report `SKIPPED`.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-011
  settings: config/identity.yaml
  # Shared by the Terraform rules below: the stack, where the environments are listed and
  # which environment is production.
  rule_defaults:
    stack: terraform
    environments_from: settings.environments
    production: prod
  checks:
    - id: PAT-011.C01
      title: Claim is complete
      standards: [VEND-01, VEND-02, VEND-07, VEND-08, INT-01]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Presence: vendor + service + owners populated; Vendor relationship id, service name, and criticality tier; Agreement references (MSA, DPA, security schedule) and SLA summary"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-011.C02
      title: High-criticality services have an exit plan
      standards: [VEND-05]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "vendor.criticality_tier in ['high', 'critical']"
      source_rule: "Conditional: if criticality is high, require exit plan artifact and dated drill; Maintain an exit plan for critical dependencies: alternate suppliers, export formats, runbooks"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: exit_plan}
        - {type: markdown_sections, file: docs/exit-plan.md, sections: [Alternate suppliers, Export formats, Runbook]}
    - id: PAT-011.C03
      title: The exit drill is dated before go-live
      standards: [VEND-05]
      level: declaration
      checkpoints: [prod, operate]
      applies_when: "vendor.criticality_tier in ['high', 'critical']"
      source_rule: "Conditional: if criticality is high, require exit plan artifact and dated drill."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: exit_drill}
        - {type: attested, statement: exit-rehearsal, subject: vendor.vendor_relationship_id}
    - id: PAT-011.C04
      title: Regulated data has a DPA, security schedule and IdP integration
      standards: [VEND-02, VEND-09, INT-03]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.data_classification in ['Confidential', 'Restricted']"
      source_rule: "Conditional: if regulated/sensitive data, require DPA, encryption statements, and IdP integration evidence."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: regulated}
        - {type: tf_policy, resources: azuread_service_principal, inputs: {preferred_single_sign_on_mode: {one_of: [saml, oidc]}}}
    - id: PAT-011.C05
      title: Interface records point at real internal systems
      standards: [INT-01]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Cross-entity: interface records reference valid internal systems or integration accounts."
      rules:
        - {type: catalog_ref, kind: System, refs: [interfaces.*.from_system]}
    - id: PAT-011.C06
      title: People sign in through enterprise federation, with MFA
      standards: [INT-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Federation via enterprise IdP; enforce MFA and conditional access commensurate with classification."
      rules:
        - {type: tf_policy, resources: azuread_service_principal, inputs: {preferred_single_sign_on_mode: {one_of: [saml, oidc]}}}
        - {type: tf_mfa_coverage, scope: assigned}
        - {type: tf_policy, resources: azuread_conditional_access_policy, inputs: {state: {equals: enabled}}}
    - id: PAT-011.C07
      title: Integration secrets stay in the vault
      standards: [INT-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Secrets management: API keys and OAuth client secrets only in approved vaults"
      rules:
        - {type: no_secrets}
        - {type: tf_policy, resources: azuread_synchronization_secret, require: 0, inputs: {credential.value: {not_literal: true}}}
    - id: PAT-011.C08
      title: Runbooks cover outage, rotation, certificate expiry and emergency access
      standards: [VEND-03]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Runbooks: vendor outage, credential rotation, federation certificate expiry, and emergency access break-glass."
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Vendor outage, Credential rotation, Federation certificate expiry, Emergency access]}
    - id: PAT-011.C09
      title: The monitoring dashboard resolves
      standards: [VEND-03]
      level: runtime
      checkpoints: [prod, operate]
      source_rule: "Monitoring hooks for production SaaS dependencies at tier-appropriate depth (VEND-03)."
      rules:
        - {type: links_resolve, refs: [monitoring.health_or_usage_dashboard_link]}
    - id: PAT-011.C10
      title: Data export and deletion have been tested before go-live
      standards: [VEND-09]
      level: declaration
      checkpoints: [prod, operate]
      source_rule: "Schedule periodic tests of data export and account deletion workflows (VEND-09)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: export_test}
        - {type: attested, statement: export-deletion-test, subject: vendor.vendor_relationship_id}
    - id: PAT-011.C11
      title: Metadata agrees with the code
      standards: [VEND-01, VEND-06, VEND-07]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Create or update vendor relationship records (VEND-07), external service identifiers (VEND-01, VEND-06), and link to the consuming product or capability."
      rules:
        - {type: registry_ref, kind: vendor, id: vendor.vendor_relationship_id, fields: [vendor.relationship_owner, vendor.risk_tier], granted: PAT-006}
        - type: consistency
          agree:
            - [claim:vendor.external_service_ids, entities:Resource:saas-tenant]
            - [claim:identity_and_access.federation_method, terraform:azuread_service_principal.preferred_single_sign_on_mode]
            - [claim:identity_and_access.scim_enabled, terraform:azuread_synchronization_job.enabled]
            - [claim:implementation_owner_org_id, component:spec.owner]
    - id: PAT-011.C12
      title: The DPA is attested as executed before production data lands
      standards: [VEND-02, VEND-09]
      level: attestation
      checkpoints: [prod, operate]
      applies_when: "context.data_classification in ['Confidential', 'Restricted']"
      source_rule: "Conditional: if regulated/sensitive data, require DPA, encryption statements, and IdP integration evidence; Executed contract artifacts (or secure links with access control)."
      rules:
        - {type: attested, statement: dpa-executed, subject: vendor.vendor_relationship_id}
```

---

## 8) Team implementation template (copy/paste)

Use this template to capture implementation-specific metadata and connect each applicable standard to proof.

```yaml
pattern_application:
  pattern_id: PAT-011
  implementation_name: "<SaaS name + use case>"
  change_reference: "<ticket/epic/cr-id>"
  implementation_owner_org_id: "<ORG-ID>"
  implementation_owner_contact: "<team alias>"

  vendor:
    vendor_relationship_id: "<required>"
    external_service_ids:
      - "<required>"
    criticality_tier: "<low|medium|high|critical>"
    procurement_coordinator: "<required for new spend>"

  agreements:
    msa_reference: "<link or record id>"
    dpa_reference: "<required when personal/regulated data>"
    security_schedule_reference: "<required>"
    sla_summary_reference: "<VEND-08>"
    data_return_deletion_clause_reference: "<VEND-09>"

  data_and_compliance:
    data_classes: ["<list>"]
    regions: ["<list>"]
    subprocessors_acknowledged: true

  identity_and_access:
    federation_method: "<SAML|OIDC|other approved>"
    scim_enabled: "<true|false>"
    conditional_access_profile: "<link or id>"

  interfaces:
    - interface_id: "<required>"
      from_system: "<enterprise system or account>"
      to_system: "<SaaS service id>"
      data_classification: "<required when sensitive>"
      auth_method: "<required>"

  monitoring:
    health_or_usage_dashboard_link: "<required for production>"
    security_signal_sources: ["<SIEM|CASB|IdP|...>"]
    vendor_change_notification_process: "<link>"

  exit_and_continuity:
    exit_plan_link: "<required when criticality >= high>"
    last_exit_drill_date: "<ISO date or null>"
    last_data_export_test_date: "<ISO date>"

  standards_assertions:
    - standard_id: "VEND-01"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Presence: external service id + owner"
      evidence_links:
        - "<inventory link>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "VEND-02"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Executed security schedule or equivalent"
      evidence_links:
        - "<contract artifact link>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "VEND-09"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Clause + export/delete test evidence"
      evidence_links:
        - "<test ticket or log>"
      status: "PASS|WARN|FAIL|WAIVED"

  approval_and_exceptions:
    is_key_control_eligible: false
    waiver_required: false
    waiver_reference: "<required if waiver_required=true>"
```

**Standards completion checklist**
- `VEND-01` / `VEND-07`: relationship and service identifiers with owners.
- `VEND-02` / `VEND-08`: contract security content and SLAs documented.
- `VEND-03`: monitoring and vendor change handling in place.
- `VEND-05` / `VEND-09`: exit and data lifecycle obligations evidenced.
- `VEND-06`: components and integration paths tracked.
- `INT-01` / `INT-03`: interfaces and sensitivity declared.

---

## 9) Operational considerations

- **Monitoring & alerting**: synthetic checks for SSO and critical APIs; error budgets aligned to SLA tier.
- **Logging**: correlate SaaS admin actions with enterprise identity; avoid logging sensitive payloads in shared tools.
- **Runbooks**: vendor outage, credential rotation, federation certificate expiry, and emergency access break-glass.
- **FinOps**: license utilization reviews tied to deprovisioning and tier changes.

---

## 10) Security & risk considerations

- **Authentication / authorization**: disable local SaaS passwords where federation exists; enforce MFA; separate admin from user roles.
- **Data classification**: minimize data sent to SaaS; tokenize or aggregate where possible; document residual risk.
- **Encryption**: TLS for all integration paths; validate tenant-specific URLs to prevent wrong-tenant mistakes.
- **Secrets management**: API keys and OAuth client secrets only in approved vaults; rotation on staff transitions.
- **Supply chain**: verify vendor security attestations; track critical CVEs in vendor components used by connectors.

---

## 11) Compliance notes / exceptions

- If a vendor cannot meet baseline contractual security, route through risk acceptance with executive sponsor and time-bound remediation plan.
- Waivers must cite compensating controls (for example, network isolation or no production data) and expiry dates.

---

## 12) Reference implementation (optional)

- TBD (sample vendor packet checklist + sample `interfaces.csv` row for a federated SaaS + link to IdP change template)

**Template**: `backstage/templates/saas-identity/` (stack: `terraform`, IdP: Entra ID through the `azuread` provider). It generates the identity application for a workforce SaaS: federation, MFA, role assignments and SCIM provisioning as code. The repository is granted under this pattern and PAT-007, and passes every check in section 7 of both on its first run. A rendered example lives in `examples/pattern-kits/saas-identity/casewright-identity/`.

**Implementation contract (expected code and metadata)**

Every identity repository granted PAT-011 carries these artifacts. The template supplies them; `pattern-verify` keeps checking them on every change.

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.pat-011.yaml` | Section 8 completed, with no placeholders. With Confidential or Restricted data: DPA, security schedule and data return/deletion clause references. | C01, C04 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| Exit plan (high, critical) | `docs/exit-plan.md` and the claim's `exit_plan_link` | Alternate suppliers, export formats and runbook sections | C02 |
| Exit drill and export test (Prod gate) | The claim's `exit_and_continuity`, and `attestations/` in the registry | A dated exit drill (high, critical) and a dated data export and deletion test, each with an `exit-rehearsal` or `export-deletion-test` attestation in force | C03, C10 |
| Executed DPA (Prod gate, Confidential and Restricted) | `attestations/` in the registry | A `dpa-executed` attestation for the vendor, in force | C12 |
| Interfaces | The claim's `interfaces` | Each `from_system` is a System in the catalog | C05 |
| Federation and MFA | `identity/*.tf` | SAML or OIDC sign-on. Every role's group is covered by an enabled conditional access policy that requires MFA, and every conditional access policy is enabled, not report-only. | C04, C06 |
| Secrets | The whole repository and `identity/provisioning.tf` | No credentials in source. SCIM credential values are read from Key Vault or variables, never written in. | C07 |
| Runbook | `docs/runbook.md` | Vendor outage, credential rotation, federation certificate expiry and emergency access sections | C08 |
| Monitoring (Prod gate) | The claim's `monitoring.health_or_usage_dashboard_link` | The link resolves | C09 |
| Catalog, register and code agree | `catalog-info.yaml`, `identity/*.tf`, the registry's `vendors/` | The vendor is in the register with an owner and a risk tier, and holds a PAT-006 grant. There is a `saas-tenant` Resource for each external service ID. The sign-on mode and SCIM provisioning are as the claim says, and the owner matches. | C11 |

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
| Release Owner | EA / InfoSec / Procurement |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / InfoSec / Procurement |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
