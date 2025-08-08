# main.py

from fastapi import FastAPI, HTTPException
from typing import List, Dict
from models.product import Product
from db.database import Database

# Creamos una instancia de FastAPI
app = FastAPI()

# Obtenemos la única instancia de la base de datos
db = Database()


# Endpoint para obtener todos los productos
@app.get("/products", response_model=List[Product])
def get_productos():
    try:
        products = db.get_all_products()
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Endpoint para obtener un producto por su ID
@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    product = db.get_product_by_id(product_id)
    if product:
        return product
    raise HTTPException(status_code=404, detail="Product not found")


# Endpoint para crear un nuevo producto
@app.post("/products", response_model=Product)
async def create_product(product: Dict):
    new_product = db.add_product(product)
    return new_product
