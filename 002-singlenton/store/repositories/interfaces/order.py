from typing import List
from store.models.order import Order


class IOrderRepository:
    def add(self) -> Order:
        pass

    def get_all(self) -> List[Order]:
        pass
