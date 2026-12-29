import { OrderList } from "./OrderList";
import { useOrders, useUser } from "./api";

export function OrdersPage() {
  const user = useUser();
  const { orders, nextPage } = useOrders({ pageSize: 50 });
  return (
    <main>
      <h1>Orders</h1>
      {user.isAdmin && <a href="/admin">Admin</a>}
      <OrderList orders={orders} />
      <button onClick={nextPage}>More</button>
    </main>
  );
}
