from store.repositories.interfaces.product import IProductRepository
from typing import List
from store.models.product import Product
import sqlite3


class SqlLiteProductRepository(IProductRepository):
    def __init__(self, db_name: str = "store.db"):
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL
            );
        """)
        self.conn.commit()

    def get_all(self) -> List[Product]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM products;")
        rows = cursor.fetchall()
        return [
            {"id": row[0], "name": row[1], "price": row[2], "stock": row[3]}
            for row in rows
        ]

    def get_by_id(self, id: int) -> Product:
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, name, price, stock FROM products WHERE id = ?;", (id,)
        )
        row = cursor.fetchone()
        if row:
            return Product(
                id=row[0],
                name=row[1],
                price=row[2],
                stock=row[3],
            )
        return None

    def add(self, product: Product) -> Product:
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?);",
            (product["name"], product["price"], product["stock"]),
        )
        self.conn.commit()
        product_id = cursor.lastrowid
        return {
            "id": product_id,
            "name": product["name"],
            "price": product["price"],
            "stock": product["stock"],
        }
