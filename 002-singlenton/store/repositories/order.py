from store.repositories.interfaces.order import IOrderRepository
from store.models.order import Order
from typing import List
from db.database import Database

db = Database()


class OrderRepository(IOrderRepository):
    def __init__(self):
        self.db = Database()

    def _new_(self):
        pass

    def get_all(self) -> List[Order]:
        pass

    def add(self, order: Order) -> Order:
        new_order = db.add_order(order)
        return new_order

    def get_by_id(self, id: int) -> Order:
        return db.get_order_by_id(id)

    def update(self, order: Order) -> Order:
        return db.update_order(order)
