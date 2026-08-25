# Craft Trace

CVs are cheap now. So are take-home tests. An LLM will write both.

The thing that still holds is a **piece** — a small repository, like a cabinet-maker's
sample of joints — and a way to open those joints. This is that way.

Craft-trace scores a demo, portfolio, or maker's-piece repo for the *trace of an
engineer who knew the joint should be there*. It does not score production-readiness.
Missing canaries, missing `ARCHITECTURE/` packs, missing health checks are not findings.
A `withAuth` that returns the handler unchanged is.

Published by [Darkhouse Enterprises](https://darkhouseenterprises.ai). MIT licensed.

**Repo:** https://github.com/Darkhouseenterprises/craft-trace

## The three states, per joint

| State | Meaning |
|---|---|
| **GHOST** | The joint is absent, and an engineer who knew it belonged would have left a mark. |
| **COSTUME** | The shape is present. It does not load-bear. The vibe-code tell. |
| **TRACE** | An engineer was here. The joint holds. |
| **N/A** | This piece has no such surface (no HTTP → auth may be N/A). |

Eight joints. The first five are fingerprint joints — costume on any of them blocks CRAFT.

| Joint | What it catches |
|---|---|
| J1 Spec ↔ code | Docs the code never followed |
| J2 Shape ↔ function | A `domain/` of HTTP handlers, or functions with no home |
| J3 Authn / authz | `withAuth` that returns the handler unchanged |
| J4 Failure | Empty catch, `except: pass`, log-and-continue |
| J5 Validation seat | A schema at the door and `any` on the other side |
| J6 Tests that can fail | `expect(true).toBe(true)` |
| J7 Types that constrain | Types that lie |
| J8 Honesty and grain | README vs runnable, secrets in source, generated sprawl |

Rollup: **GHOST** · **COSTUME** · **CRAFT** · **MASTER**. MASTER is rare on purpose.

The method is in [`SKILL.md`](SKILL.md). The report shape is in [`assets/report-template.md`](assets/report-template.md).

## Run the mechanical scan

Signals, not scores. Python 3, stdlib only.

```bash
python3 assets/scan.py path/to/repo
python3 assets/scan.py path/to/repo --json
python3 assets/test_scan.py
```

Two fixtures ship so the difference is visible without a candidate's repo:

```bash
python3 assets/scan.py assets/fixtures/costume_piece   # 8 signals
python3 assets/scan.py assets/fixtures/craft_piece     # 0 signals
```

`costume_piece` has a Bearer-token README, no payments handler, an empty catch, `as any`, a hardcoded key, and `expect(true).toBe(true)`. `craft_piece` puts the empty-order invariant in the constructor, checks a permission at the resource, maps a domain error and rethrows the rest, and has a test that can fail. Example reports: [`examples/`](examples/).

The scanner is a noisy assistant. Empty-catch on `timingSafeEqual`, `as unknown as` in tests, and the word "any" in a comment will fire. Read the joint. The skill's scoring pass discards false positives and says so.

## Use it as a Claude / Grok skill

```bash
git clone https://github.com/Darkhouseenterprises/craft-trace.git ~/.claude/skills/craft-trace
```

Grok scans `~/.claude/skills/` by default. Then `/craft-trace` on a repo, or just ask to evaluate the piece.

## What this is not

- A production-readiness or GDPR audit.
- A linter. The scanner finds candidates; a person (or an agent following `SKILL.md`) opens the joint.
- A claim that AI-authored code cannot be TRACE. Costume can be human. The skill scores the joint, not the biography.
