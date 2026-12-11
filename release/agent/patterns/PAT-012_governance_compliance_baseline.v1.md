# PAT-012 — Governance & Compliance Baseline Pattern (v1)
This is a **reference pattern** teams can copy to embed governance controls into delivery workflows: standards evaluation, controlled exceptions, durable evidence, measurable compliance, and transparent reporting to architecture and risk forums.

---

## Pattern metadata

- **Pattern ID**: `PAT-012`  
- **Name**: Governance & Compliance Baseline Pattern  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Architecture Governance  
- **Primary domain**: Governance & Risk  
- **TOGAF domain**: Business Architecture  
- **Last reviewed**: 2026-02-11  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Delivery teams experience governance as late-stage paperwork: standards are discovered after design is fixed, waivers are informal, evidence scatters across tickets and drives, and leadership lacks a consistent view of risk-weighted compliance.

**Outcome**
- Governance becomes a thin, repeatable layer in the delivery pipeline—initiatives are classified early, standards applicability is explicit, exceptions are time-bound and traceable, evidence is retained in known locations, and dashboards show posture by product, domain, and standard.

---

## 2) When to use / when not to use

**Use this pattern when**
- You are starting or materially changing an initiative that must demonstrate alignment to enterprise standards (new product, major migration, vendor substitution, regulated scope).
- You need a common checkpoint model across portfolios for EA, risk, and audit readiness.

**Do not use this pattern when**
- The work is trivial maintenance with no standards touchpoints and no change to compliance scope (use lightweight change records only).
- The question is purely technical implementation detail already covered by a single deep pattern (for example, only API contract mechanics—use `PAT-001` as primary).

**Applicability rules (lightweight)**
- If a change updates architecture baselines, standards applicability matrices, or exception registers, this pattern is recommended.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**

- `GOV-01` — Eligible changes must undergo standards evaluation
- `GOV-02` — Permitting must be used when deviations are required
- `GOV-03` — Waivers must be explicit approved and time-boxed
- `GOV-04` — Governance evidence must be retained for auditability
- `GOV-05` — Standards and reference catalogs must be versioned and reviewed
- `GOV-06` — Standards compliance should be measurable
- `GOV-07` — Eligible work should prefer approved patterns
- `GOV-09` — Standards evaluation should be packaged by change type
- `GOV-11` — Exceptions must be recorded in a centralized register
- `GOV-12` — Standards ownership and maintenance responsibilities must be explicit

**Derived from principles (IDs)**
- `BSA-04` — Align architecture to how the organization operates
- `SRO-03` — Make operability a first-class concern
- `SRO-04` — Prefer automation over manual intervention

---

## 4) Architecture (high-level design)

**Core components**
- **Initiative record**: charter, scope, data classes, criticality, and delivery cadence—feeds applicability analysis (`GOV-01`).
- **Standards catalog & applicability engine**: versioned standards, patterns, and mapping rules by initiative type (`GOV-05`).
- **Evaluation workflow**: architecture review, security review, and domain checks produce PASS / COND / FAIL per standard (`GOV-01`, `GOV-04`).
- **Waiver / permit service**: time-bound exceptions with compensating controls, approvers, and renewal (`GOV-03`, `GOV-11`, `GOV-02`).
- **Evidence repository**: immutable or versioned store (ticket links, scans, configs, test reports) with retention aligned to policy (`GOV-04`).
- **Compliance dashboard**: aggregates assertions, waivers, and evidence coverage for portfolios (`GOV-06`).

**Mermaid (governance workflow — portfolio view)**

```mermaid
flowchart LR
  subgraph Init["Initiative"]
    IR["Initiative record\n(scope, class, tier)"]
  end

  subgraph Eval["Standards evaluation"]
    AC["Standards catalog\n(GOV-05)"]
    APP[Applicability rules]
    CHK[Checkpoints & reviews]
    AC --> APP
    IR --> APP
    APP --> CHK
  end

  subgraph Exc["Waiver / permit"]
    W["Waiver register\n(owner, expiry, controls)"]
    CHK -->|gap| W
  end

  subgraph Cap["Evidence capture"]
    EVD[(Evidence store\nconfigs, scans, tickets)]
  end

  subgraph Dash["Compliance dashboard"]
    D[Posture by product /\nstandard / domain]
    EVD --> D
    W --> D
  end

  CHK -->|pass| EVD
  CHK -->|artifacts| EVD
```

**Mermaid (governance checkpoint flow — sequence)**

```mermaid
sequenceDiagram
  autonumber
  participant L as Delivery lead
  participant E as EA / governance
  participant R as Risk / security delegate
  participant A as Automated checks
  participant G as Governance tool / register
  participant D as Compliance dashboard

  L->>G: Register initiative + scope + tier
  G-->>E: Notify applicable standards set
  E->>G: Confirm applicability matrix (versioned)
  L->>A: Run pipeline governance gates (lint, policy, SBOM, etc.)
  A-->>G: Publish machine-readable results
  L->>E: Request architecture checkpoint
  E->>R: Pull security/risk inputs (parallel where possible)
  alt Standard not met
    R-->>E: Findings + required controls
    E->>G: Open waiver / permit workflow
    G-->>L: Conditional proceed + expiry + tasks
  else Standard met
    E->>G: Record PASS + evidence links
  end
  G-->>D: Refresh posture metrics (coverage, waivers, drift)
  Note over L,D: Audit trail: who decided, when,<br/>what evidence, what exception window
```

**Data flows**
- Initiative metadata → applicability matrix → checkpoint outcomes → evidence pointers → dashboard aggregates.
- Automation emits signed or attributable results into the same evidence channel as human reviews (`GOV-01`, `GOV-04`).

**Key decisions**
- **Decision**: Single system of record for waiver metadata and evidence links (may be federated storage but one index).
  - **Rationale**: Satisfies `GOV-03`, `GOV-11`, `GOV-04`, and `GOV-04` without scavenger hunts.
  - **Trade-offs**: Requires discipline and occasional migration from legacy spreadsheets.
- **Decision**: Time-bound waivers with mandatory renewal or re-architecture milestone (`GOV-02`).
  - **Rationale**: Prevents “permanent temporary” non-compliance.
  - **Trade-offs**: Teams must plan remediation capacity before expiry.

---

## 5) Pattern steps (how to implement)

1. **Register the initiative**
   - Capture scope, systems touched, data classes, regulatory context, and criticality (`GOV-12`, `GOV-01`).

2. **Bind standards version**
   - Pin the catalog version used for evaluation; record pattern selections (`GOV-04`, `GOV-06`).

3. **Run applicability analysis**
   - Produce a matrix: standard × applies (Y/N/NA) × rationale; route to domain reviewers (`GOV-01`).

4. **Execute checkpoints**
   - Gate at architecture-ready, build-ready, and release-ready minimum; align depth to tier (`GOV-01`).

5. **Capture evidence**
   - For each PASS or COND item, store durable links (repo tag, scan output, ticket, signed PDF) with retention class (`GOV-04`).

6. **Manage waivers**
   - For each FAIL with proceed decision: compensating controls, owner, expiry, reporting cadence (`GOV-03`, `GOV-11`, `GOV-02`).

7. **Measure and report**
   - Dashboards by portfolio; export for risk committees and audits; track drift when standards update (`GOV-06`).

8. **Improve the process**
   - Quarterly retrospective on cycle time, false positives, and tooling gaps; update guidance (`GOV-09`, `GOV-05`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Published roles: who can approve waivers, who owns standards interpretation, who owns evidence retention (`GOV-12`).
- Versioned standards catalog accessible to delivery teams (`GOV-05`).
- Initiative-to-evidence traceability fields in the governance tool (`GOV-04`).
- Waiver register with expiry and escalation path (`GOV-03`, `GOV-11`, `GOV-02`).

**Recommended**
- Automated policy checks in CI/CD for infrastructure and application baselines (`GOV-01`).
- API or export from governance tool to GRC or audit workspaces (`GOV-06`).
- Playbooks for common initiative types (SaaS, data platform, customer-facing app) (`GOV-09`).

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- Initiative id, owner, tier, and linked systems or products.
- Standards catalog version id and applicability matrix snapshot id (`GOV-05`, `GOV-01`).
- Checkpoint outcomes per material standard (PASS / COND / FAIL) with timestamps (`GOV-01`).
- Evidence links per outcome; retention class where regulated (`GOV-04`).
- Waiver ids with approvers, compensating controls, and expiry (`GOV-03`, `GOV-11`).
- Dashboard export or screenshot id for reporting cycle (`GOV-06`).

**Verification rules (suggested)**
- Presence: every in-scope standard has outcome or explicit NA with approver.
- Conditional: any FAIL in production path requires waiver or remediation ticket linkage (`GOV-02`).
- Integrity: evidence links resolve and point to immutable artifacts (commit SHA, published scan).

**Evidence**
- Architecture decision record or review minutes.
- Pipeline policy evaluation logs.
- Waiver PDF or workflow completion record.

---

## 8) Team implementation template (copy/paste)

Use this template to capture implementation-specific metadata and connect each applicable standard to proof.

```yaml
pattern_application:
  pattern_id: PAT-012
  implementation_name: "<initiative or product name>"
  change_reference: "<ticket/epic/cr-id>"
  implementation_owner_org_id: "<ORG-ID>"
  implementation_owner_contact: "<team alias>"

  initiative:
    initiative_id: "<required>"
    criticality_tier: "<low|medium|high|critical>"
    regulatory_context: ["<none|HIPAA|PCI|...>"]
    linked_system_ids:
      - "<required when applicable>"

  standards_binding:
    catalog_version_id: "<GOV-05>"
    applicability_matrix_snapshot_id: "<GOV-01>"

  checkpoints:
    - name: "architecture_ready"
      date: "<ISO date>"
      participants: ["<roles>"]
    - name: "release_ready"
      date: "<ISO date>"
      participants: ["<roles>"]

  evidence:
    store_location: "<url or system id>"
    artifacts:
      - artifact_id: "<id>"
        standard_ids: ["<list>"]
        retention_class: "<operational|regulated|...>"
        immutable_ref: "<commit/tag/scan id>"

  waivers:
    - waiver_id: "<id or null>"
      standards_affected: ["<list>"]
      expiry_date: "<ISO date>"
      compensating_controls: ["<list>"]
      approvers: ["<ids>"]

  reporting:
    last_dashboard_export_id: "<GOV-06>"
    last_cadence_measurement_date: "<GOV-06>"

  standards_assertions:
    - standard_id: "GOV-01"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Applicability matrix exists for initiative version"
      evidence_links:
        - "<matrix snapshot>"
      status: "PASS|WARN|FAIL|WAIVED"
    - standard_id: "GOV-04"
      applies: true
      required_fields_satisfied: true
      verification_rule_refs:
        - "Each PASS/COND has evidence link"
      evidence_links:
        - "<evidence index>"
      status: "PASS|WARN|FAIL|WAIVED"

  approval_and_exceptions:
    is_key_control_eligible: "<true only for low tier + narrow scope>"
    waiver_required: "<true|false>"
    waiver_reference: "<required if waiver_required=true>"
```

**Standards completion checklist**
- `GOV-12` / `GOV-09`: roles, guidance, and training paths documented for teams.
- `GOV-05` / `GOV-05`: catalog versioned and periodically reviewed.
- `GOV-01` / `GOV-01`: checkpoints and automation integrated into delivery.
- `GOV-03`, `GOV-11` / `GOV-02`: exceptions controlled and escalated.
- `GOV-04` / `GOV-04`: evidence retained with traceability.
- `GOV-06` / `GOV-06`: measurement and reporting on cadence.

---

## 9) Operational considerations

- **Cadence**: align checkpoint depth with release trains; avoid duplicate reviews by sharing outcomes across dependent teams.
- **Tooling health**: monitor broken evidence links and failed automation jobs as first-class incidents.
- **Change management**: when standards versions bump, trigger re-evaluation rules and communicate grace windows.
- **Capacity**: staff governance reviewers proportionally to portfolio criticality spikes (year-end freezes, launches).

---

## 10) Security & risk considerations

- **Access control**: restrict waiver approval paths; separate maker/checker where policy requires.
- **Integrity**: protect evidence stores from casual deletion; use WORM or legal hold where required.
- **Sensitive content**: redact customer data from evidence packs; use summaries with pointers to controlled stores.
- **Abuse cases**: detect “NA spam” or unjustified down-scoping; sample audits on random initiatives (`GOV-05`).

---

## 11) Compliance notes / exceptions

- Regulatory inquiries should map directly from control statements to evidence artifacts via the traceability index (`GOV-04`).
- Temporary non-compliance requires an approved waiver with compensating controls and dated remediation (`GOV-03`, `GOV-11`, `GOV-02`).
- If tooling cannot yet automate a standard, document manual verification steps and acceptance criteria until automation lands (`GOV-01`).

---

## 12) Reference implementation (optional)

- TBD (sample initiative registration YAML + sample applicability matrix export + dashboard mock for executive demo)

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
| Release Owner | EA / Architecture Governance |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Architecture Governance |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
