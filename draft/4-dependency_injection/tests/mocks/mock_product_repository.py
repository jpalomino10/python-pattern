# tests/mocks/mock_product_repository.py
from repositories.interfaces.product_repository import IProductRepository
from apps.product.models import Product


class MockProductRepository(IProductRepository):
    def __init__(self):
        self.products = {
            1: Product(id=1, name="Laptop", price=1000, stock=10),
        }

    async def get_by_id(self, product_id: int, lock: bool = False) -> Product:
        return self.products.get(product_id)

    async def update_stock(self, product: Product, quantity: int) -> None:
        if product.id in self.products:
            self.products[product.id].stock -= quantity
