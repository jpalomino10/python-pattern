from apps.product.models import Product
from asgiref.sync import sync_to_async


class ProductRepository:
    @staticmethod
    async def get_by_id(product_id, lock=False):
        def _get_product():
            queryset = Product.objects.all()
            if lock:
                queryset = queryset.select_for_update()
            return queryset.get(id=product_id)  # Usamos get() en lugar de aget()

        return await sync_to_async(_get_product)()

    @staticmethod
    async def update_stock(product, quantity):
        product.stock -= quantity
        await product.asave()
