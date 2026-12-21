from src.category import Category
from src.product import LawnGrass, Product, Smartphone


def run() -> None:
    """Проверочный код для демонстрации работы Product, миксина и Category."""
    # Создаём первый продукт — сработает LoggingMixin и напечатает строку создания
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет", 180000.0, 5)

    # Создаём второй продукт через фабричный метод
    product2 = Product.new_product(
        {
            "name": "Iphone 15",
            "description": "512GB, Gray space",
            "price": 210000.0,
            "quantity": 8,
        }
    )

    # Проверяем логику дубликатов: имя почти совпадает (регистр разный), цена выше
    duplicate = Product.new_product(
        {"name": "iphone 15", "description": "512GB", "price": 215000.0, "quantity": 3},
        [product1, product2],
    )
    print("Это тот же самый объект product2?", duplicate is product2)  # Ожидается: True
    print("Новое количество product2:", product2.quantity)  # Ожидается: 11 (8 + 3)
    print("Новая цена product2:", product2.price)  # Ожидается: 215000.0

    # Пробуем установить отрицательную цену — это вызовет ValueError
    try:
        product1.price = -100
    except ValueError as e:
        print(f"Ожидаемая ошибка при неверной цене: {e}")

    # Устанавливаем новую цену (без логики подтверждения, просто присваивание)
    product1.price = 190000.0
    print(f"Обновлённая цена product1: {product1.price}")

    # Создаём категорию и добавляем товары
    category1 = Category(
        "Смартфоны", "Смартфоны как средство коммуникации", [product1, product2]
    )
    print("Товары в категории:", category1.products)

    # Добавляем ещё один товар через метод add_product
    new_product = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)
    category1.add_product(new_product)
    print("Товары после добавления:", category1.products)

    # Выводим статистику
    print("Количество категорий:", Category.category_count)  # Ожидается: 1
    print("Общее количество товаров:", Category.product_count)  # Ожидается: 3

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
    print(grass_category)  # <-- вот эта строка убирает F841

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


if __name__ == "__main__":
    # pragma: no cover
    run()
