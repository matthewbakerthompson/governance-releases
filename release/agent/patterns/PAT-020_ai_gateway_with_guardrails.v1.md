# PAT-020 — AI Gateway with Guardrails (v1)
This pattern is a **reference implementation approach** for routing every model call through one governed gateway that applies safety guardrails, enforces budgets, pins model versions and records what happened, so AI controls are uniform rather than rebuilt by each team.

---

## Pattern metadata

- **Pattern ID**: `PAT-020`
- **Name**: AI Gateway with Guardrails
- **Status**: Draft
- **Version**: `v0.1`
- **Owner group**: EA / Information Security / AI Platform
- **Primary domain**: Artificial Intelligence & Machine Learning
- **TOGAF domain**: Technology Architecture

---

## 1) Intent (what this pattern is for)

**Problem statement**
- Teams call model APIs directly from application code. Guardrails, logging, budgets and model versions differ per team or are absent, prompt injection and data leakage go unnoticed, cost is discovered on the invoice, and nobody can say which model version produced an answer.

**Outcome**
- Every model call passes one controlled point that applies input and output guardrails for the use case's risk tier.
- Prompts, responses, tool calls, model version and guardrail events are logged with audit retention.
- Token and compute budgets are enforced per use case, with cost allocated to the consuming team.
- System prompts, tool definitions and model pins are versioned configuration, promoted only after evaluation.

---

## 2) When to use / when not to use

**Use this pattern when**
- An application or agent calls a large language model or other generative model.
- More than one team consumes models, or a use case is tiered T2 or higher.

**Do not use this pattern when**
- The model runs fully offline in batch with no user input and no actions; the batch job's own controls apply.
- A classical scoring model serves decisions; `PAT-017` governs it.

---

## 3) Standards & principles traceability (why this exists)

**Satisfies standards (IDs)**
- `AI-06` — Generative outputs must be grounded and hallucination risk controlled
- `AI-07` — AI systems must enforce input and output safety controls
- `AI-08` — Regulated and sensitive data must be protected across the AI lifecycle
- `AI-12` — AI systems must be observable and auditable
- `AI-14` — Agentic AI must operate within least-privilege, bounded, and auditable limits
- `AI-15` — AI cost must be governed, allocated, and monitored
- `AI-16` — Prompts, context, and model configurations must be versioned and change-controlled

**Derived from principles (IDs)**
- `AIP-06` — Reuse one governed path for AI
- `AIP-07` — Treat prompts, context and model configuration as versioned assets
- `SRD-01` — Address security and risk early
- `SRD-02` — Design with least privilege and clear access boundaries

**External references (non-normative)**
- OWASP Top 10 for LLM Applications (2025)
- NIST AI 600-1 Generative AI Profile
- MITRE ATLAS

---

## 4) Architecture (high-level design)

**Mermaid (AI gateway — every model call through one governed point)**

```mermaid
flowchart LR
  W["Workload or agent"] --> G["AI gateway"]
  subgraph Gateway["Gateway controls"]
    I["Input guardrails"] --> P["Policy and budget"] --> T["Tool broker"]
    O["Output guardrails"]
  end
  G --> I
  P --> M[("Model endpoint, pinned version")]
  M --> O --> W
  C[("Configuration store: prompts, tools, model pins")] --> G
  G --> L[("Telemetry: prompts, responses, tool calls, guardrail events")]
  L --> D["Quality and cost dashboard"]
```

- **Gateway**: the only network path from workloads to model endpoints; authenticates the calling workload and resolves its use-case record (`AI-01`).
- **Guardrail chain**: input checks (prompt-injection and jailbreak detection, PII detection) and output checks (groundedness score, content safety, PII redaction, schema validation), selected by risk tier.
- **Policy and budget service**: per-use-case token and request budgets, rate limits and alerts; cost tagged to the consuming team (`PLAT-09`).
- **Configuration store**: versioned system prompts, retrieval settings, tool definitions and model pins, read by the gateway at release.
- **Tool broker** for agents: authorizes each tool call server-side against the agent's declared scope, independently of model output (`AI-14`).
- **Telemetry**: prompts, responses, tokens, tool calls, model version and guardrail events to the log platform with audit retention; a quality and cost dashboard per use case.

---

## 5) Pattern steps (how to implement)

1. **Register the use case** and read its tier and guardrail profile from the inventory.
2. **Route traffic** through the gateway; block direct egress to model endpoints.
3. **Apply the guardrail profile** for the tier; fail closed on guardrail errors for T3 and higher.
4. **Pin configuration**: prompts, tools and model version from the configuration store, promoted after the evaluation set passes (`AI-05`).
5. **Set budgets** and alerts before production; allocate cost to the consuming team.
6. **Broker tools** for agents with least privilege, budgets, stopping conditions and human checkpoints before irreversible actions.
7. **Log and retain** the full trace; publish the dashboard.
8. **Rehearse rollback** to the previous configuration and the kill switch (`AI-18`).

---

## 6) Required configuration / standards-aligned defaults

**Required**
- No direct egress from workloads to model endpoints
- Guardrail profile per risk tier, enforced at the gateway
- Model output treated as untrusted and validated before downstream use
- Per-use-case budgets with alerts
- Versioned configuration; model version on every logged call

**Recommended**
- Groundedness scoring on every generative response in T2 and higher
- Shadow evaluation of a new configuration before promotion
- Masked or synthetic data in non-production (`SEC-11`)

---

## 7) Verification / capture (how we prove pattern adoption)

**Required capture fields (minimum)**
- `systems.*` for the gateway, configuration store and tool broker, with owner and tier
- `ai_use_cases.guardrail_profile`, `ai_use_cases.budget`, `ai_use_cases.config_repo_ref`, `ai_use_cases.telemetry_ref`
- `interfaces.*` workload → gateway → model endpoint, with `auth_method` and `data_classification`

**Evidence**
- Egress policy showing model endpoints reachable only from the gateway
- Guardrail configuration per use case
- Budget alerts and cost allocation report
- A sample trace from request to logged response

Machine-readable checks are not written yet; they follow the format of the patterns that have them (`patterns/checks/`).

---

## 8) Operational considerations

- Monitor guardrail block rates, latency added by the chain, budget burn and error rates.
- Runbooks for guardrail false-positive spikes, provider outage (fail over or fail closed by tier) and budget exhaustion.

---

## 9) Security & risk considerations

- Workload identity for callers; provider credentials held only by the gateway (`SEC-03`, `SEC-10`).
- Threats: prompt injection, sensitive information disclosure, excessive agency, unbounded consumption; mitigated by the guardrail chain, the tool broker and budgets.

---

## 10) Compliance notes / exceptions

- Deviations follow the architecture exception procedure (`PROC-003`): recorded, time-boxed, risk-accepted.
- T3 and higher use cases may not waive input and output guardrails or human checkpoints on irreversible actions.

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
| Release Owner | EA / Information Security / AI Platform |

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
| v0.1 | 2026-12-11 | Not set | Initial publication or latest approved update. | EA / Information Security / AI Platform |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
