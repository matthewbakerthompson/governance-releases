# PAT-015 — Payment Capture, Posting and Returns (v1)
This pattern is a **reference implementation approach** for taking payments from every channel a customer can pay through, posting each one to the account ledger once and in order on the day it arrives, handling returns and reversals against the original instruction, and proving to the general ledger that the two agree.

---

## Pattern metadata

- **Pattern ID**: `PAT-015`  
- **Name**: Payment Capture, Posting and Returns  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / Payments Operations / Finance  
- **Primary domain**: Application Architecture  
- **TOGAF domain**: Application Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- A payment can arrive as an app transaction, a debit at a terminal, a check at a lockbox, a bank transfer or a wallet push. Each channel was built when it was needed, each posts to the ledger in its own way, and when the daily reconciliation does not balance nobody can say which channel's instruction was posted twice or not at all. Returns arrive days later through a different path and are matched by hand.

**Outcome**
- One capture service that:
  - Receives every channel's instructions and assigns each a **sequence** and an identity
  - **Stores** every instruction until the ledger acknowledges it
  - **Posts** in order, once, with the ledger treating a repeated instruction as the same instruction
  - Applies **returns and reversals** to the instruction they refer to
  - Reports **settlement totals** to the general ledger from the same store the postings came from, so reconciliation compares two reports of one fact

---

## 2) When to use / when not to use

**Use this pattern when**
- More than one channel delivers payments to the same account ledger.
- Posting timeliness is a regulated or contractual obligation.
- Returns and reversals have to be matched to original instructions.

**Do not use this pattern when**
- The flow is card transactions arriving through the authorization switch and the clearing files; those have their own posting path, and conflating the two loses the distinction reconciliation depends on.
- The movement is an internal transfer between the organization's own accounts, which is a journal entry governed by the general ledger's rules.
- There is a single channel with a single posting path and no return flow; the pattern's cost is the sequencing store, and a single channel does not need one.

**Applicability rules (lightweight)**
- If two or more `interfaces.*` records post payment instructions to the same ledger system, this pattern applies.
- If a work package adds a payment channel, it integrates with the capture service, not the ledger.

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
- `INT-10` — Critical interfaces should define throughput and protection expectations
- `INT-11` — Interfaces should support safe retry and idempotency where appropriate
- `APP-03` — Application responsibilities must be clearly separated
- `APP-06` — Application dependencies must be explicit
- `APP-07` — Applications must handle errors and failures predictably
- `DATA-01` — Data ownership and stewardship must be defined
- `DATA-03` — Authoritative sources of data must be identified
- `DATA-04` — Data movement must be intentional and documented
- `DATA-05` — Data duplication must be minimized and understood
- `DATA-10` — Data lineage and traceability must be supported where required
- `OPS-01` — Critical systems must have service tiering and operational ownership
- `OPS-02` — Critical systems must have monitoring alerting and log retention
- `OPS-04` — Critical systems must meet recovery expectations
- `OPS-07` — Critical systems should define SLOs and escalation expectations
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `PLAT-05` — Backup and restore must be implemented for critical tiers
- `SEC-01` — Identity and authentication must be defined for access paths
- `SEC-06` — Data leakage prevention controls must exist for regulated flows

**Derived from principles (IDs)**
- `BSA-03` — Make trade-offs explicit
- `SRC-02` — Reuse before building new capabilities
- `SRD-03` — Make risk explicit and understandable
- `DEA-01` — Treat data as a shared enterprise asset
- `SRO-02` — Expect failure and design for recovery
- `SRO-03` — Make operability a first-class concern
- `SRO-04` — Prefer automation over manual intervention

**Where derived (references)**
- Payment posting timeliness obligations under consumer credit regulation (prompt crediting of payments); NACHA operating rules for ACH returns; scheme rules for debit and wallet pushes.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: two or more payment channels posting to one ledger.
- `required_fields`: `interfaces.*` records channel → capture and capture → ledger and capture → general ledger with `protocol`, `frequency`, `direction`, `auth_method`, `data_classification`; the payment instruction data asset with its owner and retention; `systems.service_tier` on the capture service.
- `verification_rules`: every channel interface targets the capture service, not the ledger; idempotency key present on the posting contract; settlement totals and postings originate from one store; return instructions reference an original.
- `evidence_requirements`: daily reconciliation result; posting timeliness report; return match rate.
- `waiver_policy` trigger: a channel posting directly to the ledger.

---

## 4) Architecture (high-level design)

**Core components**
- **Channel systems**: mobile app, terminal acquirer, lockbox processor, bank-transfer gateway, wallet provider.
- **Capture gateway**: receives instructions over API (channels that call) and file transfer (channels that send batches).
- **Sequencing queue**: makes every channel one ordered stream.
- **Instruction store**: the system of record for payment instructions, their state and their outcome.
- **Account ledger**: posts instructions; idempotent on the instruction identity.
- **General ledger**: receives settlement totals by channel.
- **Reconciliation**: compares ledger postings, settlement totals and channel settlement reports.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  App[Mobile / Web Payment] -->|API| GW[Capture Gateway]
  Term[Terminal Acquirer] -->|API| GW
  Lockbox[Lockbox Processor] -->|file| GW
  Bank[Bank Transfer] -->|file| GW
  Wallet[Wallet Provider] -->|API| GW
  GW --> Q[Sequencing Queue]
  Q --> Store[(Instruction Store)]
  Store -->|post, idempotent| Ledger[(Account Ledger)]
  Store -->|settlement totals| GL[(General Ledger)]
  Ledger --> Recon[Reconciliation]
  GL --> Recon
  Bank -->|returns| GW
  Lockbox -->|returned items| GW
```

**Mermaid (one instruction, and its return)**

```mermaid
sequenceDiagram
  autonumber
  participant Ch as Channel
  participant G as Capture Gateway
  participant S as Instruction Store
  participant L as Account Ledger
  participant GL as General Ledger

  Ch->>G: Payment instruction (channel ref)
  G->>S: Store with sequence + instruction_id
  S->>L: Post (instruction_id)
  L-->>S: Posted (or already posted: same instruction_id)
  S-->>Ch: Acknowledged
  Note over S,GL: End of day
  S->>GL: Settlement totals by channel
  Ch->>G: Return (references channel ref)
  G->>S: Resolve to instruction_id
  S->>L: Reverse (instruction_id)
  L-->>S: Reversed
```

**Data flows**
- Channels → capture gateway → queue → instruction store → ledger (posting).
- Instruction store → general ledger (settlement totals).
- Channels → capture gateway → instruction store → ledger (returns, by reference).

**Key decisions**
- **Decision**: One capture service in front of the ledger; channels never post directly.
  - **Rationale**: Sequencing, idempotency and returns need one owner of the instruction.
  - **Trade-offs**: A new system of record with Tier 1 obligations.
- **Decision**: The ledger's posting contract is idempotent on the instruction identity.
  - **Rationale**: Retries are safe; duplicates become impossible rather than detected later.
  - **Trade-offs**: The ledger must keep instruction identities for the retry window.
- **Decision**: Settlement totals come from the instruction store, not from the channels.
  - **Rationale**: Reconciliation compares two reports of one fact, not two systems' opinions.
  - **Trade-offs**: Channel settlement reports become a third, independent check rather than the source.

---

## 5) Pattern steps (how to implement)

1. **Inventory the channels** — every path a payment can arrive by, its protocol, its return path, its settlement report.
2. **Stand up the capture service** — gateway (API + file), queue, instruction store; tier it with the ledger.
3. **Define the instruction contract** — identity, sequence, channel reference, amount, account, state machine (received, posted, returned, reversed).
4. **Make posting idempotent** — the ledger treats a repeated identity as the same instruction.
5. **Move the channels** — one at a time, behind the capture service; retire direct postings.
6. **Wire returns** — resolve channel references to instruction identities; reverse by reference.
7. **Feed the general ledger** — settlement totals from the store, daily, by channel.
8. **Reconcile** — postings vs totals vs channel settlement reports; findings with dispositions.
9. **Instrument** — posting latency, backlog by channel, return match rate, reconciliation differences.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Idempotent posting contract
- Instruction store encrypted at rest, backed up, retained per schedule
- mTLS or equivalent on channel → gateway and gateway → ledger
- Daily settlement totals to the general ledger
- Daily reconciliation with findings

**Recommended**
- Ordering per account rather than global, to let fast channels proceed
- Replay from the instruction store after a ledger outage
- Return-path monitoring (returns expected vs received, by channel)

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `interfaces.*` for each channel → capture, capture → ledger, capture → general ledger
- `data_assets.data_asset_id` for payment instructions, with `source_of_truth` = capture service
- `systems.service_tier` on the capture service

**Verification rules (suggested)**
- Presence: no channel interface targets the ledger directly.
- Cross-entity: payment instruction asset is mastered by the capture service and read by the ledger.
- Conditional: if a channel has a return path, a return interface exists.

**Evidence**
- Reconciliation reports; posting timeliness metrics; return match rate; architecture decision for the idempotency contract.

---

## 8) Operational considerations

- **Monitoring & alerting**: posting backlog by channel, posting latency against the obligation, reconciliation differences, return backlog.
- **Logging**: instruction state transitions with instruction identity; no account numbers in free-text logs.
- **Runbooks**: ledger outage (queue and replay), channel file late, reconciliation break, duplicate channel reference.
- **SLOs**: posted same business day for instructions received before cut-off.
- **DR/backup**: instruction store recoverable within the posting obligation; replay is the recovery.

---

## 9) Security & risk considerations

- **Authentication / authorization**: workload identity per channel; the ledger accepts postings only from the capture service.
- **Data classification**: payment instructions carry account identifiers and are regulated personal and financial data.
- **Encryption**: in transit and at rest; file landing zones purged after processing.
- **Threats and mitigations**:
  - Duplicate posting → idempotent identity
  - Lost instruction → store before post, acknowledge after
  - Fabricated return → returns resolved only against existing instructions

---

## 10) Compliance notes / exceptions

- A channel posting directly to the ledger is an exception with a dated migration plan.
- A reconciliation difference unresolved past the close requires finance sign-off recorded against the control.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `payment-capture-and-posting` (`27_PATTERNS/payments.yaml`), made of the `payment-capture` and `transactional-store` blocks; applied by the payment-gateway-to-ledger and payment-gateway-to-general-ledger interfaces in the reference model.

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
| Release Owner | EA / Payments Operations / Finance |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Payments Operations / Finance |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
