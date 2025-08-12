from store.repositories.product import IProductRepository
from db.session import SessionManager
from store.models.product import Product
from typing import List
from store.models.sqlalchemy.product import ProductDB


class SqlAlchemyProductRepository(IProductRepository):
    def __init__(self):
        self.session = SessionManager().get_session()

    def get_by_id(self, id: int) -> Product:
        db_product = self.session.query(ProductDB).filter(ProductDB.id == id).first()
        return Product.model_validate(db_product)

    def get_all(self) -> List[Product]:
        _db_products = self.session.query(ProductDB).all()
        return [Product.model_validate(db_product) for db_product in _db_products]

    def add(self, product: Product) -> Product:
        db_product = ProductDB(**product.model_dump())
        self.session.add(db_product)
        self.session.flush()  # Para obtener el ID generado
        self.session.refresh(db_product)  # Refresca valores
        return Product.model_validate(db_product)

    def update(self, product: Product) -> Product:
        db_product = (
            self.session.query(ProductDB).filter(ProductDB.id == product.id).first()
        )
        db_product.name = product.name
        db_product.price = product.price
        db_product.stock = product.stock
        db_product.description = product.description
        return Product.model_validate(db_product)
