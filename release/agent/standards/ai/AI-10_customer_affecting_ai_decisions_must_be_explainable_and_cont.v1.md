---
standard_id: AI-10
title: "Customer-affecting AI decisions must be explainable and contestable"
domain: "Artificial Intelligence & Machine Learning"
togaf_domain: "Business Architecture"
phase: "Phase 1"
is_key_control: false
severity: HIGH
status: Draft
version: v0.1
owner: EA
policy_ids: [POL-ARCH-GOV]
derived_principles: [AIP-05, AIP-03, SRD-03, BSA-01]
related_standards: [AI-11, AI-17, AI-02, GOV-08]
reference_ids: [ECOA-REGB, CFPB-ADVERSEACTION, EUAIACT-ART86, NISTAIRMF-MEASURE]
required_fields: [ai_use_cases.explainability_method, ai_use_cases.adverse_action_supported]
evidence_types: [ReferenceId, Link]
verification_summary: "Consequential use cases document an explainability method and, where applicable, adverse-action reason support"
---
# AI-10 - Customer-affecting AI decisions must be explainable and contestable
## 1. Standard Statements

- R01 (must): AI systems that materially affect a customer (credit, account, servicing or collections decisions) must produce a specific, accurate, human-understandable reason for the decision and provide a path to human review.
- R02 (must): Where the decision is subject to adverse-action requirements (ECOA and Regulation B), the system must support specific principal reasons that accurately reflect the model's actual basis; generic or inaccurate reason codes are not acceptable.

## 2. Purpose

### 2.1 Understanding This Standard

AI/ML standards establish how probabilistic systems are owned, grounded, evaluated, secured, explained and paid for across the enterprise. For a lender or servicer this is the fair-lending backbone of AI. The CFPB has been explicit that model complexity is not a defense against providing specific adverse-action reasons. Explainability must be designed in from the start; it cannot be retrofitted onto an opaque model.

Teams encounter this standard when an AI system is designed or changed to influence a customer outcome.

This standard exists to operationalize the following architectural principles:

- AIP-05 — Design AI to be explainable and contestable
- AIP-03 — Keep a human accountable in proportion to risk
- SRD-03 — Make risk explicit and understandable
- BSA-01 — Architecture decisions should support business outcomes

Teams can accelerate compliance by adopting approved patterns:

- PAT-017 — Model Lifecycle and Decision Explainability

### 2.2 Practical Examples

**Compliant Example:** A collections next-best-action model surfaces the top contributing factors for each recommendation, a human agent can review and override, and any resulting adverse action generates specific, accurate reasons tied to the model's actual drivers.

**Non-Compliant Example:** A creditworthiness-influencing model outputs a score with no reason codes, and adverse-action letters use a generic checklist that does not reflect the model: a direct ECOA and Regulation B exposure and a likely finding.

## 3. Applicability

Applies to T3 and higher AI use cases that affect customer outcomes, especially credit-related decisions.

### 3.1 Exceptions and Considerations

No waiver may remove a legally required adverse-action capability. Where full model interpretability is infeasible, compensating explainability (for example reason-code models or attributions validated for fidelity) plus human review is required.

## 4. Verification & Evidence

Consequential use cases document an explainability method and, where applicable, adverse-action reason support

### Required metadata fields

- `ai_use_cases.explainability_method`
- `ai_use_cases.adverse_action_supported`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **ECOA-REGB** (US) -- 12 CFR 1002.9 (Notifications, including adverse action) -- Creditors must notify applicants of action taken and give specific principal reasons for adverse action.
- **CFPB-ADVERSEACTION** (US) -- Consumer Financial Protection Circular 2022-03 -- Creditors using complex algorithms must still provide specific and accurate reasons for adverse action; model complexity is not a defense.
- **EUAIACT-ART86** (EU) -- Article 86 (Right to explanation of individual decision-making) -- A person affected by a decision based on a high-risk AI system's output may obtain a clear and meaningful explanation of the system's role in it.
- **NISTAIRMF-MEASURE** (NIST) -- MEASURE function -- Analyzes, assesses, benchmarks and monitors AI risk with quantitative and qualitative methods, including test, evaluation, verification and validation.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **AIP-05** | AI Accountability & Trust | Design AI to be explainable and contestable |
| **AIP-03** | AI Accountability & Trust | Keep a human accountable in proportion to risk |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **BSA-01** | Business & Strategy Alignment | Architecture decisions should support business outcomes |

#### 5.2.2 Related Standard

- AI-11 — Consequential AI models must be validated under model risk management
- AI-17 — Fairness and bias must be assessed for consequential use cases
- AI-02 — AI use cases must have a defined owner and accountable human oversight
- GOV-08 — Significant decisions should be recorded and discoverable

#### 5.2.3 Satisfied by Patterns

- PAT-017 — Model Lifecycle and Decision Explainability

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
