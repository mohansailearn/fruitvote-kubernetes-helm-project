CREATE TABLE IF NOT EXISTS votes (
    id SERIAL PRIMARY KEY,
    fruit VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT valid_fruit
        CHECK (fruit IN ('apple', 'mango'))
);

