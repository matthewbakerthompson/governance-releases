# PAT-004 — Cloud-Native Deployment Pattern (v1)

This is a **reference pattern** for deploying workloads to cloud-native infrastructure with infrastructure-as-code, proper secrets management, dependency declaration, environment separation, and operability baseline.

---

## Pattern metadata

- **Pattern ID**: `PAT-004`  
- **Name**: Cloud-Native Deployment Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Platform  
- **Primary domain**: Platform Infrastructure & Hosting  
- **TOGAF domain**: Technology Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Teams provision managed platform services (databases, caches, queues, storage buckets) through ad-hoc processes—clicking through console UIs, copying configuration from other environments, hardcoding credentials, or failing to declare the dependency at all. This leads to configuration drift between environments, secrets leaking into source code, undocumented platform dependencies, missing encryption, and services that can't be rebuilt after an incident.

**Outcome**
- A platform service provisioned through infrastructure-as-code with externalized configuration, secrets managed via an approved vault, encryption configured by default, the dependency explicitly declared in the system record, environment parity maintained, and baseline monitoring in place.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are provisioning a new managed platform service (RDS, ElastiCache, SQS, S3, Azure SQL, Cosmos DB, etc.) for an application.
- You are migrating an existing manually-provisioned service to infrastructure-as-code.
- You are adding a new platform dependency to an existing system.

**Do not use this pattern when**
- You are consuming an already-provisioned shared service that another team owns (you are the consumer, not the provisioner).
- The "service" is application-level code, not a platform-managed resource.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `PLAT-01` — Hosting model and provider must be declared for systems
- `PLAT-02` — Platform dependencies must be explicit
- `PLAT-03` — Configuration management must be used for platform components
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `PLAT-05` — Backup and restore must be implemented for critical tiers
- `PLAT-07` — Environment separation must be maintained for critical systems
- `PLAT-10` — Cryptographic key management must be defined for sensitive assets
- `PLAT-11` — Standard platform baselines should be used for critical services
- `APP-04` — Configuration must be externalized from application code
- `APP-06` — Application dependencies must be explicit
- `SEC-03` — Secrets and credentials must be managed securely
- `SEC-10` — Secrets must be centrally managed and rotated for critical systems
- `PLAT-09` — Systems should support cost allocation through tagging and ownership metadata

**Derived from principles (IDs)**
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRO-02` — Expect failure and design for recovery
- `SRO-04` — Prefer automation over manual intervention

---

## 4) Architecture (high-level design)

**Core components**
- **Application**: the system consuming the platform service
- **Platform Service**: the managed resource (database, cache, queue, storage)
- **IaC Module**: Terraform/CloudFormation/Bicep module that provisions and configures the service
- **Secret Store**: vault for connection strings, credentials, and keys
- **Key Management**: platform KMS for encryption keys
- **Monitoring**: health, performance, and capacity metrics for the provisioned service

**Mermaid (provisioning architecture)**

```mermaid
flowchart TD
  IaC[IaC Module] -->|provisions| Service[(Platform Service)]
  IaC -->|creates| Secrets[Secret Store / Vault]
  IaC -->|configures| KMS[Key Management / KMS]
  IaC -->|configures| Monitoring[Monitoring / Alerts]
  
  App[Application] -->|reads credentials| Secrets
  App -->|connects| Service
  
  Service -->|encrypted at rest| KMS
  Service -->|metrics / logs| Monitoring
  
  IaC -->|identical config| EnvDev[Dev Environment]
  IaC -->|identical config| EnvStage[Staging Environment]
  IaC -->|identical config| EnvProd[Production Environment]
```

**Mermaid (provisioning lifecycle)**

```mermaid
sequenceDiagram
  autonumber
  participant D as Delivery Team
  participant R as Code Repository
  participant P as CI/CD Pipeline
  participant C as Cloud Platform
  participant V as Secret Store
  participant M as Monitoring

  D->>R: Write IaC module (Terraform/CFN/Bicep)
  D->>R: Define service config (size, encryption, backup, networking)
  R->>P: Trigger pipeline (PR merge)
  P->>C: Plan + apply infrastructure
  C-->>P: Service provisioned
  C->>V: Store credentials / connection string
  P->>M: Configure health checks + alerts
  P-->>D: Deployment complete
  
  Note over D,M: Application reads credentials from vault at runtime — never from code or env files
  
  D->>R: Update system record (declare platform dependency)
```

**Key decisions**
- **Decision**: All platform services must be provisioned via infrastructure-as-code, not console/manual processes.
  - **Rationale**: IaC ensures reproducibility, environment parity, auditability, and disaster recovery. A manually provisioned database cannot be rebuilt reliably after an incident.
  - **Trade-offs**: Requires IaC competency on the team and may slow initial setup compared to clicking through a console. Offset by drastically reduced risk and toil over time.

- **Decision**: Encryption at rest is enabled by default and uses platform-managed keys; customer-managed keys for regulated data.
  - **Rationale**: Reduces the chance of provisioning an unencrypted data store. Customer-managed keys provide additional control for regulated workloads.
  - **Trade-offs**: Customer-managed keys add key lifecycle management overhead.

---

## 5) Pattern steps (how to implement)

1. **Select the platform service and baseline**
   - Choose the managed service appropriate to the workload (e.g., RDS for relational, ElastiCache for caching)
   - Use the organization's standard baseline module/template if available

2. **Write the infrastructure-as-code module**
   - Define the service resource with: instance type/size, storage, networking (private subnet), encryption settings, backup configuration
   - Use variables/parameters for environment-specific values (no hardcoded environment names or sizes)

3. **Configure encryption**
   - Enable encryption at rest (default: platform-managed key)
   - For regulated data stores: use a customer-managed KMS key with defined rotation
   - Enable encryption in transit (TLS) for all connections

4. **Configure secrets management**
   - Store connection strings, passwords, and API keys in the approved secret store (Vault, AWS Secrets Manager, Azure Key Vault)
   - Application reads secrets at runtime — never from source code, environment files, or CI/CD variables
   - Define rotation policy for credentials

5. **Configure backup and recovery**
   - Enable automated backups with retention aligned to the system's RPO
   - Test restore in a non-production environment before go-live
   - Document the recovery procedure

6. **Implement environment separation**
   - Use the same IaC module across dev/staging/prod with environment-specific parameter files
   - Ensure production uses separate network segments, credentials, and encryption keys
   - Restrict production access to authorized roles

7. **Declare the platform dependency**
   - Add the service to `systems.platform_service_dependencies` in the system record
   - Document the dependency relationship for impact analysis

8. **Set up monitoring**
   - Configure health checks, performance metrics, and capacity alerts
   - Alert on connection failures, high latency, storage thresholds, and replication lag
   - Link dashboards to the system's operability baseline

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Infrastructure-as-code for all platform services
- Encryption at rest enabled
- Encryption in transit (TLS) enabled
- Credentials stored in approved secret store (not in code)
- Backup configured for production services
- Platform dependency declared in system record

**Recommended**
- Standard IaC module/template from platform team
- Customer-managed KMS keys for regulated data
- Credential rotation policy
- Capacity alerting thresholds defined

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.platform_service_dependencies` (service name and type)
- `systems.hosting` and `systems.provider`
- IaC module reference (repository link)
- Secret store reference (vault path)

**Verification rules (suggested)**
- IaC module exists and is used across environments
- Encryption at rest is enabled (automated check where possible)
- No credentials in source code (secret scanning)
- Backup policy exists for production services
- Environment separation verified (separate credentials, network segments)

**Evidence**
- IaC module link (Terraform/CFN/Bicep repository)
- Secret store path reference
- Encryption configuration evidence (KMS key reference)
- Backup policy and last restore test
- Monitoring dashboard link

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-004/`. Section 12 lists the code and metadata these checks expect.

The Terraform rules (`tf_*`) read the root module and each environment's variable file with python-hcl2. Where python-hcl2 is not installed, they read the `terraform show -json` plan the pipeline wrote for each environment. A repository on another IaC stack reports `SKIPPED` for these checks until rules for that stack exist; it never passes silently.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-004
  settings: config/deployment.yaml
  # Shared by every rule below: the IaC stack, the platform's baseline module registry,
  # the claim field that lists the environments, and which environment is production.
  rule_defaults:
    stack: terraform
    module_source: "git::https://git.internal/platform/terraform-modules//"
    environments_from: iac.environments
    production: prod
  checks:
    - id: PAT-004.C01
      title: Claim is complete
      standards: [PLAT-01, PLAT-02, APP-06]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Required capture fields (minimum): systems.platform_service_dependencies (service name and type); systems.hosting and systems.provider; IaC module reference (repository link); Secret store reference (vault path)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-004.C02
      title: The consuming system exists in the catalog
      standards: [PLAT-02, APP-06]
      level: reference
      checkpoints: [pr, build]
      source_rule: "Platform dependency declared in system record"
      rules:
        - {type: catalog_ref, kind: System, refs: [systems.system_id]}
    - id: PAT-004.C03
      title: One pinned baseline module is used across environments
      standards: [PLAT-03, PLAT-11, APP-04]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "IaC module exists and is used across environments"
      rules:
        - {type: tf_module, inputs_from_variables: [environment, instance_class, storage_gb]}
        - {type: tf_env_files}
    - id: PAT-004.C04
      title: Encryption at rest is enabled in every environment
      standards: [PLAT-04]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Encryption at rest is enabled (automated check where possible)"
      rules:
        - {type: tf_policy, inputs: {encryption_at_rest: {equals: true}}}
    - id: PAT-004.C05
      title: Regulated data stores use a customer-managed key
      standards: [PLAT-04, PLAT-10]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "data.data_classification in ['Confidential', 'Restricted']"
      source_rule: "For regulated data stores: use a customer-managed KMS key with defined rotation"
      rules:
        - {type: tf_policy, inputs: {kms_key_id: {set: true}}}
    - id: PAT-004.C06
      title: No credentials in source; the service's credentials go to the secret store
      standards: [SEC-03, SEC-10, APP-04]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "No credentials in source code (secret scanning)"
      rules:
        - {type: no_secrets}
        - {type: tf_policy, inputs: {secret_store_path: {set: true}}}
    - id: PAT-004.C07
      title: Production backups are configured
      standards: [PLAT-05]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Backup policy exists for production services"
      rules:
        - {type: tf_backup, inputs: {backup_retention_days: {min: 1}, backup_window: {set: true}}, backup_resources: [[aws_backup_plan, aws_backup_selection]]}
    - id: PAT-004.C08
      title: Production has its own network, key and credentials
      standards: [PLAT-07, PLAT-10, SEC-10]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Environment separation verified (separate credentials, network segments)"
      rules:
        - {type: tf_policy, inputs: {vpc_id: {set: true, distinct: true}, subnet_ids: {set: true, distinct: true}, kms_key_id: {distinct: true}, secret_store_path: {varies_by_environment: true}}}
    - id: PAT-004.C09
      title: The IaC, the claim and the catalog list the same platform services
      standards: [PLAT-02, APP-06]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Add the service to systems.platform_service_dependencies in the system record"
      rules:
        - {type: tf_dependencies}
    - id: PAT-004.C10
      title: Metadata agrees with the code
      standards: [PLAT-01, PLAT-02]
      level: reference
      checkpoints: [pr, build]
      source_rule: "systems.hosting and systems.provider"
      rules:
        - type: consistency
          system: systems.system_id
          agree:
            - [claim:systems.system_id, component:spec.system]
            - [claim:implementation_owner_org_id, component:spec.owner]
            - [claim:systems.hosting, system-annotation:architecturemethod.io/hosting, terraform:hosting]
            - [claim:systems.provider, system-annotation:architecturemethod.io/provider]
        - {type: tf_policy, inputs: {secret_store_path: {equals_claim: secrets.secret_store_path}}}
    - id: PAT-004.C11
      title: Recovery procedure and restore test are documented
      standards: [PLAT-05]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Test restore in a non-production environment before go-live; Document the recovery procedure"
      rules:
        - {type: markdown_sections, file: docs/runbook.md, sections: [Recovery procedure, Restore test]}
    - id: PAT-004.C12
      title: Backup policy and restore test evidence links resolve
      standards: [PLAT-05]
      level: runtime
      checkpoints: [prod, operate]
      source_rule: "Backup policy and last restore test"
      rules:
        - {type: links_resolve, refs: [evidence.backup_policy_link, evidence.restore_test_link]}
```

---

## 8) Operational considerations

- **Drift detection**: use IaC plan/drift detection to identify manual changes to provisioned services
- **Capacity planning**: monitor storage growth, connection pool usage, and throughput for right-sizing
- **Upgrade lifecycle**: managed services have upgrade cycles; track EOL/deprecation for database engines and runtimes
- **Cost visibility**: tag provisioned resources for cost allocation

---

## 9) Security & risk considerations

- **Least privilege**: application service accounts should have minimum required permissions on the platform service
- **Network isolation**: platform services should be in private subnets, not publicly accessible
- **Secret rotation**: credentials should have a defined rotation cadence; long-lived static credentials are a risk
- **Encryption key access**: restrict KMS key usage to authorized services and roles

---

## 10) Compliance notes / exceptions

- Existing manually-provisioned platform services should be migrated to IaC on a prioritized basis, starting with critical and regulated systems.
- If a managed service does not support encryption at rest natively, document the compensating control and route through permitting.

---

## 11) IaC template example — Terraform module skeleton

The PAT-004 template (section 12) seeds `infra/main.tf` from this skeleton.

```hcl
# Example: Terraform module for provisioning a managed database
# Adjust to your cloud provider and service

module "database" {
  source = "git::https://git.internal/platform/terraform-modules//managed-database?ref=v2.1"

  # Identity
  name        = "${var.app_name}-${var.environment}-db"
  environment = var.environment     # dev | staging | prod
  owner_team  = var.owner_team

  # Sizing (environment-specific via tfvars)
  instance_class = var.db_instance_class
  storage_gb     = var.db_storage_gb

  # Networking
  vpc_id     = var.vpc_id
  subnet_ids = var.private_subnet_ids
  
  # Encryption
  encryption_at_rest = true
  kms_key_id         = var.kms_key_id   # null = platform-managed, set for regulated
  
  # Backup
  backup_retention_days = var.backup_retention_days   # e.g., 7 for prod, 1 for dev
  backup_window         = "03:00-04:00"

  # Secrets
  secret_store_path = "${var.app_name}/${var.environment}/database"

  # Monitoring
  enable_enhanced_monitoring = var.environment == "prod"
  alarm_sns_topic            = var.alarm_sns_topic

  # Tags
  tags = {
    Application = var.app_name
    Environment = var.environment
    Owner       = var.owner_team
    CostCenter  = var.cost_center
  }
}
```

---

## 12) Reference implementation (optional)

**Template**: `backstage/templates/pat-004/` (stack: `terraform`). It seeds `infra/main.tf` from the section 11 skeleton and generates a repository that passes every check in section 7 on its first run. A rendered example lives in `examples/pattern-kits/pat-004/dispute-case-store/`.

**Implementation contract (expected code and metadata)**

Every repository granted PAT-004 carries these artifacts. The template supplies them; `pattern-verify` keeps checking them on every change. Teams may change the code freely as long as the checks still pass.

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.yaml` | The section 7 capture fields: system, hosting, provider, platform service dependencies (name and type), IaC module reference, secret store path. It also records the data classification, which decides whether a customer-managed key is needed (section 5 step 3). No placeholders. | C01, C05 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| System record | The catalog System entity named by `systems.system_id` | Exists; its `architecturemethod.io/hosting` and `architecturemethod.io/provider` annotations match the claim, and the hosting matches the IaC's provider | C02, C10 |
| Catalog entities | `catalog-info.yaml` | A Component with the claim's owner, system and service tier, and a Resource for each declared platform service | C09, C10 |
| Deployment settings | `config/deployment.yaml` | `stack: terraform`, the root module folder, and where the environment variable files and plans are | Every Terraform check |
| Root module | `infra/*.tf` | Calls the platform baseline module (`git.internal/platform/terraform-modules`), pinned to a release with `?ref=` so every environment runs the same version. `environment`, `instance_class` and `storage_gb` come from variables, and no environment name is hard-coded. | C03 |
| Environment files | `infra/envs/<env>.tfvars`, one per environment in the claim | Each sets `environment` to its own name and sets the same variables as the others, including every variable without a default | C03 |
| Encryption at rest | `infra/main.tf` | `encryption_at_rest` is `true` in every environment | C04 |
| Customer-managed key (Confidential and Restricted data) | `infra/envs/*.tfvars` | `kms_key_id` is set in every environment | C05 |
| Secrets | The whole repository and `infra/main.tf` | No credentials in source. `secret_store_path` is set, differs by environment and equals the claim's path. | C06, C08, C10 |
| Production backups | `infra/envs/prod.tfvars`, `infra/main.tf` | In production, automated backups are on (`backup_retention_days` of at least 1) with a `backup_window`, or the configuration declares an AWS Backup plan and selection | C07 |
| Environment separation | `infra/envs/prod.tfvars` | Production's VPC, subnets and KMS key differ from every other environment's | C08 |
| Platform dependencies | `infra/*.tf`, the claim and `catalog-info.yaml` | Every baseline module call is declared in the claim, with a type matching the module, and has a Resource entity. Every declared service is provisioned. | C09 |
| Recovery runbook | `docs/runbook.md` | Recovery procedure and Restore test sections | C11 |
| Backup evidence (Prod gate) | The claim's `evidence` links | The backup policy and last restore test links resolve | C12 |

**Other stacks.** The declaration, reference, secret-scan and runbook checks are stack-neutral. The Terraform checks above are written for `terraform`; they read the HCL with python-hcl2, or the pipeline's `terraform show -json` plans. A template for CloudFormation or Bicep ships equivalent rules under the same check IDs. A check with no rule for the repository's stack reports `SKIPPED`; it never passes silently.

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
