# src/product.py
# src/product.py
from .base_product import BaseProduct
from .logging_mixin import LoggingMixin


class Product(LoggingMixin, BaseProduct):
    all_products: list = []

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        """Инициализация товара."""
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

        super().__init__(name, description, price, quantity)

        self.__name = name
        self.__description = description
        self.__price = price
        self.__quantity = quantity
        Product.all_products.append(self)

    @classmethod
    def new_product(cls, data: dict, products: list | None = None) -> "Product":
        """Создаёт товар из словаря; при дубликате объединяет количество и берёт максимальную цену."""
        name = data["name"]
        description = data["description"]
        price = data["price"]
        quantity = data["quantity"]

        if products is None:
            products = Product.all_products

        for product in products:
            if product.name == name:
                product.quantity += quantity
                product.price = max(product.price, price)
                return product

        new_item = cls(name, description, price, quantity)
        Product.all_products.append(new_item)
        return new_item

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str) -> None:
        self.__description = value

    @property
    def price(self) -> float:
        return self.__price

    @price.setter
    def price(self, value: float) -> None:
        if value <= 0:
            raise ValueError("Цена не может быть нулевой или отрицательной")
        self.__price = value

    @property
    def quantity(self) -> int:
        return self.__quantity

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("Количество не может быть отрицательным")
        self.__quantity = value

    @quantity.setter
    def quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("Количество не может быть отрицательным")
        self.__quantity = value

    def get_total_cost(self) -> float:
        return self.__price * self.__quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """Складывает товары одного класса: возвращает полную стоимость товаров обоих объектов."""
        if type(self) is not type(other):
            raise TypeError("Складывать можно только товары одинаковых классов")
        return self.price * self.quantity + other.price * other.quantity


class Smartphone(Product):
    """Смартфон: товар с техническими характеристиками."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        """Инициализация смартфона с дополнительными атрибутами."""
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Газонная трава: товар с агротехническими характеристиками."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ) -> None:
        """Инициализация газонной травы с дополнительными атрибутами."""
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color
