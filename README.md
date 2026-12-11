# governance-sample

A small, real sample of an architecture governance repository, published the way an AI coding
agent can use it, plus the experiment that tests whether that helps.

- **`release/`**: what the governance repository publishes for agents (the *agent pack*). Tag
  `v1.0.0` publishes it as `agent-pack.zip`. An application repository pins the release in
  `.architecture/governance.lock`, and its pipeline fetches the pack into `.governance/`.
- **`experiment/`**: the side-by-side harness. The same agent gets the same issue in two
  application repositories, one without governance and one that pins this release. Both
  arms' pull requests are graded the same way. `experiment/` is not part of any release.

## What the pack holds

| Path in `release/agent/` | What it is |
|---|---|
| `patterns/PAT-001_standard_api_integration.v1.md` | The Standard API Integration pattern, resolved: shared text filled in, nothing left to look up |
| `patterns/checks/PAT-001/` | The schemas the pattern's checks use |
| `patterns/PAT-001/checks.json` | The pattern's checks: what each checks, the standards it evidences, when it runs |
| `patterns/PAT-001/standards.json` | The 11 standards the pattern satisfies, as requirement statements, with the principles they derive from |
| `requirements.json` | Every requirement as one line, with the checks that evidence it |
| `AGENTS.governance.md` | The instructions an application repository copies into its `AGENTS.md` |
| `manifest.json` | The release version, the source commits, and a digest of every file |
| `tools/` | The checker, `pattern-verify`, as a wheel |
| `catalog/` | A stand-in software catalog: the team and the two systems the pattern's example names |

The governance text is a sample of a larger body of principles, standards and patterns,
used here with the author's permission. Everything in it is fictional: the card issuer, its
systems, its interfaces and every link.

## How the pack is made

`tools/build_sample.py` reads a checkout of the governance repository at a pinned commit,
resolves the pattern with docs-studio-publish's own resolver, extracts the standards'
requirement statements, and builds the checker wheel from its source. The source
repositories are private, so regeneration is a local step. `release/agent/manifest.json`
names the commits it was built from. Nothing in `release/` is edited by hand.

```bash
python tools/build_sample.py --agm <governance checkout> --am <checker checkout> --dsp <docs-studio-publish checkout> --out release --date 2026-12-11 --zip dist/agent-pack.zip
```

### Where this differs from the planned pack layout

The pack is laid out so that today's checker reads it unchanged. The planned layout differs
in two places, and the real pack build has to reconcile them:

| Here | Planned |
|---|---|
| `patterns/PAT-001_standard_api_integration.v1.md` | `patterns/PAT-001/pattern.md` |
| `patterns/checks/PAT-001/` | `patterns/PAT-001/schemas/` |

## Tests

```bash
pip install -r requirements-dev.txt release/agent/tools/pattern_verify-*.whl
python -m pytest -q
```

Tests that regenerate the pack skip when the private source checkouts are not present.

## Licence

PolyForm Shield 1.0.0 (see `LICENSE`). `NOTICE.md` carries the attribution of the governance
text and travels with it.
