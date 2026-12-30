-- Sample restaurant data

INSERT INTO restaurants (restaurant_name, is_open)
VALUES
    ('Popeye''s', 1),
    ('Taco Bell', 1),
    ('Burger King', 0);


-- Sample order data

INSERT INTO orders (restaurant_id, user_name)
VALUES
    (1, 'Alice'),
    (2, 'Bob'),
    (1, 'Clark'),
    (3, 'David');