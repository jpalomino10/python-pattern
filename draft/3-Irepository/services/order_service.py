# services/order_service.py
from uow.unit_of_work import UnitOfWork
from typing import Type
from repositories.interfaces.product_repository import IProductRepository
from repositories.interfaces.order_repository import IOrderRepository


class OrderService:
    def __init__(
        self,
        product_repo_class: Type[IProductRepository],
        order_repo_class: Type[IOrderRepository],
    ):
        print("product_repo_class--->", product_repo_class)
        print("order_repo_class--->", order_repo_class)
        self.product_repo_class = product_repo_class
        self.order_repo_class = order_repo_class

    async def place_order(self, product_id, quantity):
        print("quantity--->", quantity)
        print("product_id--->", product_id)
        async with UnitOfWork(self.product_repo_class, self.order_repo_class) as uow:
            try:
                # 1. Obtener producto (con lock para evitar race conditions)
                product = await uow.product_repo.get_by_id(product_id, lock=True)
                print("product", product)
                # 2. Validar stock
                if product.stock < quantity:
                    raise ValueError("Stock insuficiente")

                # 3. Actualizar stock
                await uow.product_repo.update_stock(product, quantity)

                # 4. Crear pedido
                order = await uow.order_repo.create_order(product, quantity)
                print("order", order)

                return order

            except Exception as e:
                # El UoW hará rollback automático si hay un error
                raise e
