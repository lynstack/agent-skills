export type Order = {
  id: string;
  customer?: { id: string; name: string };
  price: number;
  orderedAt: number;
};

export declare function useUser(): { name: string; isAdmin: boolean };
export declare function useOrders(options: { pageSize: number }): { orders: Order[]; nextPage: () => void };
export declare function useAllOrders(): Order[];
