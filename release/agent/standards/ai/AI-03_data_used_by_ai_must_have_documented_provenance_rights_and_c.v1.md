---
standard_id: AI-03
title: "Data used by AI must have documented provenance, rights, and classification"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Data Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Draft
version: v0.1
owner: DG
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-02, DEA-02, DEA-03, DEA-04]
related_standards: [DATA-02, DATA-03, DATA-07, DATA-10, SEC-06, SEC-11, AI-08]
reference_ids: [DMBOK2-DG, GLBA-SAFEGUARDS, EUAIACT-ART10, BCBS239-P3]
required_fields: [ai_use_cases.data_sources, ai_data_uses.classification, ai_data_uses.rights_basis]
evidence_types: [ReferenceId, Link]
verification_summary: "Each AI data use lists sources, classification, and a documented rights basis"
---
# AI-03 - Data used by AI must have documented provenance, rights, and classification
## 1. Standard Statements

- R01 (must): All data used by an AI system (for training, fine-tuning, retrieval, prompts or evaluation) must have identified authoritative sources (DATA-03), a propagated classification (DATA-02) and a documented rights or permitted-use basis.
- R02 (must): Regulated or sensitive data must not enter training sets, prompts or retrieval corpora without controls appropriate to its classification.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. AI is only as trustworthy as the data it is grounded in. This standard connects the AI domain to the data domain: provenance (DATA-03, DATA-04, DATA-10), classification and handling (DATA-02, DATA-07), and responsible use over time.

Teams encounter this standard when data is selected for training, fine-tuning, retrieval, prompting or evaluation.

This standard exists to operationalize the following architectural principles:

- AIP-02 — Ground AI in governed enterprise data
- DEA-02 — Ensure data is understandable, discoverable, and traceable
- DEA-03 — Align data design with sensitivity and risk
- DEA-04 — Design for responsible data use over time

Teams can accelerate compliance by adopting approved patterns:

- PAT-022 — Governed Retrieval for Generative AI

### 2.2 Practical Examples

**Compliant Example:** A retrieval assistant draws only on a governed knowledge product with propagated classification and entitlement filtering, so a user sees only what they are permitted to see. The data-use record lists sources, classification and the permitted-use basis.

**Non-Compliant Example:** A team builds a retrieval corpus by copying an internal share of mixed-classification documents, including customer PII, with no entitlement filtering. The assistant surfaces PII to unauthorized users: a leakage incident and a DATA-07 and SEC-06 violation.

## 3. Applicability

Applies to every AI use case that consumes data, which is all of them, whenever data is selected for training, fine-tuning, retrieval, prompting or evaluation.

### 3.1 Exceptions and Considerations

Exceptions via ARB waiver with residual-risk assessment. Regulated-data use in non-production requires masked or synthetic data per SEC-11.

## 4. Verification & Evidence

Each AI data use lists sources, classification, and a documented rights basis

### Required metadata fields

- `ai_use_cases.data_sources`
- `ai_data_uses.classification`
- `ai_data_uses.rights_basis`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **DMBOK2-DG** (DAMA) -- Ch. 3 — Data Governance -- Defines data governance activities including data ownership, stewardship, policies, and standards; the authoritative guide for establishing data accountability.
- **GLBA-SAFEGUARDS** (US) -- Standards for Safeguarding Customer Information (16 CFR Part 314) -- Requires an information security program that protects customer nonpublic personal information.
- **EUAIACT-ART10** (EU) -- Article 10 (Data and data governance) -- Data governance and quality requirements for the training, validation and testing data of high-risk AI systems.
- **BCBS239-P3** (BCBS) -- Principle 3 (Accuracy and integrity) -- Risk data must be accurate and reliable, aggregated largely automatically to minimize errors.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-02** | AI Accountability & Trust | Ground AI in governed enterprise data |
| **DEA-02** | Data as an Enterprise Asset | Ensure data is understandable, discoverable, and traceable |
| **DEA-03** | Data as an Enterprise Asset | Align data design with sensitivity and risk |
| **DEA-04** | Data as an Enterprise Asset | Design for responsible data use over time |

#### 5.2.2 Related Standard

- DATA-02 — Data must be classified and handled appropriately
- DATA-03 — Authoritative sources of data must be identified
- DATA-07 — Data access must be controlled and appropriate
- DATA-10 — Data lineage and traceability must be supported where required
- SEC-06 — Data leakage prevention controls must exist for regulated flows
- SEC-11 — Regulated data should not be used in non-production without controls
- AI-08 — Regulated and sensitive data must be protected across the AI lifecycle

#### 5.2.3 Satisfied by Patterns

- PAT-022 — Governed Retrieval for Generative AI

---

> Classification Notice: This document is intended for internal governance, architecture, and operational stakeholders. Distribution should follow approved enterprise information handling controls.

## Version Control Record

| Field | Value |
|---|---|
| Document Version | v0.1 |
| Change Type | Not set |
| Supersedes | None |
| Effective Date | Not yet effective |
| Next Review Date | Not set |
| Release Owner | DG |

## Approval Record

| Field | Value |
|---|---|
| Circulated To | Not circulated yet |
| Review Window | Not set |
| Approval Status | Draft |
| Approval Date | Not approved yet |
| Approved By | Not approved yet |
| Approval Reference | None yet |
| Evidence Link | None yet |

## Change History

| Version | Effective Date | Change Type | Summary of Change | Author/Owner |
| --- | --- | --- | --- | --- |
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | DG |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
