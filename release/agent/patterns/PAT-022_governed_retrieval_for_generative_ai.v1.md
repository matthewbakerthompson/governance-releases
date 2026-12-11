# PAT-022 — Governed Retrieval for Generative AI (v1)
This pattern is a **reference implementation approach** for grounding generative AI in governed enterprise content: retrieval only from authoritative, classified sources, filtered by the user's entitlements, with citations, and with deletion that reaches the index.

---

## Pattern metadata

- **Pattern ID**: `PAT-022`
- **Name**: Governed Retrieval for Generative AI
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Data Governance / AI Platform
- **Primary domain**: Artificial Intelligence & Machine Learning
- **TOGAF domain**: Data Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Retrieval corpora are built by copying documents into a vector store. Classification and entitlements are lost on the way, the assistant shows users content they may not see, answers cite nothing, and personal data deleted at the source lives on in the embeddings.

**Outcome**
- Retrieval draws only on registered, authoritative sources with propagated classification.
- Results are filtered by the requesting user's entitlements before they reach the model.
- Answers carry citations and a groundedness score.
- Deletion at a source removes the corresponding chunks and embeddings within the defined period.

---

## 2) When to use / when not to use

**Use this pattern when**
- A generative AI use case answers from enterprise documents or data.

**Do not use this pattern when**
- The use case answers only from public information with no enterprise content.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `AI-03` — Data used by AI must have documented provenance, rights, and classification
- `AI-06` — Generative outputs must be grounded and hallucination risk controlled
- `AI-08` — Regulated and sensitive data must be protected across the AI lifecycle
- `DATA-13` — Deletion of personal data must reach every copy, including derived stores

**Derived from principles (IDs)**
- `AIP-02` — Ground AI in governed enterprise data
- `DEA-02` — Ensure data is understandable, discoverable, and traceable
- `DEA-03` — Align data design with sensitivity and risk
- `DEA-04` — Design for responsible data use over time

**External references (non-normative)**
- NIST AI 600-1 Generative AI Profile
- OWASP Top 10 for LLM Applications (2025): LLM02, LLM08, LLM09

---

## 4) Architecture (high-level design)

**Mermaid (Governed retrieval — classified sources, entitlement filter, deletion to the index)**

```mermaid
flowchart LR
  S[("Registered sources: owner, classification, permitted use")] --> N["Ingestion: chunk, embed, tag source, classification, entitlements"]
  N --> X[("Vector and search index")]
  U["User request"] --> Q["Retrieval service"]
  Q -->|filter by entitlements before ranking| X
  Q --> A["Answer assembly with citations"]
  A --> G["AI gateway: groundedness score"]
  D["Source deletion or retention event"] --> E["Deletion propagation"]
  E --> X
```

- **Source registry**: each corpus source is a catalog data asset with owner, classification and permitted use (`DATA-02`, `DATA-03`).
- **Ingestion**: chunks and embeds content with source id, version, classification and access-control metadata on every chunk.
- **Retrieval service**: filters by the caller's entitlements and classification before ranking; never returns a chunk the user could not open at the source.
- **Answer assembly**: cites sources; the gateway scores groundedness (`PAT-020`).
- **Deletion propagation**: source deletions and retention events remove chunks and embeddings and are logged as evidence (`DATA-13`).

---

## 5) Pattern steps (how to implement)

1. **Register sources** with classification and permitted use; exclude sources without them.
2. **Ingest with metadata**: every chunk carries source, version, classification and entitlements.
3. **Filter before ranking** by the caller's entitlements.
4. **Cite and score** every answer; route low-groundedness answers to review where accuracy is material.
5. **Propagate deletion** and re-ingest on source change; evidence both.
6. **Minimize** personal and card data before ingestion (masking or tokenization, `PAT-019`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- Only registered, classified sources
- Entitlement filtering before retrieval results reach the model
- Citations on answers
- Deletion propagation to chunks and embeddings

**Recommended**
- Separate indexes per classification level
- Periodic entitlement-drift checks between the index and the source

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `ai_use_cases.data_sources`, `ai_data_uses.classification`, `ai_data_uses.rights_basis`, `ai_use_cases.grounding_method`
- `data_assets.*` for each source and for the index, with lineage between them

**Evidence**
- Source registry entries
- A retrieval test showing a restricted document is not returned to an unentitled user
- Deletion log showing a source deletion reaching the index

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Monitor ingestion lag, index freshness, groundedness and citation coverage.

---

## 9) Security & risk considerations

- Threats: sensitive information disclosure, vector and embedding weaknesses, misinformation; mitigated by entitlement filtering, minimization and grounding.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- Regulated data in non-production indexes requires masked or synthetic content (`SEC-11`).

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
| Release Owner | EA / Data Governance / AI Platform |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Data Governance / AI Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
