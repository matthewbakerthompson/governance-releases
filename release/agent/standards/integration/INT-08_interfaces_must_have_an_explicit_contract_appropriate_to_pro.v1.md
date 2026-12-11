---
standard_id: INT-08
title: "Interfaces must have an explicit contract appropriate to protocol"
domain: "Integration & Interface"
togaf_domain: "Application Architecture"
phase: "Phase 1"
is_key_control: false
severity: MEDIUM
status: Active
version: v1.0
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [DEA-02, SRC-03]
related_standards: [DATA-06, DATA-10, INT-02, INT-07, APP-06]
reference_ids: [ISO11179-31-2023, ISO42010-2022, COBIT2019-APO03, DMBOK2-DII]
required_fields: [interfaces.description, interfaces.protocol]
evidence_types: [Link]
verification_summary: "Contract/spec reference exists (OpenAPI/schema/file layout) where applicable"
---
# INT-08 - Interfaces must have an explicit contract appropriate to protocol
## 1. Standard Statements

- R01 (must): Contract (schema or format) must be documented and discoverable; format must be appropriate to the protocol.
- R02 (must): Contracts must be versioned and published to a catalog accessible to producing and consuming teams.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when new interfaces are created, existing interfaces are modified, or integration records are updated.

This standard exists to operationalize the following architectural principles:

- DEA-02 — Ensure data is understandable, discoverable, and traceable
- SRC-03 — Favor consistent approaches across the enterprise

Teams can accelerate compliance by adopting approved patterns:

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-018 — Contact Center Integration Through the Servicing Gateway

### 2.2 Practical Examples

**Compliant Example:** The Order API has an OpenAPI spec published to the API catalog. Consumers generate clients from the spec. Schema changes are versioned. A breaking change triggers a new version and deprecation notice. Integration testing uses the contract for validation.

**Non-Compliant Example:** An integration relies on undocumented JSON structure. A consumer assumes a field type; the provider changes it. Production breaks. No contract exists to validate against. Debugging requires reverse-engineering the actual payload.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: new interfaces are created; existing interfaces are modified; or integration records are updated. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

Contract/spec reference exists (OpenAPI/schema/file layout) where applicable

### Required metadata fields

- `interfaces.description`
- `interfaces.protocol`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ISO11179-31-2023** (ISO) -- ISO/IEC 11179-31:2023 -- Metadata registry concepts supporting consistent definitions and discoverability; supports DATA-06.
- **ISO42010-2022** (ISO) -- ISO/IEC/IEEE 42010:2022 -- Defines architecture description concepts (stakeholders/concerns/viewpoints) and traceability; supports ownership, separation of concerns, and documenting dependencies/decisions.
- **COBIT2019-APO03** (COBIT) -- APO03 Managed Enterprise Architecture -- Establishes and manages an enterprise architecture framework including principles, standards, models, and governance; basis for architecture compliance and pattern use.
- **DMBOK2-DII** (DAMA) -- Ch. 8 — Data Integration and Interoperability -- Defines practices for moving and consolidating data across systems; supports intentional data movement, interface contracts, and integration inventory.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |
| **SRC-03** | Simplicity, Reuse & Consistency | Favor consistent approaches across the enterprise |

#### 5.2.2 Related Standard

- DATA-06 — Data structures and definitions must be understandable
- DATA-10 — Data lineage and traceability must be supported where required
- INT-02 — Interfaces must declare protocol frequency and direction
- INT-07 — Interface changes must be versioned and communicated
- APP-06 — Application dependencies must be explicit

#### 5.2.3 Satisfied by Patterns

- PAT-001 — Standard API Integration Pattern
- PAT-002 — Event Streaming Integration Pattern
- PAT-003 — Secure Batch / File Transfer Integration Pattern
- PAT-014 — Regulatory File Furnishing and Reconciliation
- PAT-015 — Payment Capture, Posting and Returns
- PAT-016 — Customer Communications Generation and Archive
- PAT-018 — Contact Center Integration Through the Servicing Gateway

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
| Release Owner | EA |

## Approval Record

| Field | Value |
|---|---|
| Circulated To | Not circulated yet |
| Review Window | Not set |
| Approval Status | Active |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
