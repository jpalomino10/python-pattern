# repositories/django/product_repository.py

from ..interfaces.product_repository import IProductRepository
from apps.product.models import Product


class DjangoProductRepository(IProductRepository):
    async def get_by_id(self, product_id: int, lock: bool = False) -> Product:
        queryset = Product.objects.all()
        if lock:
            queryset = queryset.select_for_update()
        return await queryset.aget(id=product_id)

    async def update_stock(self, product: Product, quantity: int) -> None:
        product.stock -= quantity
        await product.asave()
