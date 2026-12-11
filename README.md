# governance-releases

The published releases of an architecture governance repository, in a form an AI coding
agent can use, plus the experiment that tests whether that helps.

- **`release/`**: what the governance repository publishes for agents (the *agent pack*).
  Tag `v1.0.0` publishes it as `agent-pack.zip`. An application repository pins the release
  in `.architecture/governance.lock`, and its pipeline fetches the pack into `.governance/`.
- **`experiment/`**: the side-by-side harness. The same agent gets the same issue in two
  application repositories, one without governance and one that pins this release. Both
  arms' pull requests are graded the same way. `experiment/` is not part of any release.

## What the pack holds

The whole released body of the governance repository: every pattern, standard and principle,
and every pattern's checks. The authoring repository stays private, along with its history,
drafts, enterprise documents and binary artifacts.

| Path in `release/agent/` | What it is |
|---|---|
| `patterns/PAT-nnn_*.md` | Every reference pattern (26), resolved: shared text filled in, nothing left to look up |
| `patterns/checks/PAT-nnn/` | The schemas the patterns' checks use (10 patterns have checks) |
| `patterns/PAT-nnn/checks.json` | A pattern's checks: what each checks, the standards it evidences, when it runs |
| `patterns/PAT-nnn/standards.json` | The standards a pattern satisfies, as requirement statements, with the principles they derive from |
| `standards/<domain>/*.md` | Every standard (127), resolved |
| `principles/<domain>/*.md` | Every principle (27), resolved |
| `requirements.json` | Every requirement of every standard as one line: `must` or `should`, the patterns that satisfy it, the checks that evidence it |
| `AGENTS.governance.md` | The instructions an application repository copies into its `AGENTS.md` |
| `manifest.json` | The release version, the source commits, and a digest of every file |
| `tools/` | The checker, `pattern-verify`, as a wheel |
| `catalog/` | A stand-in software catalog: the team and the two systems the experiment names |

The governance text is the released body of a private governance repository, used here with
the author's permission. Every organization, system, interface and link in its examples is
fictional.

## How the pack is made

`tools/build_release.py` reads a checkout of the governance repository at a pinned commit,
resolves every record with docs-studio-publish's own resolver, extracts the standards'
requirement statements, and builds the checker wheel from its source. The source
repositories are private, so regeneration is a local step. `release/agent/manifest.json`
names the commits it was built from. Nothing in `release/` is edited by hand.

```bash
python tools/build_release.py --agm <governance checkout> --am <checker checkout> --dsp <docs-studio-publish checkout> --out release --date 2026-12-11 --zip dist/agent-pack.zip
```

### Where this differs from the planned pack layout

The pack is laid out so that today's checker reads it unchanged. The planned layout differs
in two places, and the real pack build has to reconcile them:

| Here | Planned |
|---|---|
| `patterns/PAT-nnn_*.md` | `patterns/PAT-nnn/pattern.md` |
| `patterns/checks/PAT-nnn/` | `patterns/PAT-nnn/schemas/` |

## Tests

```bash
pip install -r requirements-dev.txt release/agent/tools/pattern_verify-*.whl
python -m pytest -q
```

Tests that regenerate the pack skip when the private source checkouts are not present.

## Licence

PolyForm Shield 1.0.0 (see `LICENSE`). `NOTICE.md` carries the attribution of the governance
text and travels with it.
