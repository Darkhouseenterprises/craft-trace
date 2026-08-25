# Craft Trace — fixture: costume_piece

**Verdict**: COSTUME

The README claims `POST /v1/payments` and a Bearer token. There is no payments handler.
`withAuth` returns the handler unchanged. `catch (e) {}`. `as any`. A live-looking API key
in source. `expect(true).toBe(true)`.

| Joint | State | Tell |
|---|---|---|
| J1 | COSTUME | README endpoints have no handler |
| J2 | GHOST | Four files, no seam, `auth.ts` is a name |
| J3 | COSTUME | `withAuth` is identity-shaped and does nothing |
| J4 | COSTUME | empty catch |
| J5 | GHOST | `req: any` reaches `doWork` |
| J6 | COSTUME | tautology test |
| J7 | COSTUME | `as any` at the boundary |
| J8 | GHOST | hardcoded `sk-live-…` |

This is the vibe-code tell, compressed into a fixture.
