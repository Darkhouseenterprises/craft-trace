export class EmptyOrderError extends Error {
  constructor() {
    super("order requires at least one item");
    this.name = "EmptyOrderError";
  }
}

export type Item = { sku: string; qty: number };

export class Order {
  constructor(
    public readonly id: string,
    public readonly items: readonly Item[],
  ) {
    if (items.length === 0) {
      throw new EmptyOrderError();
    }
  }
}
