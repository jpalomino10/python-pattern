from repositories.interfaces.order_repository import IOrderRepository
from apps.order.models import Order
from apps.product.models import Product


class MockOrderRepository(IOrderRepository):
    def __init__(self):
        self.orders = {
            1: Order(id=1, product_id=1, quantity=1, total_price=1000),
        }

    async def create_order(self, product: Product, quantity: int) -> Order:
        return self.orders.get(product.id)
