from src.category import Category
from src.product import Product


def run() -> None:
    """Проверочный код."""
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет", 180000.0, 5)

    product2 = Product.new_product(
        {
            "name": "Iphone 15",
            "description": "512GB, Gray space",
            "price": 210000.0,
            "quantity": 8,
        }
    )

    # Дубликат: количество сложится, цена останется максимальной
    duplicate = Product.new_product(
        {"name": "iphone 15", "description": "512GB", "price": 215000.0, "quantity": 3},
        [product1, product2],
    )
    print(duplicate is product2)  # True
    print(product2.quantity)  # 11
    print(product2.price)  # 215000.0

    product1.price = 190000.0  # цена обновится
    product1.price = -100  # «Цена не должна быть нулевая или отрицательная»
    product1.price = 1000.0  # понижение — спросит подтверждение y/n

    category1 = Category(
        "Смартфоны", "Смартфоны, как средство коммуникации", [product1, product2]
    )
    print(category1.products)

    category1.add_product(Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14))
    print(category1.products)
    print(Category.category_count)  # 1
    print(Category.product_count)  # 3


if __name__ == "__main__":
    # pragma: no cover
    run()
