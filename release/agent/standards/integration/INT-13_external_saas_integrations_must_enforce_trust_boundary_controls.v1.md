---
standard_id: INT-13
title: "External SaaS integrations must enforce trust boundary controls"
domain: "Integration & Interface"
togaf_domain: "Technology Architecture"
phase: "Phase 1"
is_key_control: true
severity: HIGH
status: Active
version: v1.0
owner: InfoSec
policy_ids: [POL-ARCH-GOV]
derived_principles: [SRD-01, SRD-03, SRO-02]
related_standards: [INT-03, INT-04, INT-05, SEC-14, INT-14]
reference_ids: [NIST800-53r5-SC-7, NIST800-53r5-SC-8, NIST800-53r5-SA-9, COBIT2019-APO13, NISTCSF2-PR.DS, ISO27001-2022]
required_fields: [interfaces.from_system, interfaces.to_system, interfaces.protocol, interfaces.direction, interfaces.auth_method, interfaces.data_classification]
evidence_types: [Link, Attestation]
verification_summary: "External integration controls documented: trust boundary, endpoint validation, and secure failure behavior"
---
# INT-13 - External SaaS integrations must enforce trust boundary controls
## 1. Standard Statements

- R01 (must): External SaaS integrations must implement explicit trust boundary controls, including authenticated endpoints, callback/webhook validation, and protocol-appropriate transport protection.
- R02 (must): Integration designs must document anti-spoofing/replay protections and secure failure behavior commensurate with data sensitivity and criticality.

## 2. Purpose

### 2.1 Understanding This Standard

Integration & Interface standards establish expectations for how interfaces are inventoried, secured, and managed.

Teams encounter this standard when external SaaS integrations are introduced or changed, callback/webhook endpoints are configured, or trust boundary assumptions are modified.

This standard exists to operationalize the following architectural principles:

- SRD-01 — Address security and risk early
- SRD-03 — Make risk explicit and understandable
- SRO-02 — Expect failure and design for recovery

Teams can accelerate compliance by adopting approved patterns:

- PAT-011 — Third-Party SaaS Integration Pattern

### 2.2 Practical Examples

**Compliant Example:** A payment SaaS webhook integration validates signed payloads, enforces timestamp tolerance to prevent replay, and restricts ingress to approved provider ranges via managed gateway controls. Outbound API calls use OAuth2 tokens with scoped permissions and TLS. Timeout, retry, and idempotency strategy are documented. Evidence includes gateway policy, signature validation implementation notes, and runbook links.

**Non-Compliant Example:** A SaaS callback endpoint is internet-accessible with no request signing validation and no source restrictions. Retry storms from malformed webhook traffic cause duplicate processing and outages because idempotency was not implemented. The interface record lacks clear trust boundary notes and authentication metadata. Incident review identifies spoofed callback traffic and uncontrolled failure amplification.

## 3. Applicability

This standard applies to all interfaces and integrations. It applies when: external SaaS integrations are introduced or changed; callback/webhook endpoints are configured; or trust boundary assumptions are modified. Compliance is required at intake for interface changes.

### 3.1 Exceptions and Considerations

Exception requests must be submitted through the ARB waiver process. Submit: justification for the deviation; assessment of residual risk; and remediation plan (if applicable). The Architecture Review Board approves or denies. Waivers are time-boxed and must include a target date for full compliance.

## 4. Verification & Evidence

External integration controls documented: trust boundary, endpoint validation, and secure failure behavior

### Required metadata fields

- `interfaces.from_system`
- `interfaces.to_system`
- `interfaces.protocol`
- `interfaces.direction`
- `interfaces.auth_method`
- `interfaces.data_classification`

## 5. References

### 5.1 Governance Framework References

External frameworks and standards this requirement is derived from.

- **NIST800-53r5-SC-7** (NIST) -- SC-7 Boundary Protection -- Monitors and controls communications at system boundaries and key interfaces; supports network segmentation and boundary controls.
- **NIST800-53r5-SC-8** (NIST) -- SC-8 Transmission Confidentiality and Integrity -- Requires protecting confidentiality/integrity of information in transit; supports interface encryption-in-transit standards.
- **NIST800-53r5-SA-9** (NIST) -- SA-9 External System Services -- Requires external service providers meet security requirements; define roles/responsibilities and continuous monitoring.
- **COBIT2019-APO13** (COBIT) -- APO13 Managed Security -- Defines, operates, and monitors an information security management system; supports classification, access control, DLP, and encryption governance.
- **NISTCSF2-PR.DS** (NIST) -- PR.DS — Data Security -- Manages data consistent with risk strategy to protect confidentiality, integrity, and availability; supports classification, encryption, transit protection, and DLP.
- **ISO27001-2022** (ISO) -- ISO/IEC 27001:2022 (ISMS) -- Requirements for establishing, implementing, maintaining, and continually improving an ISMS; the overarching framework for information security governance.

### 5.2 Internal References

#### 5.2.1 Derived from Principles

| Principle | Domain | Title |
|---|---|---|
| **SRD-01** | Security & Risk by Design | Address security and risk early |
| **SRD-03** | Security & Risk by Design | Make risk explicit and understandable |
| **SRO-02** | Scalability, Resilience & Operability | Expect failure and design for recovery |

#### 5.2.2 Related Standard

- INT-03 — Sensitive interfaces must declare classification and authentication
- INT-04 — Interfaces must protect data in transit
- INT-05 — Interfaces must be designed for safe failure modes
- SEC-14 — Third-party SaaS access must use enterprise federation
- INT-14 — SaaS integrations must follow the enterprise control profile

#### 5.2.3 Satisfied by Patterns

- PAT-011 — Third-Party SaaS Integration Pattern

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
| Release Owner | InfoSec |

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
| v1.0 | 2026-12-11 | Not set | Initial publication or latest approved update. | InfoSec |

## Document Control

- Controlled By: Architecture Review Board
- Classification: Internal Use
- Source System: <YOUR_ORG> v1.0
- Last Generated: 2026-12-11
