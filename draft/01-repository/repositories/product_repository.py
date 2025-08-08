# repository/productos.py

from typing import List
from schemas import Producto

# Simulación de la "base de datos"
productos_db = [
    Producto(id=1, nombre="Laptop", precio=1200.00, stock=10),
    Producto(id=2, nombre="Mouse", precio=25.50, stock=50),
    Producto(id=3, nombre="Teclado", precio=75.00, stock=30),
]


class ProductoRepository:
    def get_all(self) -> List[Producto]:
        return productos_db

    def get_by_id(self, id: int) -> Producto | None:
        for producto in productos_db:
            if producto.id == id:
                return producto
        return None

    def create(self, producto: Producto) -> Producto:
        productos_db.append(producto)
        return producto

    # Podríamos agregar más métodos como `update` y `delete`
