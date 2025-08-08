# uow/unit_of_work.py
from django.db import transaction
from repositories.product_repository import ProductRepository
from repositories.order_repository import OrderRepository
from asgiref.sync import sync_to_async


class UnitOfWork:
    def __init__(self):
        self.product_repo = ProductRepository()
        self.order_repo = OrderRepository()

    async def __aenter__(self):
        # Iniciamos una transacción atómica async
        self.transaction = transaction.atomic()
        await sync_to_async(self.transaction.__enter__)()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            await sync_to_async(self.transaction.__exit__)(None, None, None)  # Commit
        else:
            await sync_to_async(self.transaction.__exit__)(
                exc_type, exc_val, exc_tb
            )  # Rollback

    # async def __exit__(self, exc_type, exc_val, exc_tb):
    #     if exc_type is None:
    #         # Si no hay errores, confirma la transacción
    #         await transaction.commit()
    #     else:
    #         # Si hay errores, hace rollback
    #         await transaction.rollback()
    #     await transaction.set_autocommit(True)
