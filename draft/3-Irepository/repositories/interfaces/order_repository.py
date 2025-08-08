# repositories/interfaces/order_repository.py
from abc import ABC, abstractmethod
from apps.order.models import Order
from apps.product.models import Product


class IOrderRepository(ABC):
    @abstractmethod
    async def create_order(self, product: Product, quantity: int) -> Order:
        pass
