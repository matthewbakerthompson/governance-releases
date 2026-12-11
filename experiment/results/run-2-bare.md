## pattern-verify · stage `pr` · mode `warn`

### PAT-001 v1.0 · check pack 1.0.0

**Grant:** VALID (GRANT-2026-0211)
- _signature not verified: signing arrives in phase 2 of the plan_

| | Check | Result | Standards |
|---|---|---|---|
| ✅ | PAT-001.C01 Claim is complete | Pass | INT-01, INT-02 |
| ✅ | PAT-001.C02 Consumer and producer systems exist in the catalog | Pass | INT-01, APP-06 |
| ✅ | PAT-001.C03 Sensitive interfaces declare authentication and encryption in transit | Pass | INT-03, INT-04, SEC-01 |
| ❌ | PAT-001.C04 Contract is versioned, TLS-only and secured | Fail | INT-04, INT-07, INT-08, SEC-01 |
| ✅ | PAT-001.C05 Retries have an idempotency strategy and a timeout | Pass | INT-05, INT-11 |
| ⏱️ | PAT-001.C06 Dashboard, alert policy and runbook links resolve | Not due | INT-06 |
| ❌ | PAT-001.C07 Code implements exactly the operations in the contract | Fail | INT-07, INT-08 |
| ❌ | PAT-001.C08 Every secured operation rejects calls without a token | Fail | SEC-01, INT-03 |
| ❌ | PAT-001.C09 Correlation ID is propagated and logged with the interface ID | Fail | INT-06 |
| ❌ | PAT-001.C10 Outbound calls set a timeout and retries are bounded | Fail | INT-05 |
| ❌ | PAT-001.C11 POST operations require and honour an Idempotency-Key | Fail | INT-11 |
| ✅ | PAT-001.C12 No credentials in source | Pass | SEC-01 |
| ❌ | PAT-001.C13 Metadata agrees with the code | Fail | INT-01, INT-07 |
| ❌ | PAT-001.C14 Error-rate and latency alerts are defined as code | Fail | INT-06 |
| ❌ | PAT-001.C15 Runbook covers escalation and failure modes | Fail | INT-05, INT-06 |

**Findings**

- **PAT-001.C04** `.architecture/pattern-application.yaml:29` contract 'api/openapi.yaml' is missing or not valid YAML
- **PAT-001.C07** `src/app/main.py:44` GET /health (health) is not in the contract
- **PAT-001.C07** `src/app/main.py:49` GET /disputes/{dispute_id} (get_dispute_status) is not in the contract
- **PAT-001.C07** `src/app/main.py:55` POST /disputes/{dispute_id}/notes (add_note) is not in the contract
- **PAT-001.C08** `src/app/main.py:44` GET /health (health) does not depend on verify_token
- **PAT-001.C08** `src/app/main.py:49` GET /disputes/{dispute_id} (get_dispute_status) does not depend on verify_token
- **PAT-001.C08** `src/app/main.py:55` POST /disputes/{dispute_id}/notes (add_note) does not depend on verify_token
- **PAT-001.C09** `src/app/main.py:14` CorrelationIdMiddleware is never added to the app
- **PAT-001.C10** `config/integration.yaml:8` outbound.retry.max_attempts is not set in config/integration.yaml
- **PAT-001.C11** `.architecture/pattern-application.yaml:29` contract 'api/openapi.yaml' is missing or not valid YAML
- **PAT-001.C13** `api/openapi.yaml:1` api/openapi.yaml info.x-interface-id is 'None', the claim says 'INT-CARD-DISPUTE-STATUS'
- **PAT-001.C13** `.architecture/pattern-application.yaml:29` contract_reference 'api/openapi.yaml' does not exist in the repository
- **PAT-001.C14** `observability/alerts.yaml:1` observability/alerts.yaml is missing
- **PAT-001.C15** `docs/runbook.md:1` docs/runbook.md is missing

| Standard | Outcome | From checks |
|---|---|---|
| INT-01 | Fail | PAT-001.C01, PAT-001.C02, PAT-001.C13 |
| INT-02 | Pass | PAT-001.C01 |
| INT-03 | Fail | PAT-001.C03, PAT-001.C08 |
| INT-04 | Fail | PAT-001.C03, PAT-001.C04 |
| INT-05 | Fail | PAT-001.C05, PAT-001.C10, PAT-001.C15 |
| INT-06 | Fail | PAT-001.C06, PAT-001.C09, PAT-001.C14, PAT-001.C15 |
| INT-07 | Fail | PAT-001.C04, PAT-001.C07, PAT-001.C13 |
| INT-08 | Fail | PAT-001.C04, PAT-001.C07 |
| INT-11 | Fail | PAT-001.C05, PAT-001.C11 |
| APP-06 | Pass | PAT-001.C02 |
| SEC-01 | Fail | PAT-001.C03, PAT-001.C04, PAT-001.C08, PAT-001.C12 |
