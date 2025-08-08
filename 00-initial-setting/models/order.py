from pydantic import BaseModel


class Orden(BaseModel):
    id: int
    id_product: int
    quantity: int
    status: str = "pendiente"
