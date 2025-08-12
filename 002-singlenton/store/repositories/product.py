from typing import List
from store.models.product import Product
from db.database import Database
from store.repositories.interfaces.product import IProductRepository

db = Database()


class ProductRepository(IProductRepository):
    def get_all(self) -> List[Product]:
        return db.get_all_products()

    def get_by_id(self, id: int) -> Product | None:
        product = db.get_product_by_id(id)
        return Product(**product) if product else None

    def add(self, product: Product) -> Product:
        new_product = db.add_product(product)
        return new_product

    def update(self, product: Product) -> Product:
        updated_product = db.update_product(product)
        return updated_product
