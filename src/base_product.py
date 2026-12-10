# src/base_product.py
from abc import ABC, abstractmethod

class BaseProduct(ABC):
    """Абстрактный базовый класс для всех продуктов."""

    # Принимаем любые аргументы, но НЕ передаём их дальше.
    # Это останавливает цепочку super() и убирает ошибку TypeError.
    def __init__(self, *args, **kwargs):
        pass

    @abstractmethod
    def get_total_cost(self) -> float:
        """Возвращает полную стоимость товара (цена * количество)."""
        pass

    @abstractmethod
    def __str__(self) -> str:
        """Строковое представление продукта."""
        pass
