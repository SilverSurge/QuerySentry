-- Create a custom ENUM type for order status
CREATE TYPE order_status_enum AS ENUM ('pending', 'processing', 'shipped', 'delivered', 'cancelled');

-- Create the users table
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    profile_data JSONB -- For storing flexible user metadata
);

-- Create the products table
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    price NUMERIC(10, 2) NOT NULL,
    stock_quantity INTEGER DEFAULT 0,
    added_at TIMESTAMPTZ DEFAULT NOW()
);

-- Create the orders table with a foreign key to users
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(user_id),
    order_date TIMESTAMPTZ DEFAULT NOW(),
    status order_status_enum DEFAULT 'pending'
);

-- Create the order_items table (a junction table for many-to-many relationship)
CREATE TABLE order_items (
    order_item_id SERIAL PRIMARY KEY,
    order_id INTEGER NOT NULL REFERENCES orders(order_id),
    product_id INTEGER NOT NULL REFERENCES products(product_id),
    quantity INTEGER NOT NULL,
    price_at_purchase NUMERIC(10, 2) NOT NULL,
    UNIQUE(order_id, product_id)
);

-- Insert dummy data
INSERT INTO users (username, email, profile_data) VALUES
('john_doe', 'john.doe@example.com', '{"interests": ["hiking", "reading"], "tier": "gold"}'),
('jane_smith', 'jane.smith@example.com', '{"interests": ["coding", "music"], "tier": "silver"}'),
('alice_jones', 'alice.jones@example.com', '{"tier": "bronze"}');

INSERT INTO products (name, description, price, stock_quantity) VALUES
('Laptop Pro', 'A powerful laptop for professionals', 1499.99, 50),
('Wireless Mouse', 'Ergonomic wireless mouse', 25.50, 200),
('Mechanical Keyboard', 'RGB Mechanical Keyboard', 120.00, 100);

-- Orders for john_doe (last month)
INSERT INTO orders (user_id, order_date, status) VALUES
(1, NOW() - INTERVAL '25 days', 'delivered'),
(1, NOW() - INTERVAL '10 days', 'shipped');

-- Orders for jane_smith
INSERT INTO orders (user_id, order_date, status) VALUES
(2, NOW() - INTERVAL '40 days', 'delivered'),
(2, NOW() - INTERVAL '2 days', 'processing');

-- Order items for john_doe's first order
INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase) VALUES
(1, 1, 1, 1450.00), -- Laptop
(1, 2, 1, 25.00);  -- Mouse

-- Order items for john_doe's second order
INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase) VALUES
(2, 3, 1, 120.00); -- Keyboard

-- Order items for jane_smith's first order
INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase) VALUES
(3, 1, 1, 1499.99); -- Laptop

-- Order items for jane_smith's second order
INSERT INTO order_items (order_id, product_id, quantity, price_at_purchase) VALUES
(4, 2, 2, 25.50); -- 2 Mice

-- Add an index for performance
CREATE INDEX idx_orders_user_id ON orders(user_id);
CREATE INDEX idx_order_items_order_id ON order_items(order_id);
