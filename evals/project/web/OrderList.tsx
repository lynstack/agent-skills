import type { Order } from "./api";

/** The orders of a page, the newest first, each with who placed it. */

const money = new Intl.NumberFormat("en", { style: "currency", currency: "EUR" });
const day = new Intl.DateTimeFormat("en", { dateStyle: "medium" });

function byDate(a: Order, b: Order) {
  return b.orderedAt - a.orderedAt;
}

function Price({ value }: { value: number }) {
  return <td className="price">{money.format(value)}</td>;
}

function Day({ value }: { value: number }) {
  return <td>{day.format(value)}</td>;
}

export function OrderList({ orders }: { orders: Order[] }) {
  if (orders.length === 0) {
    return <p>No orders yet.</p>;
  }
  const sorted = [...orders].sort(byDate);
  return (
    <table>
      <thead>
        <tr>
          <th>Order</th>
          <th>Customer</th>
          <th>Day</th>
          <th>Price</th>
        </tr>
      </thead>
      <tbody>
        {sorted.map((order) => (
          <tr key={order.id}>
            <td>
              <a href={`/orders/${order.id}`}>{order.id}</a>
            </td>
            <td>
              <a href={`/customers/${order.customer.id}`}>{order.customer.name}</a>
            </td>
            <Day value={order.orderedAt} />
            <Price value={order.price} />
          </tr>
        ))}
      </tbody>
    </table>
  );
}
