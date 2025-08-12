from typing import List
from store.models.product import Product


class IProductRepository:
    def get_all(self) -> List[Product]:
        pass

    def get_by_id(self) -> Product:
        pass

    def add(self) -> Product:
        pass

    def update(self, product: Product) -> Product:
        pass
