import { EmptyOrderError, Order, type Item } from "./order";

export type Actor = { id: string };

export interface Authn {
  requireUser(req: Request): Promise<Actor>;
  authorize(actor: Actor, permission: string, resource: unknown): Promise<void>;
}

export async function handle(req: Request, auth: Authn): Promise<Response> {
  const actor = await auth.requireUser(req);
  try {
    const body = (await req.json()) as { id: string; items: Item[] };
    const order = new Order(body.id, body.items);
    await auth.authorize(actor, "order:create", order);
    return Response.json({ id: order.id });
  } catch (err) {
    if (err instanceof EmptyOrderError) {
      return Response.json({ error: err.message }, { status: 400 });
    }
    throw err;
  }
}
