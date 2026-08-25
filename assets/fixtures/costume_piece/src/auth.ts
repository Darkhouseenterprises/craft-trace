export function withAuth(handler: (req: unknown) => unknown) {
  return handler;
}
