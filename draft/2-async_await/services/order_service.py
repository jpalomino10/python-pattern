# services/order_service.py
from uow.unit_of_work import UnitOfWork


class OrderService:
    @staticmethod
    async def place_order(product_id, quantity):
        async with UnitOfWork() as uow:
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
