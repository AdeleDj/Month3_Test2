import flet as ft

from db.main_db import (
    init_db,
    add_product,
    get_products,
    change_product_status,
    remove_product,
    get_purchased_count,
)


def main(page: ft.Page):
    page.title = "Список покупок"

    init_db()

    filter_type = "all"

    title = ft.Text("Список покупок", size=30)

    name_field = ft.TextField(label="Наименование", expand=True)
    quantity_field = ft.TextField(label="Кол-во", width=120)

    purchased_counter = ft.Text(f"Куплено товаров: {get_purchased_count()}", size=16)

    products_column = ft.Column()

    def update_counter():
        purchased_counter.value = f"Куплено товаров: {get_purchased_count()}"

    def load_products(filter_type="all"):
        products_column.controls.clear()

        products = get_products(filter_type)

        for product in products:
            product_id = product[0]
            product_name = product[1]
            product_quantity = product[2]
            product_purchased = bool(product[3])

            checkbox = ft.Checkbox(
                value=product_purchased,
                on_change=lambda e, pid=product_id: toggle_product(pid, e.control.value),
            )

            product_text = ft.Text(f"{product_name} (x{product_quantity})", expand=True)

            delete_button = ft.IconButton(
                icon=ft.Icons.DELETE,
                on_click=lambda e, pid=product_id: delete_product_click(pid),
            )

            row = ft.Row(
                controls=[
                    checkbox,
                    product_text,
                    delete_button,
                ]
            )

            products_column.controls.append(row)

        update_counter()
        page.update()

    def add_product_click(e):
        name = name_field.value.strip()
        quantity_text = quantity_field.value.strip()

        if name == "":
            return

        if quantity_text == "":
            quantity = 1
        else:
            if not quantity_text.isdigit():
                return
            quantity = int(quantity_text)

        add_product(name, quantity)

        name_field.value = ""
        quantity_field.value = ""

        load_products(filter_type)

    def toggle_product(product_id, new_status):
        purchased_value = 1 if new_status else 0
        change_product_status(product_id, purchased_value)
        load_products(filter_type)

    def delete_product_click(product_id):
        remove_product(product_id)
        load_products(filter_type)

    def show_all(e):
        nonlocal filter_type
        filter_type = "all"
        load_products(filter_type)

    def show_purchased(e):
        nonlocal filter_type
        filter_type = "purchased"
        load_products(filter_type)

    def show_unpurchased(e):
        nonlocal filter_type
        filter_type = "unpurchased"
        load_products(filter_type)

    add_button = ft.ElevatedButton("ADD", on_click=add_product_click)

    filters_row = ft.Row(
        controls=[
            ft.ElevatedButton("Все", on_click=show_all),
            ft.ElevatedButton("Купленные", on_click=show_purchased),
            ft.ElevatedButton("Некупленные", on_click=show_unpurchased),
        ]
    )

    input_row = ft.Row(
        controls=[
            name_field,
            quantity_field,
            add_button,
        ]
    )

    page.add(
        title,
        input_row,
        filters_row,
        purchased_counter,
        products_column,
    )

    load_products()


ft.app(target=main)