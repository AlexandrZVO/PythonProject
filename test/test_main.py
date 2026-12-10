import pytest

from src.category import Category
from src.product import Product


@pytest.fixture(autouse=True)
def reset_counters():
    """Сброс счётчиков перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0
    yield
    Category.category_count = 0
    Category.product_count = 0


def test_price_getter():
    product = Product("Товар", "Описание", 100.0, 5)
    assert product.price == 100.0


def test_price_setter_increase():
    product = Product("Товар", "Описание", 100.0, 5)
    product.price = 150.0
    assert product.price == 150.0


def test_price_setter_negative():
    product = Product("Товар", "Описание", 100.0, 5)
    with pytest.raises(
        ValueError, match="Цена не может быть нулевой или отрицательной"
    ):
        product.price = -50
    assert product.price == 100.0


def test_price_setter_zero():
    product = Product("Товар", "Описание", 100.0, 5)
    with pytest.raises(
        ValueError, match="Цена не может быть нулевой или отрицательной"
    ):
        product.price = 0
    assert product.price == 100.0


# def test_price_decrease_confirmed(monkeypatch):
#     product = Product("Товар", "Описание", 100.0, 5)
#     monkeypatch.setattr("builtins.input", lambda _: "y")
#     product.price = 80.0
#     assert product.price == 80.0


# def test_price_decrease_rejected(monkeypatch):
#     product = Product("Товар", "Описание", 100.0, 5)
#     monkeypatch.setattr("builtins.input", lambda _: "n")
#     product.price = 80.0
#     assert product.price == 100.0


def test_new_product():
    data = {
        "name": "Iphone 15",
        "description": "512GB, Gray space",
        "price": 210000.0,
        "quantity": 8,
    }
    product = Product.new_product(data)
    assert isinstance(product, Product)
    assert product.name == "Iphone 15"
    assert product.price == 210000.0
    assert product.quantity == 8


def test_new_product_duplicate_merges():
    existing = Product("Iphone 15", "512GB", 210000.0, 8)
    merged = Product.new_product(
        {"name": "Iphone 15", "description": "512GB", "price": 215000.0, "quantity": 3},
        [existing],
    )
    assert merged is existing
    assert existing.quantity == 11
    assert existing.price == 215000.0


def test_new_product_duplicate_keeps_higher_price():
    existing = Product("Iphone 15", "512GB", 220000.0, 8)
    merged = Product.new_product(
        {"name": "Iphone 15", "description": "512GB", "price": 215000.0, "quantity": 3},
        [existing],
    )
    assert merged is existing
    assert existing.quantity == 11
    assert existing.price == 220000.0


def test_add_product():
    product1 = Product("Товар 1", "Описание", 100.0, 2)
    product2 = Product("Товар 2", "Описание", 200.0, 3)
    category = Category("Категория", "Описание", [product1])
    assert Category.product_count == 1

    category.add_product(product2)
    assert Category.product_count == 2


def test_products_getter():
    product = Product("Товар", "Описание", 100.0, 5)
    category = Category("Категория", "Описание", [product])
    assert category.products == "Товар, 100.0 руб. Остаток: 5 шт."


def test_products_is_private():
    product = Product("Товар", "Описание", 100.0, 5)
    category = Category("Категория", "Описание", [product])
    with pytest.raises(AttributeError):
        category.__products  # noqa: B018


def test_product_str():
    product = Product("Товар", "Описание", 100.0, 5)
    assert str(product) == "Товар, 100.0 руб. Остаток: 5 шт."


def test_category_str():
    product1 = Product("Товар 1", "Описание", 100.0, 2)
    product2 = Product("Товар 2", "Описание", 200.0, 3)
    category = Category("Категория", "Описание", [product1, product2])
    assert str(category) == "Категория, количество продуктов: 5 шт."


def test_product_add():
    product1 = Product("Товар 1", "Описание", 100.0, 10)  # 1000
    product2 = Product("Товар 2", "Описание", 200.0, 2)  # 400
    assert product1 + product2 == 1400.0


def test_product_add_wrong_type():
    product = Product("Товар", "Описание", 100.0, 5)
    with pytest.raises(TypeError):
        product + 10


def test_category_iterator():
    product1 = Product("Товар 1", "Описание", 100.0, 2)
    product2 = Product("Товар 2", "Описание", 200.0, 3)
    category = Category("Категория", "Описание", [product1, product2])
    assert [p.name for p in category] == ["Товар 1", "Товар 2"]


def test_category_iterator_protocol():
    """Проверка протокола итератора: __iter__ возвращает сам объект."""
    product = Product("Товар", "Описание", 100.0, 5)
    category = Category("Категория", "Описание", [product])
    iterator = iter(category)
    assert iter(iterator) is iterator
    assert next(iterator) is product
    with pytest.raises(StopIteration):
        next(iterator)
