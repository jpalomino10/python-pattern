# main.py

from fastapi import FastAPI, HTTPException
from typing import List
from store.models.product import Product
from store.models.order import Order
from store.repositories.product import ProductRepository
from store.repositories.sqlite.product import SqlLiteProductRepository
from dotenv import load_dotenv
import os
from notification.factory import FactoryNotification
from store.services.order_service import OrderService
from store.repositories.order import OrderRepository
from db.session import SessionManager
from store.repositories.sqlalchemy.product_repository import SqlAlchemyProductRepository
from store.repositories.sqlalchemy.order_repository import SqlAlchemyOrderRepository

load_dotenv()

# Creamos una instancia de FastAPI
app = FastAPI()

# Conexión SQLite (archivo físico logistica.db)


# Configuramos la base de datos a usar
DATABASE_TYPE = os.getenv("DATABASE_TYPE", "memory")
if DATABASE_TYPE == "memory":
    product_repo = ProductRepository()
    order_repo = OrderRepository()
elif DATABASE_TYPE == "sqlite3":
    product_repo = SqlLiteProductRepository()
    order_repo = OrderRepository()
elif DATABASE_TYPE == "sqlalchemy":
    session = SessionManager("sqlite:///store.db")
    session.create_tables()
    product_repo = SqlAlchemyProductRepository()
    order_repo = SqlAlchemyOrderRepository()


# Endpoint para obtener todos los productos
@app.get("/products", response_model=List[Product])
def get_productos():
    try:
        products = product_repo.get_all()
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Endpoint para obtener un producto por su ID
@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    product = product_repo.get_by_id(product_id)
    if product:
        return product
    raise HTTPException(status_code=404, detail="Product not found")


# Endpoint para crear un nuevo producto
@app.post("/products", response_model=Product)
async def create_product(product: Product):
    new_product = product_repo.add(product)
    product_repo.session.commit()
    notificacion = FactoryNotification.create("email")
    notificacion.send("Producto creado correctamente")
    return new_product


@app.post("/orders")
async def create_order(order: Order):
    try:
        order_service = OrderService(product_repo, order_repo)
        new_order = order_service.create(order)
        return {"message": "Order created successfully", "order": new_order}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
