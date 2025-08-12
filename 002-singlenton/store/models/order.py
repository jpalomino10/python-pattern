from pydantic import BaseModel
from typing import Optional


class Order(BaseModel):
    id: Optional[int] = None
    product_id: int
    quantity: int
    status: str = "PENDING"

    class Config:
        from_attributes = True
