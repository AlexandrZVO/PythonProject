class Product:
    """Товар."""

    def __init__(
        self, name: str, description: str, price: float, quantity: int
    ) -> None:
        """Инициализация товара."""
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        """Геттер цены."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """Сеттер цены с проверкой корректности значения."""
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price:
            answer = (
                input("Цена понижается. Подтвердить изменение? (y/n): ").strip().lower()
            )
            if answer == "y":
                self.__price = new_price
            else:
                print("Изменение цены отменено")
        else:
            self.__price = new_price

    @classmethod
    def new_product(cls, data: dict, products: list | None = None) -> "Product":
        """Создание товара из словаря. При дубликате объединяет количество и берёт максимальную цену."""
        if products:
            for product in products:
                if product.name.lower() == data["name"].lower():
                    product.quantity += data["quantity"]
                    if data["price"] > product.price:
                        product.price = data["price"]
                    return product
        return cls(
            name=data["name"],
            description=data["description"],
            price=data["price"],
            quantity=data["quantity"],
        )

    def __str__(self) -> str:
        """Строковое представление товара."""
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
