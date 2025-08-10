# database.py
from typing import List, Dict
from models.product import Product


class Database:
    _instance = None  # Variable para guardar la única instancia
    products_db: List[Dict] = []
    next_product_id: int = 1

    def __new__(cls):
        # Este método se llama antes de __init__
        # Si la instancia no existe, la creamos
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            # Inicializamos la base de datos en la primera creación
            cls.products_db = [
                {
                    "id": 1,
                    "name": "Laptop",
                    "price": 1200,
                    "stock": 10,
                    "description": "Laptop de 15 pulgadas",
                },
                {
                    "id": 2,
                    "name": "Mouse",
                    "price": 25,
                    "stock": 20,
                    "description": "Mouse inalámbrico",
                },
                {
                    "id": 3,
                    "name": "Keyboard",
                    "price": 75,
                    "stock": 15,
                    "description": "Teclado mecánico",
                },
            ]
            cls.next_product_id = len(cls.products_db) + 1
            print("Database initialized", cls.next_product_id)
        return cls._instance

    def get_all_products(self) -> List[Product]:
        return self.products_db

    def get_product_by_id(self, product_id: int) -> Dict | None:
        for product in self.products_db:
            if product["id"] == product_id:
                return product
        return None

    def add_product(self, product_data: Product) -> Product:
        self.next_product_id += 1
        print("product_data", product_data)
        new_product = Product(
            id=self.next_product_id,
            stock=product_data.stock,
            name=product_data.name,
            price=product_data.price,
        )

        self.products_db.append(new_product)
        return new_product
