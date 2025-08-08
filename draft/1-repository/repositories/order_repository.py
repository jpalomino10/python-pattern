from apps.order.models import Order


class OrderRepository:
    @staticmethod
    def create_order(product, quantity):
        return Order.objects.create(
            product=product,
            quantity=quantity,
        )
