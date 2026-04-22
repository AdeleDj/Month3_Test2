import sqlite3

from config import path_db

from db.queries import (
    create_table,
    insert_product,
    get_all_products,
    get_purchased_products,
    get_unpurchased_products,
    update_product_status,
    delete_product,
    count_purchased_products,
)


def connect_db():
    conn = sqlite3.connect(path_db)
    return conn


def init_db():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(create_table)
    conn.commit()
    conn.close()


def add_product(name, quantity):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(insert_product, (name, quantity))
    conn.commit()
    conn.close()


def get_products(filter_type="all"):
    conn = connect_db()
    cursor = conn.cursor()

    if filter_type == "purchased":
        cursor.execute(get_purchased_products)
    elif filter_type == "unpurchased":
        cursor.execute(get_unpurchased_products)
    else:
        cursor.execute(get_all_products)

    products = cursor.fetchall()
    conn.close()
    return products


def change_product_status(product_id, purchased):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(update_product_status, (purchased, product_id))
    conn.commit()
    conn.close()


def remove_product(product_id):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(delete_product, (product_id,))
    conn.commit()
    conn.close()


def get_purchased_count():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(count_purchased_products)
    count = cursor.fetchone()[0]
    conn.close()
    return count