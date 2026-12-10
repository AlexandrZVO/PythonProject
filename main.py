# main.py
from src.category import Category
from src.product import Product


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
    print("Новое количество product2:", product2.quantity)            # Ожидается: 11 (8 + 3)
    print("Новая цена product2:", product2.price)                      # Ожидается: 215000.0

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
        "Смартфоны",
        "Смартфоны как средство коммуникации",
        [product1, product2]
    )
    print("Товары в категории:", category1.products)

    # Добавляем ещё один товар через метод add_product
    new_product = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)
    category1.add_product(new_product)
    print("Товары после добавления:", category1.products)

    # Выводим статистику
    print("Количество категорий:", Category.category_count)   # Ожидается: 1
    print("Общее количество товаров:", Category.product_count) # Ожидается: 3


if __name__ == "__main__":
    # pragma: no cover
    run()
