# Craft Trace

**Repo**: {name}
**Date**: {date}
**Surfaces**: {HTTP / CLI / library / worker — whatever actually exists}
**Verdict**: {GHOST | COSTUME | CRAFT | MASTER}

## What the piece is

One paragraph. What problem it claims to solve, what it actually compiled as, and whether those are the same thing.

## Joints

| Joint | State | Evidence | Tell |
|-------|-------|----------|------|
| J1 Spec ↔ code | {GHOST / COSTUME / TRACE / N/A} | `{file:line}` | |
| J2 Shape ↔ function | | `{file:line}` | |
| J3 Authn / authz | | `{file:line}` | |
| J4 Failure | | `{file:line}` | |
| J5 Validation seat | | `{file:line}` | |
| J6 Tests that can fail | | `{file:line}` | |
| J7 Types that constrain | | `{file:line}` | |
| J8 Honesty and grain | | `{file:line}` | |

State vocabulary lives in the skill. A tell is the fingerprint you did or did not find — the load-bearing check, the swallowed catch, the README endpoint that has no handler.

## Mechanical scan

```
source=  tests=  docs=  signals=
```

Scan signals that informed a joint, with `file:line`. Signals the scoring pass discarded, and why (false positive, N/A surface, etc.).

## Why this verdict

The rollup rule applied in one paragraph: which fingerprint joints were TRACE, which blocked CRAFT, what (if anything) taught.

## What an engineer left — or didn't

Three to six bullets. Each cites `file:line`. Prefer the joint that decided the verdict over a tour of the repo.

## Out of scope

Production furniture this piece was not asked to carry (canaries, circuit breakers, `ARCHITECTURE/` packs, CHARON enrolment). Note them only if the README claimed them.
