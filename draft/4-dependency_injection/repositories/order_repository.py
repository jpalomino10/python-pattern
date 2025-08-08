from apps.order.models import Order


class OrderRepository:
    @staticmethod
    async def create_order(product, quantity):
        order = Order(product=product, quantity=quantity)
        await order.save_async()
        return order
