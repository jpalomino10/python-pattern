from pydantic import BaseModel


class Orden(BaseModel):
    id: int
    id_producto: int
    cantidad: int
    estado: str = "pendiente"
