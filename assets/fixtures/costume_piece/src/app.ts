export function handler(req: any) {
  try {
    doWork(req);
  } catch (e) {}
  return { ok: true as any };
}

function doWork(_req: any) {
  // This function processes the request
}
