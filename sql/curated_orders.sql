-- Illustrative analytics-layer table definition (PostgreSQL syntax).
CREATE TABLE fact_order_line (
    order_id VARCHAR(40) NOT NULL,
    order_date DATE NOT NULL,
    customer_id VARCHAR(40) NOT NULL,
    sku VARCHAR(80) NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),
    line_amount NUMERIC(14,2) NOT NULL,
    ingested_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (order_id, sku)
);

CREATE INDEX idx_fact_order_date ON fact_order_line(order_date);
CREATE INDEX idx_fact_customer_date ON fact_order_line(customer_id, order_date);
