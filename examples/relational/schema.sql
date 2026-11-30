PRAGMA foreign_keys = ON;
CREATE TABLE product(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders(id INTEGER PRIMARY KEY, ordered_at TEXT NOT NULL);
CREATE TABLE order_line(order_id INTEGER NOT NULL REFERENCES orders(id), line_no INTEGER NOT NULL, product_id INTEGER NOT NULL REFERENCES product(id), quantity INTEGER NOT NULL CHECK(quantity > 0), unit_price_minor INTEGER NOT NULL CHECK(unit_price_minor >= 0), currency TEXT NOT NULL CHECK(length(currency)=3), PRIMARY KEY(order_id,line_no));
INSERT INTO product VALUES(1,'Synthetic jacket');
INSERT INTO orders VALUES(1,'2026-01-01'),(2,'2026-01-02');
INSERT INTO order_line VALUES(1,1,1,2,90000,'KRW'),(2,1,1,1,80000,'KRW');
