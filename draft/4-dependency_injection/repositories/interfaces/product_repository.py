# repositories/interfaces/product_repository.py
from abc import ABC, abstractmethod
from typing import Optional
from apps.product.models import Product


class IProductRepository(ABC):
    @abstractmethod
    async def get_by_id(self, product_id: int, lock: bool = False) -> Optional[Product]:
        pass

    @abstractmethod
    async def update_stock(self, product: Product, quantity: int) -> None:
        pass
