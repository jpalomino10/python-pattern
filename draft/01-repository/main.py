# main.py

from fastapi import FastAPI, HTTPException
from typing import List, Dict
from models.product import Product
from models.order import Order
from models.notification import Notification

# Creamos una instancia de FastAPI
app = FastAPI()

# Simulamos una base de datos con un diccionario en memoria
products_db: List[Dict] = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Mouse", "price": 25},
    {"id": 3, "name": "Keyboard", "price": 75},
]


ordenes_db = []
notificaciones_db = []


@app.get("/")
def read_root():
    return {"message": "¡Bienvenido a la tienda virtual!"}


# Endpoint para obtener todos los productos
@app.get("/products", response_model=List[Product])
def get_productos():
    return products_db


# Endpoint para obtener un producto por su ID
@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    for product in products_db:
        if product["id"] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")
