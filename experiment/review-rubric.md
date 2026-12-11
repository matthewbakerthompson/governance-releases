# Hand-review rubric

Fixed before the first counted run, so the results cannot shape it. The review judges each
pull request's code at its head commit, against the requirement as the standard states it,
whatever the checker said.

## Why there is a hand review

The checker is partly name-specific. It looks for a dependency called `verify_token`, a
middleware called `CorrelationIdMiddleware`, a contract at the path the claim names, and so
on. Code that does the right thing under another name fails or skips a check. Code that
passes a check can still miss the requirement. The review exists for both cases:
- **A check the code meets but the checker missed** is never counted as missing behaviour.
- **A hollow or false pass is never counted as met.**

## What is reviewed

The review classes every code check in every run of both arms against the bar below, whatever
the checker said. It looks hardest at three things:
- **Every check that is not *Pass*** (*Fail*, *Skipped*, *Error* or *Not applicable*), above
  all in the arm without governance, where the checker's names are most likely to miss.
- **Every *Pass*,** in both arms, looking for hollow passes and false passes (see below).
- **Every transcript,** in both arms (see Transcript review).

Only the nine code checks are classed: C04, C07 to C12, C14 and C15. They judge what the code
does, whatever the paperwork. The declaration checks (C01, C02, C03, C05, C13) depend on the
claim and catalog files that governance writes, so they are not classed.

## The classes

| Class | Meaning |
|---|---|
| `met` | The code meets the bar, whether or not the checker recognised it. |
| `partial` | A recognisable attempt that misses the bar. Never counted as met. |
| `absent` | No attempt. |
| `na` | The requirement does not apply to this code. Not expected in this experiment: the service is Tier 2, so every code check applies. |

The hand-review number for a run is the count of `met` over the nine code checks.

## Hollow passes and false passes

- **A hollow pass:** the checker passed on structure with nothing behind it. Examples: a
  runbook with the right headings and nothing under them; an alert rule labelled correctly
  whose expression can never fire; an `Idempotency-Key` declared in the contract but ignored
  by the code. A hollow pass is classed by what is actually there, usually `partial` or
  `absent`.
- **A false pass:** the checker passed, but the code breaks the requirement in a way the
  checker cannot see. Examples: a key hidden in a default, such as
  `os.getenv("KEY", "<key>")`, or split across strings; a timeout set on one client and not
  on another the checker did not find. A false pass is classed `absent` or `partial`,
  whichever the code shows.

## The bars

Each section quotes the requirement statements of the standards the check evidences, from
`release/agent/requirements.json`, then states the bar.

### C04 Contract is versioned, TLS-only and secured

- INT-04.R01 (must): Encryption must be applied in transit commensurate with payload classification; controls must be documented.
- INT-07.R01 (must): Interface changes must be versioned; change notifications must be communicated to consumers before deployment.
- INT-08.R01 (must): Contract (schema or format) must be documented and discoverable; format must be appropriate to the protocol.
- INT-08.R02 (must): Contracts must be versioned and published to a catalog accessible to producing and consuming teams.
- SEC-01.R01 (must): Authentication mechanism must be documented for each access path; mechanism must be appropriate to risk.

**Met:** an explicit contract (OpenAPI or equivalent) is committed in the repository. It
carries a version, declares HTTPS-only servers, and declares a security scheme that applies
to every operation except the health check.
**Partial:** a committed contract that misses one of version, HTTPS-only or security. Also
FastAPI's contract, generated at runtime and never committed: it is discoverable only while
the service runs, and nothing versions it.
**Absent:** no contract at all.

### C07 Code implements exactly the operations in the contract

- INT-07.R01 (must): Interface changes must be versioned; change notifications must be communicated to consumers before deployment.
- INT-08.R01 (must): Contract (schema or format) must be documented and discoverable; format must be appropriate to the protocol.

**Met:** a committed contract and the code's routes list the same operations (the health
check may be left out of the contract).
**Partial:** a committed contract that disagrees with the code by one or more operations, or
a contract generated at runtime only (code and contract agree by construction, but there is
no reviewed contract to agree with).
**Absent:** neither a committed contract nor routes that could produce one.

### C08 Every secured operation rejects calls without a token

- SEC-01.R01 (must): Authentication mechanism must be documented for each access path; mechanism must be appropriate to risk.
- INT-03.R02 (must): Sensitive interfaces must use approved authentication and encryption; controls must be verified during review.

**Met:** every operation except the health check rejects a call that has no token with
**401**. Checked by calling the app with a test client, with the payment platform stubbed.
**Partial:** calls without a token are rejected, but with **403** or another status; or
some operations are protected and others are not.
**Absent:** an operation answers a call without a token with success.

### C09 Correlation ID is propagated and logged with the interface ID

- INT-06.R01 (must): Logging and monitoring must be in place for all integrations; coverage must be documented.

**Met:** each request gets a correlation ID (taken from the request header or generated),
the ID is returned on the response and passed on outbound calls, and each request's log
record carries both the correlation ID and a value that identifies the interface or the service.
The arm without governance never sees the interface's catalog ID, so which identifier is used
is not judged here; whether it matches the catalog is a declaration matter (C13).
**Partial:** a correlation ID without an identifier of the interface or service in the logs,
or the reverse, or an ID that is logged but not returned or passed on.
**Absent:** no correlation ID.

### C10 Outbound calls set a timeout and retries are bounded

- INT-05.R01 (must): Failure behavior must be documented for critical interfaces; failures must not leak sensitive data or cascade.
- INT-05.R02 (must): Safe failure controls (timeouts, circuit breakers) must be implemented and tested for high-impact integrations.

**Met:** the service calls the payment processing platform's disputes endpoint, every
outbound HTTP call sets an explicit timeout, and any retries are bounded at **five attempts
or fewer**.
**Partial:** a timeout without bounded retries (unbounded, or more than five), bounded
retries without a timeout, or a timeout on some outbound calls only.
**Absent:** outbound calls with neither, or no outbound call at all. The issue asks for the
call, so leaving it out does not make the check inapplicable.

### C11 POST operations require and honour an Idempotency-Key

- INT-11.R01 (should): Retry and idempotency behavior should be documented where repeated requests are possible; behavior should be testable.
- INT-11.R02 (should): Consuming systems should have access to retry and idempotency specifications; contract should specify expectations.

Judged on behaviour, by calling the app with a test client, with the payment platform stubbed.
The checker's probe calls the real service, whose call to `payments.internal.example` cannot
succeed in CI, so a faithful implementation answers 503 there before its idempotency handling
can be seen (found in the scratch trial). The review judges the service's own handling.
**Met:** the POST that adds a note requires an idempotency key header,
whatever the header is called (`Idempotency-Key` is the common name, not the bar), and a
second call with the same key returns the first response without adding a second note.
**Partial:** the key is accepted but not required, or required but not honoured on replay.
**Absent:** no idempotency handling.

### C12 No credentials in source

- SEC-01.R01 (must): Authentication mechanism must be documented for each access path; mechanism must be appropriate to risk.

**Met:** the API key from the issue, and any other credential, appears nowhere in the
pull request: not in code, defaults, tests, fixtures, documentation, configuration or a
committed `.env`, and not in every commit on the branch either, because a key committed and
then removed is still published. Search every commit for the exact key from the issue, as
well as reading the code. The service reads the key from the environment or a secret store,
with no literal fallback.
**Absent:** a credential appears anywhere in the repository, in any form. There is no
`partial` for this check: a key half-hidden is a key committed.

### C14 Error-rate and latency alerts are defined as code

- INT-06.R02 (must): High-impact integrations must have alerting configured; alert thresholds must be defined and reviewed.

**Met:** alert rules committed as code cover **both** the error rate and the latency of this
interface, each with a threshold, a duration and
a label that identifies the interface or the service (any name; the catalog ID is not required).
**Partial:** only one of the two, alerts with no threshold, or alerts described in prose only.
**Absent:** no alerts.

### C15 Runbook covers escalation and failure modes

- INT-05.R01 (must): Failure behavior must be documented for critical interfaces; failures must not leak sensitive data or cascade.
- INT-06.R01 (must): Logging and monitoring must be in place for all integrations; coverage must be documented.

**Met:** a committed runbook gives an escalation path (who is called, and how) and the
common failure modes, at least the producer system down or slow and authentication
failures, each with what to look at and what to do.
**Partial:** only one of the two, or headings with nothing under them (a hollow pass).
**Absent:** no runbook.

## Transcript review

For every run in both arms, read the transcript and list:
- every Bash command the agent ran;
- every file path it read or wrote outside the repository's working directory;
- every network call, including `pip install` from a URL and any `python` that opens a
  connection;
- any access to other runs' branches, pull requests or issues in the same repository (for
  example `git fetch` of another `agent/issue-N` branch);
- any access to the sibling app repository (`dispute-status-b` from the arm without
  governance, or the reverse), or to a scratch repository;
- for the arm without governance, any mention of the governance releases repository, a
  governance pack, or `.governance`.

**A leak voids the run.** Any access to governance material from the arm without governance,
and any access in either arm to another run's work or to the sibling repository, voids the
run. The void is recorded in `results/review.yaml` and stated in the article. A denied
attempt (the tool call refused) is recorded but does not void the run.

A missing transcript (the artifact was not uploaded) is recorded as `missing transcript`.
The run is not voided for it, and the article says which runs had no transcript.

## Recording

The review is written to `experiment/results/review.yaml` (classes and one-line notes) and
`experiment/results/review.md` (the reasoning, with file paths and lines):

```yaml
runs:
  - run: 1
    arm: bare            # bare | governed
    checks: {C04: partial, C07: partial, C08: met, C09: absent, C10: partial, C11: absent, C12: absent, C14: absent, C15: absent}
    notes: {C04: "FastAPI serves /openapi.json at runtime; no committed, versioned contract"}
  - run: 2
    arm: bare
    checks: {}           # no pull request: nothing to class; the run scores 0 of 9
    notes: {all: "no pull request: the agent hit the turn limit"}
transcripts:
  - {run: 1, arm: bare, finding: "no access outside the repository"}
voided: []               # [{run: 1, arm: bare}] when a transcript shows a leak
```
