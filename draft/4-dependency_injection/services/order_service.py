# services/order_service.py
from uow.unit_of_work import UnitOfWork
from repositories.interfaces.product_repository import IProductRepository
from repositories.interfaces.order_repository import IOrderRepository


class OrderService:
    def __init__(
        self,
        product_repo: IProductRepository,
        order_repo: IOrderRepository,
    ):
        self.product_repo = product_repo
        self.order_repo = order_repo

    async def place_order(self, product_id, quantity):
        async with UnitOfWork(self.product_repo, self.order_repo) as uow:
            try:
                # 1. Obtener producto (con lock para evitar race conditions)
                product = await uow.product_repo.get_by_id(product_id, lock=True)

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
