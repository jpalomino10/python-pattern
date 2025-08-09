from typing import List
from models.product import Product
from db.database import Database
from repositories.interfaces.product import IProductRepository

db = Database()


class ProductRepository(IProductRepository):
    def get_all(self) -> List[Product]:
        return db.get_all_products()

    def get_by_id(self, id: int) -> Product | None:
        product = db.get_product_by_id(id)
        return product

    def create(self, product: Product) -> Product:
        new_product = db.add_product(product)
        return new_product
