# main.py

from fastapi import FastAPI, HTTPException
from typing import List
from models.product import Product
from repositories.product import ProductRepository
from repositories.sqlite.product import SqlLiteProductRepository
from dotenv import load_dotenv
import os
from notification.factory import FactoryNotification

load_dotenv()

# Creamos una instancia de FastAPI
app = FastAPI()

# Configuramos la base de datos a usar
DATABASE_TYPE = os.getenv("DATABASE_TYPE", "memory")
if DATABASE_TYPE == "memory":
    product_repo = ProductRepository()
elif DATABASE_TYPE == "sqlite":
    product_repo = SqlLiteProductRepository()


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
    print("product", product)
    new_product = product_repo.add(product)
    notificacion = FactoryNotification.create("email")
    notificacion.send("Producto creado correctamente")
    return new_product
