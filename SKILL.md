---
name: craft-trace
description: Score a demo, portfolio, or maker's-piece repository for the trace of an engineer — whether joints actually load-bear, not whether the repo would survive production. Distinguishes GHOST / COSTUME / TRACE per joint and rolls up to GHOST / COSTUME / CRAFT / MASTER. TRIGGER when the user asks to "score this repo", "evaluate the piece", "craft-trace", "cabinet-maker", "is this vibe code", "engineer fingerprint", "demo repo review", "portfolio review", "how would you evaluate that", recruiting-by-repo, or "/craft-trace". SKIP when the user wants to recover architecture from a spec-less inherited repo (use project-archaeology), check enterprise/GDPR production readiness (use compliance-audit), or actively fix the issues found (use security-hardening).
version: 1.0.0
---

# Craft Trace

Evaluate a repository as a cabinet-maker's piece: open the joints and look for the fingerprint of an engineer who knew the joint should be there. In the vibe-code age the *shape* of engineering is cheap (an `auth.ts`, a `try/catch`, an `ARCHITECTURE.md`, a test file). The skill scores whether those shapes load-bear.

This is the inversion of `project-archaeology`. Archaeology rescues an inherited repo for the CHARON gate. Craft-trace judges the quality of what is present. Absence of production furniture is not a finding.

## Archaeology vs this skill

| | `project-archaeology` | `craft-trace` |
|---|---|---|
| Object | inherited spec-less repo | demo / portfolio / maker's piece |
| Question | what is this, and what debt ships with it? | did an engineer leave a trace on the joints that exist? |
| Missing `ARCHITECTURE/` | gap | not a finding unless the README claimed one |
| Auth middleware file | inventory | costume unless it actually authorises |
| Output | `REMEDIATION_MANIFEST.md` + `manifest.json` | `CRAFT_TRACE.md` |
| Next step | `charon-analyse` | none — the report is the product |

Shared method, not shared posture: read the code before judging; every claim cites `file:line`; working code is not wrong code.

## Per-joint states

| State | Meaning |
|---|---|
| **GHOST** | The joint is absent, and an engineer who knew it belonged would have left a mark. |
| **COSTUME** | The shape is present. It does not load-bear. The vibe-code tell. |
| **TRACE** | An engineer was here. The joint holds. |
| **N/A** | The surface does not exist on this piece (no HTTP → J3 may be N/A). |

N/A is not a free pass. A mutating HTTP API with no auth story is J3 GHOST, not N/A. A library with no process boundary may honestly mark J3 N/A.

## Joints

### J1 Spec ↔ code

Does the documentation describe the system that compiled?

- **COSTUME**: `ARCHITECTURE.md` names bounded contexts that have no module; README lists endpoints that have no handler; comments describe a function the body does not perform.
- **TRACE**: a claim in the README can be walked to a handler or type. Short and matching beats long and drifting.
- **GHOST**: the piece presents as a polished demo and the only doc is unmodified scaffolding README (create-app, cookiecutter).
- **N/A**: a tiny library whose public function *is* the spec, and nothing claims otherwise. Missing `ARCHITECTURE/` is N/A here.

### J2 Shape ↔ function

Are functions housed in an architecture, and does the claimed architecture have functions?

- **COSTUME**: a `domain/` folder of HTTP handlers; a `DOMAIN_MODEL.md` whose aggregates have no types; folders that signal DDD and imports that ignore them.
- **TRACE**: the module boundary you infer from imports matches the one they claim (or, with no claim, the boundary is still coherent).
- **GHOST**: a bag of functions with no seam and no reason, on a piece large enough to need one.

### J3 Authn / authz

Quality of the pattern, not presence of a library. Identity established, then permission checked at the thing being touched.

- **COSTUME**: a `withAuth` wrapper that returns the handler unchanged; token decode at the edge with no object-level check; every route reachable without the middleware the README mentions.
- **TRACE**: unauthenticated paths are explicit; authenticated paths check a permission against the resource.
- **GHOST**: a mutating HTTP/API surface with no identity story and no comment that the openness is deliberate.

Pick the scheme they used. The tell is whether authorisation happens at the resource, not which token format they picked.

### J4 Failure

Unhandled exceptions, empty `catch`/`except`, log-and-continue, promise rejections with no path.

- **COSTUME**: `catch (e) {}`; `except Exception: pass`; `catch { console.log(e) }` with no rethrow; an error type that is never thrown.
- **TRACE**: errors are typed, fail closed, and the caller has a branch. A catch that converts a domain error to a 400 and rethrows the rest is TRACE.
- **GHOST**: I/O or parse boundaries with no error path at all.

### J5 Validation seat

Where does invalid input die?

- **COSTUME**: a schema at the route that the domain function never sees (`any` / untyped on the other side of the door).
- **TRACE**: the invariant lives with the thing it protects (constructor, parse, aggregate).
- **GHOST**: user input reaches a sink (DB, template, shell) with no check on either side.

### J6 Tests that can fail

- **COSTUME**: `expect(true).toBe(true)`; tests that assert a mock was called; snapshots of implementation with no invariant.
- **TRACE**: a test that encodes a rule you can see how to break.
- **GHOST**: the piece claims correctness and has no test that could fail.

### J7 Types that constrain

- **COSTUME**: TypeScript whose boundaries are `any` / `as unknown as`; Python with `# type: ignore` on the public surface.
- **TRACE**: the type would reject the bad state.
- **GHOST**: an untyped boundary that carries data the rest of the piece pretends is shaped.

### J8 Honesty and grain

README vs runnable truth; secrets in source; leftover scaffolding; comment voice that restates the identifier; tight cut vs generated sprawl.

- **COSTUME**: generated app shell around a 40-line idea; README claims a Bearer token and the handler never reads one.
- **TRACE**: the repo contains what the problem needs and little else; secrets come from the environment; comments explain a non-obvious constraint.
- **GHOST**: committed live credentials; a README that describes a different product.

AI residue (homogeneous "This function…" comments, hallucinated imports, unused copilot leftovers) is evidence toward COSTUME on the joint it sits in, not a joint of its own.

## Rollup

Drop N/A joints, then:

1. **CRAFT** requires TRACE on every applicable fingerprint joint — J1, J2, J3, J4, J5 — and no GHOST on any applicable joint.
2. **MASTER** is CRAFT plus at least one joint that teaches (unusual negative space, an invariant sitting in the right unexpected place, docs that are short because the code is the spec and they match).
3. **COSTUME** if not CRAFT and at least one joint is COSTUME.
4. **GHOST** otherwise.

Costume on J3/J4/J5 is a CRAFT block even when the rest is tidy. That is the point of the skill: the engineer who knew would have made those joints hold.

## How to run

1. **Confirm the object.** If the user wants a rescue of inherited production code, stop and route to `project-archaeology`. If they want a GDPR/enterprise readiness audit, route to `compliance-audit`.
2. **Excavate.** Read the source, not the file tree. Note surfaces (HTTP, CLI, library, worker), docs that exist, where auth and errors would have to live. Cite `file:line` as you go.
3. **Scan.** Signals are inputs to judgement, not scores:

```bash
python3 assets/scan.py <repo> --json
```

Human-readable (default) is fine while working. Tests: `python3 assets/test_scan.py`. If the skill is installed under `~/.claude/skills/craft-trace`, the same commands work from that directory.

4. **Score each joint** with state, evidence, and the tell. A scan miss does not make a TRACE — read the catch body, read whether `withAuth` is applied, walk the README claim to a handler.
5. **Roll up** with the rule above. Write the report from `assets/report-template.md`.
6. **Stop.** Present the verdict. This skill does not hand off to `charon-analyse`, does not emit a remediation backlog, and does not open a hardening pass unless the user asks.

Write `CRAFT_TRACE.md` at the repo root when Darkhouse owns the repo. For a third-party or candidate clone, write where the user names (default: beside the clone, untracked).

## Interpreting the scan

| Category | Typical joint | What it can prove | What it cannot |
|---|---|---|---|
| `failure` | J4 | empty/swallowed catch-except is real | a typed catch that handles one error and rethrows |
| `types` | J7 | `any` / `# type: ignore` at a line | whether the remaining types actually constrain |
| `secrets` | J8 | a hardcoded credential-shaped assignment | env/placeholder values (those are suppressed) |
| `tests` | J6 | tautology assertions | whether a non-tautology test encodes an invariant |
| `grain` | J8 | eval, HTML sinks, "This function…" comments | taste |
| inventory | J1, J3, J6 | README present, `ARCHITECTURE/` present, auth-named vs route-named file counts, test/source ratio | correspondence, whether auth is applied |

Discard false positives in the report and say so. Inventory ratios are not scores.

## Composition

- Demo / portfolio / "how would you even evaluate that" → this skill.
- Inherited, spec-less, needs the gate → `project-archaeology`.
- Production-readiness, OWASP, UK GDPR → `compliance-audit`.
- Fix the issues → `security-hardening` (after the verdict, if asked).
- Skill-library health → `skill-lint` (different object).

## Known limitations

- The scanner is line/brace heuristics on JS/TS/Python plus generic grain. Go, Rust, and other stacks are judged by reading, with scan coverage thin.
- Correspondence (J1/J2) is not mechanical. A README and a handler with similar words can still be costume; walk the claim.
- Costume can be human. The skill scores the joint, not the biography of the author.
- A MASTER verdict is rare on purpose. Most honest good pieces are CRAFT.
