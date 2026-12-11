# PAT-007 — Identity & Access Management Pattern (v1)

This is a **reference pattern** for implementing identity and access management consistently across services. It covers identity lifecycle management, authentication models, authorization enforcement, MFA requirements, federation with the enterprise identity provider, privileged access management, access certification, centralized policy decisions, and audit logging suitable for security operations and compliance review.

---

## Pattern metadata

- **Pattern ID**: `PAT-007`  
- **Name**: Identity & Access Management Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / InfoSec  
- **Primary domain**: Security & Risk Architecture  
- **TOGAF domain**: Security Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Application teams implement sign-in, API protection, and admin access in inconsistent ways—local accounts, shared service accounts, ad-hoc role models, and uneven MFA coverage. That weakens enterprise-wide assurance, complicates incident response, and makes it difficult to prove who accessed what, when, and under which policy.

**Outcome**
- A clear identity lifecycle tied to authoritative sources, authentication through the enterprise IdP (or approved federation), enforced authorization at the resource boundary (policy engine or equivalent), MFA and PAM for privileged and high-risk paths, periodic access certification for critical or regulated access, structured security audit logs (authentication, authorization decisions, admin actions), and documented threat assumptions aligned to the service’s data classification.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are building or significantly changing a service that exposes user-facing or machine-to-machine APIs.
- You are defining how operators, break-glass, or integration principals authenticate to production systems.
- You need to align with enterprise SSO, centralized groups/claims, and security monitoring (SIEM/SOC).

**Do not use this pattern when**
- The access problem is purely network segmentation with no application identity (use network security patterns and reference architecture for that layer).
- The workload is a batch integration with no interactive identity (pair with PAT-001 / batch patterns for non-interactive principals only).

**Applicability rules (lightweight)**
- If a system record declares external users, privileged operators, or regulated data, IAM controls from this pattern are expected to be evidenced in design and deployment reviews.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `SEC-01` — Identity and authentication must be defined for access paths  
- `SEC-02` — Least privilege must be enforced for privileged access  
- `SEC-05` — Threat modeling or risk assessment must be performed for high-impact changes  
- `SEC-06` — Data leakage prevention controls must exist for regulated flows  
- `SEC-13` — Multi-factor authentication must be used for privileged access  
- `SEC-15` — Identity lifecycle events must be governed and traceable  
- `SEC-16` — Access certifications must be performed for critical and regulated access  
- `SEC-17` — Privileged access must use approved PAM and break-glass controls  
- `APP-08` — Application logging must support operations and risk management  

**Derived from principles (IDs)**
- `SRD-01` — Address security and risk early  
- `SRD-02` — Design with least privilege and clear access boundaries  
- `SRD-03` — Make risk explicit and understandable  

---

## 4) Architecture (high-level design)

**Core components**
- **Authoritative identity source**: HR, workforce, contractor, customer, or workload identity source that drives identity creation, modification, suspension, and removal.
- **Enterprise IdP**: federation and authentication control plane for user and (where applicable) workload identity; issues tokens or asserts SAML/OIDC claims.
- **Application / API**: resource server validating tokens/sessions and enforcing scopes or permissions.
- **MFA / Step-up**: phishing-resistant or approved MFA for privileged paths; optional risk-based step-up for sensitive operations.
- **Policy engine**: central authorization (e.g., ABAC/RBAC service, OPA sidecar, or platform IAM) that evaluates allow/deny against roles, attributes, and resource metadata.
- **PAM / break-glass control**: approved privileged access mechanism for just-in-time elevation, emergency access, session logging, and post-use review.
- **IGA / access certification**: entitlement ownership, certification campaigns, and remediation workflow for critical, regulated, and privileged access.
- **Audit log / security telemetry**: append-only or tamper-evident stream of authn/authz/admin events to enterprise logging/SIEM with correlation identifiers.

**Mermaid (IAM architecture — demo context)**

```mermaid
flowchart TB
  subgraph Users
    U[User / Operator]
  end

  subgraph Identity
    IdP[(Enterprise IdP)]
    MFA[MFA / Step-up Provider]
  end

  subgraph Application
    App[Application / API]
    PE[Policy Engine]
  end

  subgraph Evidence
    Audit[(Security Audit Log / SIEM)]
  end

  U -->|1. Sign-in| IdP
  IdP -->|2. MFA challenge| MFA
  MFA -->|3. Assertion / token| IdP
  IdP -->|4. Token / session| App
  App -->|5. Evaluate access| PE
  PE -->|6. Allow / deny decision| App
  App -->|7. Authn / authz / admin events| Audit
  IdP -->|8. Session / token lifecycle events| Audit
```

**Mermaid (authentication flow — sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant U as User / Client
  participant I as Enterprise IdP
  participant M as MFA Provider
  participant A as Application / API
  participant P as Policy Engine
  participant L as Audit Log / SIEM

  U->>I: Start sign-in (OIDC/SAML)
  I->>M: Request MFA / step-up (privileged path)
  M-->>I: MFA success
  I-->>U: Issue tokens / establish session
  U->>A: API request with bearer token / session cookie
  A->>I: Validate token (JWKS / introspection)
  I-->>A: Claims + token validity
  A->>P: Authorize action (subject, resource, action, context)
  P-->>A: Allow / deny + reason code
  A-->>U: Response
  Note over A,L: Emit structured events: subject_id, tenant, resource, action, decision, correlation_id
  A-->>L: Security audit event
  I-->>L: Authentication lifecycle event (optional)
```

**Data flows**
- Authoritative source → IdP/IGA → application roles, groups, or entitlements.
- User → IdP → MFA (when required) → token/session → Application.
- Privileged user → PAM / break-glass workflow → time-bound elevated access → session or activity evidence.
- Application → Policy engine for each protected action (or batched where safe and documented).
- Application and IdP → Audit pipeline with correlation IDs shared with application request logs.

**Key decisions**
- **Decision**: Prefer OIDC/OAuth2 for APIs and browser apps; use SAML only where legacy constraints require it, with a documented exception.  
  - **Rationale**: Modern token validation, JWKS rotation, and clearer separation between authentication (IdP) and authorization (scopes/claims + policy).  
  - **Trade-offs**: Requires client libraries and clock skew handling; some legacy apps need a bridge or phased migration.  
- **Decision**: Centralize high-risk authorization in a policy engine rather than scattering checks only in code.  
  - **Rationale**: Consistent enforcement, easier audits, and fewer “forgotten” endpoints.  
  - **Trade-offs**: Latency and availability dependency—design fall-safe behavior (default deny) and caching rules explicitly.

---

## 5) Pattern steps (how to implement)

1. **Classify the service and define trust boundaries**  
   - Document data classes handled, privileged roles, and integration principals.  
   - Run or update threat modeling (`SEC-05`) focusing on token theft, session fixation, privilege escalation, and log injection.

2. **Define identity lifecycle and authoritative sources (`SEC-15`)**  
   - Identify the authoritative source for workforce, contractor, customer, service, and workload identities used by the system.  
   - Document joiner/mover/leaver triggers, deprovisioning SLA, service account ownership, and exception handling for local accounts.

3. **Register the application in the enterprise IdP**  
   - Configure redirect URIs, client authentication (confidential client where applicable), token lifetimes, and refresh behavior.  
   - Map enterprise groups or claims to application roles; avoid duplicating HR identity in app-local tables except where unavoidable and documented.

4. **Enforce MFA for privileged access (`SEC-13`)**  
   - Define “privileged” (e.g., production admin, customer data export, secrets management UI).  
   - Require phishing-resistant MFA for break-glass and highly privileged roles where the IdP supports it.

5. **Implement authorization at the boundary**  
   - Every externally reachable endpoint checks authentication and authorization before business logic.  
   - Integrate with the approved policy engine pattern (inline library, sidecar, or central PDP) and record decision reason codes for audit.

6. **Apply PAM and break-glass controls (`SEC-17`)**  
   - Route privileged production, cloud control plane, identity platform, security tooling, and regulated data administration through approved PAM or documented equivalent controls.  
   - Define break-glass accounts as exceptional, vaulted, time-bound, MFA-protected, logged, and reviewed after use.

7. **Define access certification model (`SEC-16`)**  
   - Assign entitlement owners for critical, regulated, and privileged access.  
   - Define certification cadence, reviewer responsibilities, remediation SLA, and evidence location.

8. **Instrument security audit logging (`APP-08`)**  
   - Log sign-in success/failure, MFA challenges, elevation, role changes, policy denials, and sensitive reads/writes without logging secrets or full payloads.  
   - Include `correlation_id`, `subject_id` (pseudonymized where required), `tenant_id`, `resource`, `action`, `decision`, and `client_id`.

9. **Operationalize**  
   - Dashboards for auth failure spikes; alerts for impossible travel or credential stuffing patterns where signals exist.  
   - Runbooks for account lockout, token compromise rotation, and IdP outage fallback (read-only degradation paths documented).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- TLS for all browser and API authentication traffic.  
- Authoritative identity source and joiner/mover/leaver process documented for in-scope identities.  
- No long-lived static passwords for service-to-service where machine identities exist; use workload identity or client credentials with rotation.  
- MFA on all privileged paths; default deny when policy engine or IdP is unreachable unless an explicit, time-bounded break-glass procedure exists.  
- Approved PAM or documented equivalent controls for privileged production and administrative access.  
- Access certification cadence and entitlement owner for critical, regulated, and privileged access.  
- Security audit events shipped to enterprise logging with retention aligned to compliance class.

**Recommended**
- Short access token lifetimes with refresh token rotation for interactive clients.  
- Step-up authentication for high-impact transactions (e.g., wire transfer, bulk export).  
- Periodic access reviews for standing privileged roles.

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- Application IdP registration identifier(s).  
- Authoritative identity source and deprovisioning SLA.  
- List of roles/scopes and mapping to IdP groups or claims.  
- MFA policy version and exception list (empty by default for privileged).  
- Policy engine integration point (module/service name) and default behavior on failure.  
- PAM policy or break-glass control reference for privileged access.  
- Certification cadence, entitlement owner, and evidence location for critical or regulated access.  
- Audit schema version and destination (log platform / SIEM index).

**Verification rules (suggested)**
- **Presence**: IdP app registration + documented auth protocol for each public entrypoint.  
- **Lifecycle**: Authoritative identity source + joiner/mover/leaver process + deprovisioning SLA documented for in-scope identities.  
- **Conditional**: If `data_classification` is Confidential/Restricted, require policy engine on data access APIs and DLP considerations (`SEC-06`) evidenced in design.  
- **Privileged**: Any `admin` or `break-glass` role requires `SEC-13` evidence (MFA method, IdP conditional access policy link).  
- **PAM**: Privileged production, identity platform, security tooling, and regulated data administration require PAM or approved equivalent evidence.  
- **Certification**: Critical, regulated, and privileged entitlements require owner, cadence, and most recent certification evidence.  
- **Logging**: Spot-check that denied requests emit `decision=deny` with stable reason codes.

**Evidence**
- IdP configuration export or admin screenshot (sanitized).  
- Identity lifecycle workflow and deprovisioning evidence.  
- Sample redacted audit event JSON matching the schema.  
- PAM policy, access request, or break-glass review evidence.  
- Access certification campaign and remediation evidence.  
- Threat model excerpt covering authn/z abuse cases.  
- Pen-test or security review ticket referencing IAM controls.

**Machine-readable checks**

`pattern-verify` (`tools/pattern_verify/`) reads the block below and runs it in each granted repository's pipeline. Each check:
- quotes the sentence of this pattern it encodes (`source_rule`)
- names the standards it evidences
- names the pipeline stages it runs at (`checkpoints`)

Rule files live in `checks/PAT-007/`. Section 12 lists the code and metadata these checks expect. The Terraform rules read the IdP configuration as code (today, Entra ID through the `azuread` provider). A repository on another stack reports `SKIPPED` for these checks until rules for it exist; it never passes silently.

```yaml
verification:
  checkpack_version: 1.0.0
  rules_dir: checks/PAT-007
  settings: config/identity.yaml
  # Shared by the Terraform rules below: the stack, where the environments are listed and
  # which environment is production.
  rule_defaults:
    stack: terraform
    environments_from: settings.environments
    production: prod
  checks:
    - id: PAT-007.C01
      title: Claim is complete
      standards: [SEC-01, SEC-15, SEC-16, SEC-17, APP-08]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Required capture fields (minimum): Application IdP registration identifier(s); List of roles/scopes and mapping to IdP groups or claims; MFA policy version and exception list; Audit schema version and destination (log platform / SIEM index)"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: complete}
    - id: PAT-007.C02
      title: Identity lifecycle is documented
      standards: [SEC-15]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Lifecycle: Authoritative identity source + joiner/mover/leaver process + deprovisioning SLA documented for in-scope identities."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: lifecycle}
    - id: PAT-007.C03
      title: The application is registered in the enterprise IdP as code, with its protocol
      standards: [SEC-01]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Presence: IdP app registration + documented auth protocol for each public entrypoint; use SAML only where legacy constraints require it, with a documented exception"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: protocol}
        - {type: tf_policy, resources: azuread_application, inputs: {identifier_uris: {contains_claim: identity.idp_application_id}}}
        - {type: tf_policy, resources: azuread_service_principal, inputs: {preferred_single_sign_on_mode: {equals_claim: identity.protocols}}}
    - id: PAT-007.C04
      title: Roles come from enterprise groups, and only assigned groups can sign in
      standards: [SEC-02, SEC-15]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Map enterprise groups or claims to application roles; avoid duplicating HR identity in app-local tables except where unavoidable and documented"
      rules:
        - {type: tf_role_mapping}
        - {type: tf_policy, resources: azuread_service_principal, inputs: {app_role_assignment_required: {equals: true}}}
    - id: PAT-007.C05
      title: Privileged roles need MFA through conditional access
      standards: [SEC-13]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Privileged: Any admin or break-glass role requires SEC-13 evidence (MFA method, IdP conditional access policy link)."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: privileged_mfa}
        - {type: tf_mfa_coverage, scope: privileged}
    - id: PAT-007.C06
      title: Privileged access goes through PAM and a break-glass process
      standards: [SEC-17]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "PAM: Privileged production, identity platform, security tooling, and regulated data administration require PAM or approved equivalent evidence."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: privileged_access}
    - id: PAT-007.C07
      title: Privileged entitlements have an owner and a certification cadence
      standards: [SEC-16]
      level: declaration
      checkpoints: [pr, build]
      source_rule: "Certification: Critical, regulated, and privileged entitlements require owner, cadence, and most recent certification evidence."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: certification}
    - id: PAT-007.C08
      title: The latest certification evidence resolves
      standards: [SEC-16]
      level: runtime
      checkpoints: [operate]
      source_rule: "Certification: Critical, regulated, and privileged entitlements require owner, cadence, and most recent certification evidence."
      rules:
        - {type: links_resolve, refs: [access_certification.latest_campaign_evidence]}
    - id: PAT-007.C09
      title: The threat model covers authentication and authorization abuse
      standards: [SEC-05]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Run or update threat modeling (SEC-05) focusing on token theft, session fixation, privilege escalation, and log injection."
      rules:
        - {type: markdown_sections, file: docs/threat-model.md, sections: [Token theft, Session fixation, Privilege escalation, Log injection]}
    - id: PAT-007.C10
      title: Confidential and Restricted data have a fail-closed policy engine and a leakage review
      standards: [SEC-06]
      level: artifact
      checkpoints: [pr, build]
      applies_when: "context.data_classification in ['Confidential', 'Restricted']"
      source_rule: "Conditional: If data_classification is Confidential/Restricted, require policy engine on data access APIs and DLP considerations (SEC-06) evidenced in design."
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: policy_engine}
        - {type: markdown_sections, file: docs/threat-model.md, sections: [Data leakage]}
    - id: PAT-007.C11
      title: Denied requests are logged with decision=deny and a stable reason code
      standards: [APP-08]
      level: artifact
      checkpoints: [pr, build]
      source_rule: "Logging: Spot-check that denied requests emit decision=deny with stable reason codes; Sample redacted audit event JSON matching the schema"
      rules:
        - {type: claim_schema, schema: pattern-application.schema.json, def: audit_events, file: docs/audit-events.sample.json}
```

---

## 8) Team implementation template (copy/paste)

Use this template to capture implementation-specific metadata and connect each applicable standard to proof.

```yaml
pattern_application:
  pattern_id: PAT-007
  implementation_name: "<service name>"
  change_reference: "<ticket/epic/cr-id>"
  implementation_owner_org_id: "<ORG-ID>"
  implementation_owner_contact: "<team alias>"

  identity:
    authoritative_source: "<HRIS|IdP|customer IAM|workload identity platform|other approved>"
    idp_application_id: "<required>"
    protocols: "<oidc|saml|mixed>"
    federation_notes: "<if B2B or external IdP>"
    joiner_mover_leaver_process: "<workflow or policy link>"
    deprovisioning_sla: "<hours/days>"

  authentication:
    interactive_mfa_required: true
    privileged_mfa_method: "<phishing-resistant|approved enterprise method>"
    service_principal_model: "<workload identity|client credentials|other approved>"

  authorization:
    policy_engine: "<product or module>"
    default_on_policy_failure: "deny"
    rbac_or_abac_model: "<describe>"

  privileged_access:
    pam_model: "<approved PAM|JIT platform|documented equivalent>"
    break_glass_process: "<policy/runbook link>"
    session_logging: "<enabled|not supported|compensating control>"

  access_certification:
    entitlement_owner: "<role or group>"
    cadence: "<quarterly|semiannual|annual|risk-based>"
    remediation_sla: "<days>"
    latest_campaign_evidence: "<link>"

  audit_logging:
    schema_version: "<semver>"
    destination: "<log platform / SIEM>"
    fields_present:
      - correlation_id
      - subject_id
      - resource
      - action
      - decision
      - reason_code

  standards_assertions:
    - standard_id: "SEC-01"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Presence: idp_application_id + protocol per entrypoint"
      evidence_links:
        - "<IdP app registration link (internal)>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "SEC-13"
      applies: "<true when privileged roles exist>"
      required_fields_satisfied: "<true|false>"
      verification_rule_refs:
        - "Privileged paths require MFA policy reference"
      evidence_links:
        - "<conditional access / MFA policy link>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "SEC-15"
      applies: true
      required_fields_satisfied: "<true|false>"
      verification_rule_refs:
        - "Lifecycle: authoritative identity source + deprovisioning SLA"
      evidence_links:
        - "<identity lifecycle workflow or provisioning evidence>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "SEC-16"
      applies: "<true when critical, regulated, or privileged access exists>"
      required_fields_satisfied: "<true|false>"
      verification_rule_refs:
        - "Certification: entitlement owner + cadence + latest review evidence"
      evidence_links:
        - "<access certification campaign or attestation link>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "SEC-17"
      applies: "<true when privileged access exists>"
      required_fields_satisfied: "<true|false>"
      verification_rule_refs:
        - "PAM: privileged access uses approved PAM or equivalent controls"
      evidence_links:
        - "<PAM policy / access request / break-glass evidence>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "APP-08"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Sample events + schema version"
      evidence_links:
        - "<dashboard or doc with redacted samples>"
      status: "PASS|WARN|FAIL|WAIVED"

  approval_and_exceptions:
    waiver_required: false
    waiver_reference: "<required if waiver_required=true>"
```

**Standards completion checklist**
- `SEC-01`: Every access path has a defined IdP-backed identity or approved workload identity.  
- `SEC-02`: Roles/scopes documented; default deny; separation of duties for admin vs operator where applicable.  
- `SEC-05`: Threat model updated for IAM changes.  
- `SEC-06`: Sensitive exports and integrations reviewed for leakage paths (DLP, egress, logging redaction).  
- `SEC-13`: Privileged MFA enforced in IdP and verified in test accounts.  
- `SEC-15`: Identity lifecycle source, deprovisioning SLA, and service account owner documented.  
- `SEC-16`: Entitlement owner, certification cadence, and remediation evidence documented for critical or regulated access.  
- `SEC-17`: Privileged access uses approved PAM or equivalent controls; break-glass is logged and reviewed.  
- `APP-08`: Security-relevant events emitted with correlation IDs and retention documented.

---

## 9) Operational considerations

- **IdP dependency**: document behavior when IdP is degraded (cached validation limits, read-only mode, maintenance windows).  
- **Token incidents**: runbook for mass session revocation, client secret rotation, and JWKS key rollover.  
- **Lifecycle drift**: monitor orphaned accounts, disabled-source identities with active app entitlements, and service accounts without owners.  
- **Certification fatigue**: keep reviews risk-based and entitlement-owner driven so reviewers can make meaningful decisions.  
- **Support load**: self-service password/MFA recovery flows to reduce operator toil; monitor helpdesk spikes after policy tightening.  
- **Drills**: periodic tabletop for credential phishing and token theft scenarios using audit queries.

---

## 10) Security & risk considerations

- **Token handling**: store tokens only in secure client constructs (HTTP-only cookies or OS keychain); avoid URL query parameters for secrets.  
- **Least privilege**: scope API clients narrowly; rotate credentials; audit standing access.  
- **Federation**: vet external IdPs and claim mapping; protect against issuer confusion and audience mismatch.  
- **Logging**: never log refresh tokens, passwords, or raw MFA secrets; pseudonymize where regulations require.

---

## 11) Compliance notes / exceptions

- Legacy applications that cannot adopt OIDC within a quarter may operate under a time-bound waiver with compensating controls (e.g., enforced IP allow lists + enhanced monitoring)—must be approved by InfoSec and tracked to remediation.  
- Regional data residency may constrain where audit logs are stored; document the region and legal basis in the system record.

---

## 12) Reference implementation (optional)

- Demo: sample OIDC confidential client with policy engine sidecar, synthetic `/admin` endpoint requiring step-up MFA, and Fluent Bit → SIEM pipeline shipping `authz_decision` events (repository TBD).

**Template**: `backstage/templates/saas-identity/` (stack: `terraform`, IdP: Entra ID through the `azuread` provider). It generates the identity application for a workforce SaaS. The repository is granted under this pattern and PAT-011, and passes every check in section 7 of both on its first run. A rendered example lives in `examples/pattern-kits/saas-identity/casewright-identity/`.

**Implementation contract (expected code and metadata)**

Every repository granted PAT-007 for an IdP application carries these artifacts. The template supplies them; `pattern-verify` keeps checking them on every change. Teams may change the code freely as long as the checks still pass.

| Artifact | Path | What it must show | Checked by |
|---|---|---|---|
| Claim | `.architecture/pattern-application.pat-007.yaml` | Section 8 completed, plus the section 7 capture fields that section 8 lacks: the role-to-group mappings, and the MFA policy reference and exception list | C01, C02, C05, C06, C07, C10 |
| Grant | `.architecture/grants/<grant-id>.yaml` | Signed grant for this pattern and version, bound to the claim's hash | Runner (before any check) |
| IdP application | `identity/main.tf` | An application registration whose identifier is the claim's `idp_application_id`, and an enterprise application whose sign-on mode is the claim's protocol. SAML only with a documented exception. | C03 |
| Roles and groups | `identity/main.tf` | App roles exactly as the claim maps them. Each is assigned to the claimed enterprise group, looked up by name, and assignment is required, so nobody else can sign in. | C04 |
| MFA for privileged roles | `identity/access.tf` | An enabled conditional access policy that applies to the application, includes each privileged role's group, and requires MFA or an authentication strength | C05 |
| PAM and certification | The claim | PAM model and break-glass process; entitlement owner, cadence and remediation SLA, wherever privileged roles exist | C06, C07 |
| Certification evidence (Operate) | The claim's `access_certification.latest_campaign_evidence` | The link resolves | C08 |
| Threat model | `docs/threat-model.md` | Token theft, session fixation, privilege escalation and log injection sections; a data leakage section for Confidential and Restricted data | C09, C10 |
| Policy engine | The claim | Named, with `default_on_policy_failure: deny` for Confidential and Restricted data | C10 |
| Audit events | `docs/audit-events.sample.json` | Events carrying the six audit fields, including a denial with `decision: deny` and a stable reason code | C11 |

**Other stacks.** The declaration, threat-model and audit-sample checks are stack-neutral. The IdP checks above are written for Entra ID as Terraform. A template for another IdP (for example Okta) ships equivalent rules under the same check IDs. A check with no rule for the repository's stack reports `SKIPPED`; it never passes silently.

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
| Release Owner | EA / InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
