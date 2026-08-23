CREATE TABLE IF NOT EXISTS payments (
    id SERIAL PRIMARY KEY,
    payment_reference VARCHAR(100) NOT NULL,
    amount NUMERIC(12,2) NOT NULL,
    currency VARCHAR(3) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO payments (payment_reference, amount, currency)
VALUES ('DEMO-001', 125.50, 'USD');
