# uow/unit_of_work.py
from django.db import transaction
from repositories.product_repository import ProductRepository
from repositories.order_repository import OrderRepository


class UnitOfWork:
    def __init__(self):
        self.product_repo = ProductRepository()
        self.order_repo = OrderRepository()

    def __enter__(self):
        # Inicia una transacción atómica
        transaction.set_autocommit(False)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            # Si no hay errores, confirma la transacción
            transaction.commit()
        else:
            # Si hay errores, hace rollback
            transaction.rollback()
        transaction.set_autocommit(True)
