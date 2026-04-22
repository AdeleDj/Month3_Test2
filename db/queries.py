create_table = """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    purchased INTEGER DEFAULT 0
)
"""

insert_product = """
INSERT INTO products (name, quantity)
VALUES (?, ?)
"""

get_all_products = """
SELECT * FROM products
"""

get_purchased_products = """
SELECT * FROM products
WHERE purchased = 1
"""

get_unpurchased_products = """
SELECT * FROM products
WHERE purchased = 0
"""

update_product_status = """
UPDATE products
SET purchased = ?
WHERE id = ?
"""

delete_product = """
DELETE FROM products
WHERE id = ?
"""

count_purchased_products = """
SELECT COUNT(*) FROM products
WHERE purchased = 1
"""