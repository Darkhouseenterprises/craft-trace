# Craft Trace — fixture: craft_piece

**Verdict**: CRAFT

An order must have at least one item. That rule lives on the constructor. HTTP requires
an authenticated actor, then `order:create` on the resource. A domain error becomes 400;
anything else is rethrown. The test throws `EmptyOrderError` on `[]`.

| Joint | State | Tell |
|---|---|---|
| J1 | TRACE | README walks to `Order` and `handle` |
| J2 | TRACE | `order.ts` is domain, `http.ts` is the door |
| J3 | TRACE | `requireUser` then `authorize` on the order |
| J4 | TRACE | catch maps `EmptyOrderError`, rethrows the rest |
| J5 | TRACE | empty items die in the constructor |
| J6 | TRACE | the test can fail |
| J7 | TRACE | `Item` / `EmptyOrderError` reject the bad state |
| J8 | TRACE | short README, no secret, no generated shell |

Scanner: 0 signals. The joints still have to be read — zero signals is not automatically CRAFT.
