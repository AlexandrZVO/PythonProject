from src.category import Category
from src.product import LawnGrass, Product, Smartphone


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

    # --- Новая функциональность: классы-наследники ---

    smartphone1 = Smartphone(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 5G-смартфон",
        180000.0,
        5,
        efficiency=95.5,
        model="S23 Ultra",
        memory=256,
        color="Серый",
    )
    smartphone2 = Smartphone(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8,
        efficiency=98.2,
        model="15 Pro Max",
        memory=512,
        color="Gray",
    )
    grass1 = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        country="Россия",
        germination_period=7,
        color="Зелёный",
    )

    smartphone_category = Category(
        "Смартфоны", "Высокотехнологичные смартфоны", [smartphone1]
    )
    grass_category = Category("Газонная трава", "Виды газонной травы", [grass1])

    # Наследники корректно добавляются в категорию
    smartphone_category.add_product(smartphone2)
    print(smartphone_category.products)

    # Сложение товаров одного класса работает
    print(smartphone1 + smartphone2)  # сумма полной стоимости двух смартфонов

    # Сложение товаров разных классов запрещено
    try:
        smartphone1 + grass1
    except TypeError as error:
        print(f"Ошибка: {error}")

    # В категорию нельзя добавить объект, не являющийся продуктом
    try:
        smartphone_category.add_product("Не продукт")
    except TypeError as error:
        print(f"Ошибка: {error}")


if __name__ == "__main__":
    # pragma: no cover
    run()
