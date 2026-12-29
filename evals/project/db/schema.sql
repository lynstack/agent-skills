create table orders (
    id bigint primary key,
    customer text not null,
    price numeric not null,
    ordered_at timestamptz not null
);

create table prices (product text primary key, price numeric not null);
