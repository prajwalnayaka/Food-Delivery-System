INSERT OR IGNORE INTO restaurants (id, restaurant_name, is_open) VALUES
    (1, 'Popeye''s', 1),
    (2, 'Taco Bell', 1),
    (3, 'Burger King', 0);

INSERT OR IGNORE INTO orders (
    order_id,
    restaurant_id,
    restaurant_name,
    user_id,
    user_name,
    is_active,
    idempotency_key
) VALUES
    (1, 1, 'Popeye''s', 101, 'Alice', 1, 'seed-order-1'),
    (2, 2, 'Taco Bell', 102, 'Bob', 1, 'seed-order-2'),
    (3, 1, 'Popeye''s', 103, 'Clark', 1, 'seed-order-3'),
    (4, 3, 'Burger King', 104, 'David', 0, 'seed-order-4');