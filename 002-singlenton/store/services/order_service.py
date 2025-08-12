from store.models.order import Order
from commons.uow.unit_of_work import UnitOfWork
from store.repositories.product import IProductRepository
from store.repositories.order import IOrderRepository


class OrderService:
    def __init__(self, product_repo: IProductRepository, order_repo: IOrderRepository):
        self.product_repo = product_repo
        self.order_repo = order_repo

    def create(self, order: Order):
        with UnitOfWork(
            product_repo=self.product_repo,
            order_repo=self.order_repo,
        ) as uow:
            product = uow.product_repo.get_by_id(order.product_id)

            # 2. Validate if product is exists
            if product is None:
                raise ValueError("Product not found")

            # 3. Validate if stock is enough
            # if product.stock < order.quantity:
            #     raise ValueError("Insufficient stock")

            # 4. Actualizar stock
            product.stock -= order.quantity
            uow.product_repo.update(product)

            # 3. Validate if stock is enough
            if product.stock < order.quantity:
                raise ValueError("Insufficient stock")

            # 5. Crear pedido
            return uow.order_repo.add(order)
