# PAT-019 — Tokenization and Cardholder Data Scope Reduction (v1)
This pattern is a **reference implementation approach** for exchanging a card number for a token at the edge of the estate, so that one vault is the only system that holds the number, every other system carries the token, and the cardholder-data environment shrinks from the estate to that vault.

---

## Pattern metadata

- **Pattern ID**: `PAT-019`  
- **Name**: Tokenization and Cardholder Data Scope Reduction  
- **Status**: Approved  
- **Version**: `v1.0`  
- **Owner group**: EA / InfoSec / Payments  
- **Primary domain**: Security & Risk Architecture  
- **TOGAF domain**: Technology Architecture  
- **Last reviewed**: 2026-10-14  

---

## 1) Intent (what this pattern is for)

**Problem statement**
- A card number that enters the estate tends to travel: into the ledger, the servicing API, the mobile app's cache, the collections platform, the statement archive, the data warehouse and every log in between. Every system that holds it is in cardholder-data scope, with the evidence, segmentation and assessment obligations that implies, and the scope grows with every integration.

**Outcome**
- The card number is exchanged for a token at the first system that receives it, and:
  - Only the **token vault** holds the pairing, under key management and certificate-based access
  - The **authorization switch** detokenizes on the way to the schemes and nowhere else
  - A **wallet** is provisioned with a token the device holds, never the number
  - Every other system — ledger, servicing, collections, analytics — carries the **token**
  - The cardholder-data environment is the vault, the switch and the edge, and the evidence is about those three

---

## 2) When to use / when not to use

**Use this pattern when**
- Card numbers enter the estate from customers, schemes, processors or card producers.
- More than one internal system currently stores or transmits card numbers.
- The cardholder-data assessment scope is wider than the systems that genuinely need the number.

**Do not use this pattern when**
- The data is not a card number. A tokenization service is not a general encryption or pseudonymization service; placing other customer data in it puts that data in the highest-scope component for no reduction in scope. Use the key-management pattern (`PAT-010`) for encryption and the data-governance patterns for pseudonymization.
- A system receives card numbers from a scheme or processor and can only forward them unchanged, where tokenizing in the middle adds a hop and removes nothing from scope.

**Applicability rules (lightweight)**
- If a `systems.*` record stores or transmits primary account numbers and is not the vault, the switch or the edge, this pattern applies and the system is a migration candidate.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `SEC-01` — Identity and authentication must be defined for access paths
- `SEC-03` — Secrets and credentials must be managed securely
- `SEC-06` — Data leakage prevention controls must exist for regulated flows
- `SEC-07` — Security logging and audit trails must support investigation for critical assets
- `SEC-10` — Secrets must be centrally managed and rotated for critical systems
- `SEC-12` — Cryptographic key management should include lifecycle controls
- `PLAT-04` — Sensitive data stores must use encryption at rest
- `PLAT-08` — Network boundaries and segmentation should be designed for risk
- `PLAT-10` — Cryptographic key management must be defined for sensitive assets
- `DATA-02` — Data must be classified and handled appropriately
- `DATA-05` — Data duplication must be minimized and understood
- `DATA-07` — Data access must be controlled and appropriate
- `INT-03` — Sensitive interfaces must declare classification and authentication
- `INT-04` — Interfaces must protect data in transit
- `INT-09` — Interfaces must minimize data exposure
- `INT-10` — Critical interfaces should define throughput and protection expectations
- `OPS-01` — Critical systems must have service tiering and operational ownership
- `OPS-04` — Critical systems must meet recovery expectations
- `OPS-07` — Critical systems should define SLOs and escalation expectations

**Derived from principles (IDs)**
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries
- `SRD-04` — Prefer built-in and proven security capabilities
- `DEA-03` — Align data design with sensitivity and risk
- `SRO-02` — Expect failure and design for recovery

**Where derived (references)**
- PCI DSS scope and segmentation guidance; PCI SSC tokenization guidelines; scheme token service provider rules for wallet provisioning.

**Compliance mapping (required for each listed standard)**
- `applicability_rules`: any system storing or transmitting primary account numbers outside the vault, the switch and the edge.
- `required_fields`: `systems.*` for the vault with `service_tier`, `network_zone`, owner; `interfaces.*` caller → vault with `auth_method = MutualTLS` and `data_classification = Restricted`; the card account data asset marked as tokenized, with the vault as the only holder of the number.
- `verification_rules`: the vault is the only system reading the card number asset; every interface to the vault uses certificate-based authentication; the vault's tier equals the switch's; the segmentation boundary is recorded as a network zone.
- `evidence_requirements`: scope inventory listing the vault, switch and edge only; key-management configuration; vault access audit; assessment evidence for the reduced scope.
- `waiver_policy` trigger: a system outside the three holding card numbers.

---

## 4) Architecture (high-level design)

**Core components**
- **Edge**: the first system that receives a card number (card entry, scheme message, producer file); calls the vault to tokenize.
- **Token vault**: the service that exchanges number for token and back; the store holding the pairing; the key management the store is encrypted under; the certificate authority callers present to.
- **Authorization switch**: detokenizes on the way to the schemes; the one internal caller of detokenize.
- **Wallet provisioning**: issues device tokens through the scheme's token service; the device never holds the number.
- **Everything else**: ledger, servicing, collections, analytics, archive — carries the token and is out of scope.

**Mermaid (context / dependency view)**

```mermaid
flowchart LR
  subgraph CDE[Cardholder-data environment]
    Edge[Edge: card entry / scheme / producer]
    Vault[Token Vault]
    Store[(Pairing Store)]
    KMS[(Key Management)]
    Switch[Authorization Switch]
  end
  Edge -->|tokenize, mTLS| Vault
  Vault --> Store
  Store --> KMS
  Switch -->|detokenize, mTLS| Vault
  Switch -->|number| Schemes[Card Schemes]
  Mobile[Mobile App] -->|provision, token only| Vault
  Vault -->|device token| Mobile
  Edge -->|token| Ledger[(Ledger)]
  Ledger --> Servicing[Servicing / Collections / Analytics / Archive]
  Servicing -. token only .-> Vault
```

**Mermaid (an authorization and a wallet provisioning)**

```mermaid
sequenceDiagram
  autonumber
  participant S as Authorization Switch
  participant V as Token Vault
  participant N as Card Scheme
  participant M as Mobile App
  participant L as Ledger

  Note over S,N: Authorization
  S->>V: Detokenize (token) over mTLS
  V-->>S: Number (in memory only)
  S->>N: Authorization message
  N-->>S: Response
  S->>L: Post (token)
  Note over M,V: Wallet provisioning
  M->>V: Provision wallet (token, device)
  V->>N: Request device token
  N-->>V: Device token
  V-->>M: Device token (never the number)
```

**Data flows**
- Edge → vault (number in, token out).
- Switch → vault (token in, number out, in memory only) → schemes.
- Mobile → vault → scheme token service → mobile (device token).
- Edge and switch → ledger and everything downstream (token only).

**Key decisions**
- **Decision**: One vault; one internal caller of detokenize (the switch).
  - **Rationale**: Scope is the set of systems that can obtain the number.
  - **Trade-offs**: Investigations and reports that genuinely need the number require a controlled path and an audit trail.
- **Decision**: The vault is tiered with the switch.
  - **Rationale**: It is on the path of every authorization.
  - **Trade-offs**: Availability engineering for a security component.
- **Decision**: Format-preserving tokens where downstream systems validate card number shape.
  - **Rationale**: Avoids changing every downstream schema at once.
  - **Trade-offs**: A format-preserving token can be mistaken for a number; mark the asset as tokenized and test for it.

---

## 5) Pattern steps (how to implement)

1. **Inventory the number's travel** — every system that stores, transmits or logs it; every interface carrying it.
2. **Stand up the vault** — service, pairing store, key management, certificate authority; tier with the switch; place in its own network zone.
3. **Tokenize at the edge** — card entry, scheme messages, producer files; nothing downstream of the edge sees the number.
4. **Move the switch** — detokenize on the way out only; the switch holds the number in memory, never at rest.
5. **Provision wallets through the vault** — device tokens from the scheme's token service.
6. **Re-point the estate** — ledger, servicing, collections, analytics, archive carry the token; purge historical numbers or re-tokenize them.
7. **Close the controlled path** — a defined, audited procedure for the rare legitimate need for a number.
8. **Reassess scope** — the vault, the switch and the edge; evidence about those three.

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Certificate-based mutual authentication on every vault interface
- Pairing store encrypted with keys in the key management service, lifecycle managed
- Vault tier equal to the switch's; its own network zone
- Audit of every detokenize call with caller identity
- Card account data asset marked as tokenized, with the vault as the only holder of the number

**Recommended**
- Format-preserving tokens during migration; non-format-preserving once downstream validation is retired
- Rate limits on detokenize per caller
- Regular scope re-inventory as a control

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.*` for the vault with `service_tier`, `network_zone`, owner, `data_classification_supported = Restricted`
- `interfaces.*` switch → vault, mobile → vault, edge → vault with `auth_method = MutualTLS` (or scheme-mandated equivalent) and `data_classification = Restricted`
- System → data asset relationships showing only the vault reading the card number asset

**Verification rules (suggested)**
- Presence: the vault exists, is tiered and is in a recorded network zone.
- Cross-entity: no system other than the vault, the switch and the edge reads the card number asset.
- Conditional: if a wallet channel exists, mobile → vault exists and mobile does not read the card number asset.

**Evidence**
- Scope inventory; vault access audit sample; key-management configuration; assessment evidence for the reduced scope.

---

## 8) Operational considerations

- **Monitoring & alerting**: vault latency and availability against the switch's budget, detokenize volume by caller, certificate expiry.
- **Logging**: every vault call with caller identity and outcome; never the number.
- **Runbooks**: vault degradation (switch behavior), key rotation, certificate renewal, controlled-path request.
- **SLOs**: vault availability and latency derived from the authorization budget.
- **DR/backup**: pairing store replicated and recoverable; a lost pairing store is a lost portfolio.

---

## 9) Security & risk considerations

- **Authentication / authorization**: mTLS with per-caller certificates; detokenize restricted to the switch and the controlled path.
- **Data classification**: the pairing store is the most sensitive store in the estate; the token is Restricted by policy until downstream systems are assessed.
- **Encryption**: at rest under managed keys; in transit everywhere; the switch holds the number in memory only.
- **Threats and mitigations**:
  - Vault compromise → key separation, HSM-backed keys, access audit, network isolation
  - Scope creep → scope re-inventory control, asset marked tokenized, tests that a number never leaves the edge
  - Vault unavailability → tiering, regional placement with the switch, stated switch behavior

---

## 10) Compliance notes / exceptions

- A system holding card numbers outside the vault, switch and edge is an exception with a dated migration plan and remains in assessment scope until migrated.
- The controlled path for obtaining a number requires a recorded approval per use.

---

## 11) Reference implementation

- Implemented in the architecture-as-code library as `tokenized-card-data` (`27_PATTERNS/security.yaml`), made of the `token-vault` block; applied by the authorization-switch-to-tokenization and mobile-to-tokenization interfaces in the reference model.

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
| Release Owner | EA / InfoSec / Payments |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / InfoSec / Payments |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
