# main.py

from fastapi import FastAPI, HTTPException
from typing import List, Dict
from models.product import Product


# Creamos una instancia de FastAPI
app = FastAPI()

# Simulamos una base de datos con un diccionario en memoria
products_db: List[Product] = [
    Product(
        id=1, name="Laptop", price=1200, stock=10, description="Laptop de 15 pulgadas"
    ),
    Product(id=2, name="Mouse", price=25, stock=20, description="Mouse inalámbrico"),
    Product(id=3, name="Keyboard", price=75, stock=15, description="Teclado mecánico"),
]
next_product_id = 4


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
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")


# Endpoint para crear un nuevo producto
@app.post("/products", response_model=Product)
async def create_product(product: Dict):
    global next_product_id
    next_product_id = len(products_db)
    next_product_id += 1

    new_product = {
        "id": next_product_id,
        "name": product["name"],
        "price": product["price"],
    }
    products_db.append(new_product)

    return new_product
