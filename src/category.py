from src.exceptions import ZERO_QUANTITY_MESSAGE, ZeroQuantityError
from src.product import Product


class Category:
    """Категория товаров."""

    category_count = 0
    product_count = 0

    def __init__(
        self, name: str, description: str, products: list | None = None
    ) -> None:
        """Инициализация категории и подсчёт объектов."""
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавление продукта в категорию с обработкой нулевого количества."""
        try:
            if product.quantity == 0:
                raise ZeroQuantityError(ZERO_QUANTITY_MESSAGE)
        except ZeroQuantityError as e:
            print(e)
        else:
            self.__products.append(product)
            Category.product_count += 1
            print("Товар добавлен")
        finally:
            print("Обработка добавления товара завершена")

    def average_price(self) -> float:
        """Средний ценник всех товаров категории. Для пустой категории возвращает 0."""
        try:
            return sum(product.price for product in self.__products) / len(
                self.__products
            )
        except ZeroDivisionError:
            return 0.0
        """Добавление продукта в категорию.

        Разрешены только объекты класса Product и его наследников.
        """
        if not isinstance(product, Product):
            raise TypeError(
                "В категорию можно добавлять только объекты класса Product "
                "и его наследников."
            )
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Геттер списка товаров: использует строковое представление каждого продукта."""
        return "\n".join(str(product) for product in self.__products)

    def __str__(self) -> str:
        """Строковое представление категории: название и общее количество товаров."""
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def _get_products(self) -> list["Product"]:
        """Внутренний метод: возвращает список товаров категории."""
        return self.__products

    def __iter__(self) -> "CategoryIterator":
        """Возвращает итератор по товарам категории."""
        return CategoryIterator(self)


class CategoryIterator:
    """Итератор для перебора товаров категории."""

    def __init__(self, category: "Category") -> None:
        self._category = category
        self._index = 0

    def __iter__(self) -> "CategoryIterator":
        return self

    def __next__(self) -> "Product":
        products = self._category._get_products()
        if self._index < len(products):
            product = products[self._index]
            self._index += 1
            return product
        raise StopIteration
