# PAT-018 — Contact Center Integration Through the Servicing Gateway (v1)
This pattern is a **reference implementation approach** for connecting voice self-service and the agent desktop to customer and account data through the same gateway and authentication policy the digital channels use, carrying context across a transfer, and writing contact outcomes back as events the servicing systems consume.

---

## Pattern metadata

- **Pattern ID**: `PAT-018`  
- **Name**: Contact Center Integration Through the Servicing Gateway  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Customer Servicing / InfoSec  
- **Primary domain**: Integration & Interface  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- The contact center platform, the voice menu in front of it and the dialer behind it were bought separately and wired directly to whatever held the data: the ledger over a terminal emulator, the CRM over a vendor connector, the collections platform over a nightly file. A caller verifies in the voice menu and again with the agent. A complaint said on a call reaches the regulatory register when an agent remembers to re-key it. Contact limits are enforced by a spreadsheet.

**Outcome**
- Voice self-service, agent desktop and outbound contact:
  - Reach customer and account data through the **servicing gateway**, under the **same authentication policy** as the digital channels
  - Carry **verified identity and context** across a transfer, so the customer is verified once
  - Write **contact outcomes back as events** — complaints, promises to pay, disputes raised, contact attempts — that the servicing, collections and compliance systems consume
  - Enforce **contact limits** from a count the platform holds, not a person remembers

---

## 2) When to use / when not to use

**Use this pattern when**
- A contact center, voice self-service or dialer reaches customer or account data.
- Outcomes from a contact have regulatory consequences (complaints, collections contact limits, disputes).
- More than one channel verifies the same customer.

**Do not use this pattern when**
- The contact center is outsourced and works inside its own desktop on data exported to it; that is a vendor file exchange (`PAT-003`) and a vendor onboarding (`PAT-006`), and calling it this pattern hides where the data went.
- The flow is an outbound marketing campaign with no servicing component, which is a marketing channel governed by the marketing platform's rules.

**Applicability rules (lightweight)**
- If a `systems.*` record of contact-center, IVR or dialer type has an interface to a system holding customer or account data, this pattern applies.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `INT-01` — Interfaces must be inventoried and owned
- `INT-02` — Interfaces must declare protocol frequency and direction
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-04` — Interfaces must protect data in transit
- `INT-05` — Interfaces must be designed for safe failure modes
- `INT-06` — Integrations must be observable
- `INT-08` — Interfaces must have an explicit contract appropriate to protocol
- `INT-09` — Interfaces must minimize data exposure
- `SEC-01` — Identity and authentication must be defined for access paths
- `SEC-02` — Least privilege must be enforced for privileged access
- `SEC-06` — Data leakage prevention controls must exist for regulated flows
- `SEC-07` — Security logging and audit trails must support investigation for critical assets
- `DATA-02` — Data must be classified and handled appropriately
- `DATA-07` — Data access must be controlled and appropriate
- `DATA-08` — Data retention and disposal must be managed
- `APP-06` — Application dependencies must be explicit
- `APP-08` — Application logging must support operations and risk management
- `OPS-01` — Critical systems must have service tiering and operational ownership
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-07` — Critical systems should define SLOs and escalation expectations
- `VEND-01` — External services must be identified and owned
- `VEND-02` — Supplier agreements must include security requirements
- `VEND-08` — Supplier service levels and support expectations should be defined for critical dependencies

**Derived from principles (IDs)**
- `BSA-04` — Align architecture to how the organization operates
- `SRC-02` — Reuse before building new capabilities
- `SRC-03` — Favor consistent approaches across the enterprise
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRO-03` — Make operability a first-class concern

**Where derived (references)**
- Complaint handling and regulatory routing expectations; debt collection contact frequency limits; call recording retention and payment card data handling in recordings (PCI DSS).

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: contact-center, IVR or dialer reaching customer or account data.
- `required_fields`: `interfaces.*` records channel → gateway, gateway → servicing systems, channel → servicing systems (outcome events), with `auth_method`, `data_classification`, `integration_style`; the contact-center and IVR systems with owner, tier and vendor relationship.
- `verification_rules`: no contact-center interface reaches the ledger or CRM except through the gateway; the authentication policy applied is the servicing policy; outcome events exist for complaints and contact attempts; call recordings have a retention and a payment-data redaction control.
- `evidence_requirements`: gateway access logs; outcome event contract; recording retention configuration; contact-limit report from the platform's own count.
- `waiver_policy` trigger: a direct connection from the contact center to a system of record.

---

## 4) Architecture (high-level design)

**Core components**
- **Voice self-service (IVR / conversational)**: verifies the caller against the servicing authentication policy; handles balance, payment, activation; transfers with context.
- **Contact center platform**: routing, agent desktop, recording.
- **Outbound contact (dialer)**: campaign execution from lists the collections platform builds with limits already applied.
- **Servicing gateway**: the API tier the digital channels use; authenticates, authorizes, throttles, logs.
- **Servicing systems**: CRM (cases, complaints), card servicing API (accounts), collections platform (promises, attempts).
- **Outcome events**: complaints, promises to pay, dispute intake, contact attempts, consumed by servicing, collections and compliance.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  Caller((Customer)) --> IVR[Voice Self-Service]
  IVR -->|transfer + context| CC[Contact Center Platform]
  Agent((Agent)) --> CC
  IVR -->|verified calls| GW[Servicing Gateway]
  CC -->|screen pop, actions| GW
  GW --> CRM[CRM]
  GW --> CardAPI[Card Servicing API]
  GW --> Coll[Collections Platform]
  Coll -->|campaign lists| Dialer[Outbound Contact]
  Dialer -->|outcomes| Coll
  CC -->|outcome events| Bus[(Event Bus)]
  Bus --> CRM
  Bus --> Coll
  Bus --> Compliance[Complaint Register]
```

**Mermaid (one call)**

```mermaid
sequenceDiagram
  autonumber
  participant Cu as Customer
  participant I as Voice Self-Service
  participant G as Servicing Gateway
  participant C as Contact Center
  participant R as CRM
  participant B as Event Bus

  Cu->>I: Call
  I->>G: Verify (servicing policy)
  G-->>I: Verified identity
  I->>G: Balance / payment
  Cu->>I: Request an agent
  I->>C: Transfer (identity, intent, context)
  C->>G: Screen pop (account, cases)
  G->>R: Read customer and cases
  R-->>C: Context
  C->>B: Outcome event (complaint raised)
  B->>R: Case created
  B->>Compliance: Complaint registered
```

**Data flows**
- Voice and desktop → gateway → servicing systems (reads and actions, synchronous).
- Collections platform → dialer (lists, batch); dialer → collections (outcomes, events).
- Contact center → event bus → CRM, collections, complaint register (outcomes, asynchronous).

**Key decisions**
- **Decision**: Every contact channel reaches data through the servicing gateway.
  - **Rationale**: One authentication policy, one audit log, one place to throttle.
  - **Trade-offs**: Gateway latency is audible on a call; the gateway inherits a latency SLO.
- **Decision**: Verify once; carry identity and context across transfer.
  - **Rationale**: Re-verification is cost and friction with no control value.
  - **Trade-offs**: Requires a session the telephony and servicing systems both understand.
- **Decision**: Outcomes are events the platform emits, not fields an agent re-keys.
  - **Rationale**: A complaint reaches the register because the platform said so.
  - **Trade-offs**: Outcome classification by agents under time pressure sets the register's quality; training and review follow.

---

## 5) Pattern steps (how to implement)

1. **Inventory contact paths** — every voice, desktop and dialer connection to data; the authentication each uses.
2. **Move reads and actions behind the gateway** — register `interfaces.*` channel → gateway; retire direct connections.
3. **Apply the servicing authentication policy** in the voice menu; carry verified identity in the transfer context.
4. **Define outcome events** — complaint, promise to pay, dispute intake, contact attempt, with the fields the register and the contact-limit control need.
5. **Wire consumers** — CRM, collections platform, complaint register subscribe.
6. **Enforce contact limits** from the platform's own count; the list builder reads it before the list is built.
7. **Govern recordings** — retention, payment-data redaction or pause, access control.
8. **Instrument** — screen-pop latency, verification pass rate, outcome event volume by type, contact-limit breaches prevented.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- All contact-channel data access through the servicing gateway
- Servicing authentication policy in voice self-service
- Outcome event contract with complaint and contact-attempt types
- Recording retention and payment-data redaction
- Audit logging at the gateway for agent actions

**Recommended**
- Transfer context standard across telephony and desktop
- Agent desktop least-privilege roles mapped to servicing roles
- Real-time contact-limit check at dial time as well as at list build

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.*` for IVR → gateway, contact center → gateway, collections → dialer, dialer → collections, contact center → event consumers
- `systems.*` for IVR, contact center and dialer with owner, tier and vendor relationship
- `auth_method` and `data_classification` on every interface

**Verification rules (suggested)**
- Presence: no interface from a contact-center system to a system of record bypasses the gateway.
- Cross-entity: the complaint register consumes a contact-center outcome event.
- Conditional: if recordings exist, a retention control is recorded against the contact center system.

**Evidence**
- Gateway audit logs; outcome event schema and consumer list; recording retention configuration; contact-limit report.

---

## 8) Operational considerations

- **Monitoring & alerting**: screen-pop latency, gateway errors on agent actions, outcome event lag, verification failures.
- **Logging**: agent actions at the gateway with agent identity and customer reference; no card numbers in logs or transcripts.
- **Runbooks**: gateway degradation (agent fallback procedure), telephony outage, event bus backlog (complaint register lag).
- **SLOs**: screen pop under the audible threshold; outcome events delivered within the register's intake window.
- **DR/backup**: contact center continuity through the vendor's posture; gateway and servicing systems per their tiers.

---

## 9) Security & risk considerations

- **Authentication / authorization**: servicing policy for customers; workforce identity (`PAT-007`) for agents; least-privilege desktop roles.
- **Data classification**: transcripts and recordings are Restricted when they may contain card data; redact or pause recording for payment capture.
- **Encryption**: in transit for all gateway traffic and telephony signaling; recordings encrypted at rest.
- **Threats and mitigations**:
  - Agent over-privilege → role mapping + gateway audit
  - Card data in recordings → pause/redaction + PCI scope control
  - Complaint not registered → platform-emitted events + lag monitoring

---

## 10) Compliance notes / exceptions

- A direct connection from a contact-center system to a system of record is an exception with a migration date.
- Outsourced contact centers follow vendor onboarding (`PAT-006`) and are recorded as such.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `contact-center-integration` (`27_PATTERNS/communications.yaml`), made of the `contact-channel` block; applied by the IVR, contact center and dialer interfaces in the reference model and by the collections workspace product.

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
| Release Owner | EA / Customer Servicing / InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Customer Servicing / InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
