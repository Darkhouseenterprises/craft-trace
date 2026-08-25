import { EmptyOrderError, Order } from "../src/order";

test("empty order rejected", () => {
  expect(() => new Order("1", [])).toThrow(EmptyOrderError);
});
