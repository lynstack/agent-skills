import { OrderList } from "./OrderList";
import { useAllOrders } from "./api";

export function Dashboard() {
  const orders = useAllOrders();
  const best = orders.map((order) => orders.filter((other) => other.customer?.id === order.customer?.id).length);
  return (
    <main>
      <h1>Dashboard</h1>
      <p>Most orders by one customer: {Math.max(...best)}</p>
      <OrderList orders={orders} />
    </main>
  );
}
