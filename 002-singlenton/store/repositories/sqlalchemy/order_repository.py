from store.repositories.order import IOrderRepository
from db.session import SessionManager
from store.models.sqlalchemy.order import OrderDB
from store.models.order import Order


class SqlAlchemyOrderRepository(IOrderRepository):
    def __init__(self):
        self.session = SessionManager().get_session()

    def add(self, order: Order):
        order_db = OrderDB(**order.model_dump())
        self.session.add(order_db)
        self.session.flush()  # Para obtener el ID generado
        self.session.refresh(order_db)
        new_order = Order.model_validate(order_db)

        return new_order  # Refresca valores

    def get_by_id(self, id):
        pass
