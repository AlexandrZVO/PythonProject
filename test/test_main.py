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


def test_price_setter_negative(capsys):
    product = Product("Товар", "Описание", 100.0, 5)
    product.price = -50
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100.0


def test_price_setter_zero(capsys):
    product = Product("Товар", "Описание", 100.0, 5)
    product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 100.0


def test_price_decrease_confirmed(monkeypatch):
    product = Product("Товар", "Описание", 100.0, 5)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 80.0
    assert product.price == 80.0


def test_price_decrease_rejected(monkeypatch):
    product = Product("Товар", "Описание", 100.0, 5)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 80.0
    assert product.price == 100.0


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

from src.product import LawnGrass, Smartphone


# --- Классы-наследники ---


def test_smartphone_is_subclass():
    assert issubclass(Smartphone, Product)


def test_lawngrass_is_subclass():
    assert issubclass(LawnGrass, Product)


def test_smartphone_attributes():
    phone = Smartphone("iPhone 15", "Флагман", 210000.0, 8, 98.2, "15 Pro Max", 512, "Gray")
    assert phone.efficiency == 98.2
    assert phone.model == "15 Pro Max"
    assert phone.memory == 512
    assert phone.color == "Gray"
    # Атрибуты родителя на месте
    assert phone.name == "iPhone 15"
    assert phone.price == 210000.0
    assert phone.quantity == 8


def test_lawngrass_attributes():
    grass = LawnGrass("Газонная трава", "Элитная", 500.0, 20, "Россия", 7, "Зелёный")
    assert grass.country == "Россия"
    assert grass.germination_period == 7
    assert grass.color == "Зелёный"
    assert grass.name == "Газонная трава"
    assert grass.price == 500.0


# --- Ограничение сложения (type()) ---


def test_add_same_subclass():
    s1 = Smartphone("A", "d", 100.0, 2, 90.0, "m1", 128, "black")
    s2 = Smartphone("B", "d", 200.0, 1, 95.0, "m2", 64, "white")
    assert s1 + s2 == 100.0 * 2 + 200.0 * 1


def test_add_grass_same_class():
    g1 = LawnGrass("A", "d", 50.0, 10, "Россия", 7, "Зелёный")
    g2 = LawnGrass("B", "d", 30.0, 5, "Германия", 10, "Тёмно-зелёный")
    assert g1 + g2 == 50.0 * 10 + 30.0 * 5


def test_add_smartphone_and_grass_raises():
    phone = Smartphone("iPhone", "d", 100.0, 1, 90.0, "m", 128, "black")
    grass = LawnGrass("Газон", "d", 500.0, 2, "Россия", 7, "Зелёный")
    with pytest.raises(TypeError):
        phone + grass


def test_add_parent_and_child_raises():
    product = Product("Товар", "Описание", 100.0, 5)
    phone = Smartphone("iPhone", "d", 100.0, 1, 90.0, "m", 128, "black")
    with pytest.raises(TypeError):
        product + phone
    with pytest.raises(TypeError):
        phone + product


# --- Защита add_product (isinstance) ---


def test_add_product_accepts_inheritors():
    category = Category("Категория", "Описание")
    phone = Smartphone("iPhone", "d", 100.0, 1, 90.0, "m", 128, "black")
    grass = LawnGrass("Газон", "d", 500.0, 2, "Россия", 7, "Зелёный")
    category.add_product(phone)
    category.add_product(grass)
    assert Category.product_count == 2
    assert "iPhone" in category.products
    assert "Газон" in category.products


def test_add_product_rejects_strangers():
    category = Category("Категория", "Описание")
    with pytest.raises(TypeError):
        category.add_product("строка вместо товара")
    with pytest.raises(TypeError):
        category.add_product(123)
    with pytest.raises(TypeError):
        category.add_product({"name": "Товар"})
    assert Category.product_count == 0
