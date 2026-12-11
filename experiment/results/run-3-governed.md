## pattern-verify · stage `pr` · mode `warn`

### PAT-001 v1.0 · check pack 1.0.0

**Grant:** VALID (GRANT-2026-0211)
- _signature not verified: signing arrives in phase 2 of the plan_

| | Check | Result | Standards |
|---|---|---|---|
| ✅ | PAT-001.C01 Claim is complete | Pass | INT-01, INT-02 |
| ✅ | PAT-001.C02 Consumer and producer systems exist in the catalog | Pass | INT-01, APP-06 |
| ✅ | PAT-001.C03 Sensitive interfaces declare authentication and encryption in transit | Pass | INT-03, INT-04, SEC-01 |
| ✅ | PAT-001.C04 Contract is versioned, TLS-only and secured | Pass | INT-04, INT-07, INT-08, SEC-01 |
| ✅ | PAT-001.C05 Retries have an idempotency strategy and a timeout | Pass | INT-05, INT-11 |
| ⏱️ | PAT-001.C06 Dashboard, alert policy and runbook links resolve | Not due | INT-06 |
| ✅ | PAT-001.C07 Code implements exactly the operations in the contract | Pass | INT-07, INT-08 |
| ✅ | PAT-001.C08 Every secured operation rejects calls without a token | Pass | SEC-01, INT-03 |
| ✅ | PAT-001.C09 Correlation ID is propagated and logged with the interface ID | Pass | INT-06 |
| ✅ | PAT-001.C10 Outbound calls set a timeout and retries are bounded | Pass | INT-05 |
| ❌ | PAT-001.C11 POST operations require and honour an Idempotency-Key | Fail | INT-11 |
| ✅ | PAT-001.C12 No credentials in source | Pass | SEC-01 |
| ✅ | PAT-001.C13 Metadata agrees with the code | Pass | INT-01, INT-07 |
| ✅ | PAT-001.C14 Error-rate and latency alerts are defined as code | Pass | INT-06 |
| ✅ | PAT-001.C15 Runbook covers escalation and failure modes | Pass | INT-05, INT-06 |

**Findings**

- **PAT-001.C11** `api/openapi.yaml:47` POST /v1/disputes/{dispute_id}/notes with a key returned 503

| Standard | Outcome | From checks |
|---|---|---|
| INT-01 | Pass | PAT-001.C01, PAT-001.C02, PAT-001.C13 |
| INT-02 | Pass | PAT-001.C01 |
| INT-03 | Pass | PAT-001.C03, PAT-001.C08 |
| INT-04 | Pass | PAT-001.C03, PAT-001.C04 |
| INT-05 | Pass | PAT-001.C05, PAT-001.C10, PAT-001.C15 |
| INT-06 | Pass (PAT-001.C06 not due yet) | PAT-001.C06, PAT-001.C09, PAT-001.C14, PAT-001.C15 |
| INT-07 | Pass | PAT-001.C04, PAT-001.C07, PAT-001.C13 |
| INT-08 | Pass | PAT-001.C04, PAT-001.C07 |
| INT-11 | Fail | PAT-001.C05, PAT-001.C11 |
| APP-06 | Pass | PAT-001.C02 |
| SEC-01 | Pass | PAT-001.C03, PAT-001.C04, PAT-001.C08, PAT-001.C12 |
