class Product:
    """Товар."""

    def __init__(
            self, name: str, description: str, price: float, quantity: int
    ) -> None:
        """Инициализация товара."""
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")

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
        """Складывает товары: возвращает полную стоимость товаров обоих объектов."""
        if not isinstance(other, Product):
            raise TypeError("Складывать можно только объекты класса Product")
        return self.price * self.quantity + other.price * other.quantity
