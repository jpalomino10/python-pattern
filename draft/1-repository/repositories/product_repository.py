from apps.product.models import Product


class ProductRepository:
    @staticmethod
    def get_by_id(product_id, lock=False):
        queryset = Product.objects.all()
        if lock:
            queryset = queryset.select_for_update()
        return queryset.get(id=product_id)

    @staticmethod
    def update_stock(product, quantity):
        product.stock -= quantity
        product.save()
