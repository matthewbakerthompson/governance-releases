---
principle_id: AIP-02
title: "Ground AI in governed enterprise data"
domain: "AI Accountability & Trust"
status: Draft
version: v0.1
owner: EA
---
# AIP-02 - Ground AI in governed enterprise data
| Field | Value |
|---|---|
| **Domain** | AI Accountability & Trust |
| **Status** | Draft |
| **Version** | v0.1 |
| **Owner** | Enterprise Architecture |

---

## 1. Principle Statement

AI systems draw on authoritative, governed enterprise data rather than on what a model happens to recall.

## 2. Domain Context

AI systems are probabilistic. They must be owned, grounded in governed data, evaluated, safe, explainable and economical, and legible to the enterprise's existing model-risk and compliance functions.

## 3. Rationale

Grounding in governed sources makes answers traceable and current, keeps classification and entitlements in force, and is cheaper and more controllable than fine-tuning.

## 4. Implications

Prefer retrieval and tools over recall, and retrieval over fine-tuning; use authoritative sources (DATA-03) with propagated classification, never scraped or uncontrolled context.

## 5. Related Standards

- AI-03 — Data used by AI must have documented provenance, rights, and classification
- AI-06 — Generative outputs must be grounded and hallucination risk controlled

## 6. Related Patterns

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
| Release Owner | EA |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
