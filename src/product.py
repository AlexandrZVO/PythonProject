# src/product.py
from .base_product import BaseProduct
from .logging_mixin import LoggingMixin


class Product(LoggingMixin, BaseProduct):
    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        super().__init__(name, description, price, quantity)

        self.__name = name
        self.__description = description
        self.__price = price
        self.__quantity = quantity

    @property
    def name(self) -> str:
        return self.__name

    @property
    def description(self) -> str:
        return self.__description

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

    def get_total_cost(self) -> float:
        return self.__price * self.__quantity

    def __add__(self, other: "Product") -> float:
        if type(self) is not type(other):
            raise TypeError("Сложение возможно только между объектами одного класса")
        return self.get_total_cost() + other.get_total_cost()

    def __str__(self) -> str:
        return f"{self.__name}, {self.__price} руб. Остаток: {self.__quantity} шт."

    @classmethod
    def new_product(cls, data: dict, existing_products=None):
        name = data["name"]
        description = data.get("description", "")
        price = data["price"]
        quantity = data.get("quantity", 1)

        if existing_products:
            for p in existing_products:
                # Сравниваем без учёта регистра
                if p.name.lower() == name.lower():
                    # Если цена выше — обновляем
                    if price > p.price:
                        p.price = price
                    # Складываем количество
                    p.quantity += quantity
                    return p

        return cls(name, description, price, quantity)
