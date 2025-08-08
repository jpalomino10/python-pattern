# repositories/django/order_repository.py
from ..interfaces.order_repository import IOrderRepository
from apps.order.models import Order


class DjangoOrderRepository(IOrderRepository):
    async def create_order(self, product, quantity: int) -> Order:
        order = Order(product=product, quantity=quantity)
        await order.save_async()
        return order
