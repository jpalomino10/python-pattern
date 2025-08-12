from typing import Optional
from pydantic import BaseModel, field_validator


class Product(BaseModel):
    id: Optional[int] = None
    name: str
    price: float
    stock: int
    description: Optional[str] = None

    class Config:
        from_attributes = True

    # @field_validator("quantity")
    # def validate_quantity(cls, v, values):
    #     product_repo = ProductRepository()
    #     product = product_repo.get_by_id(values["product_id"])
    #     if product.stock < v:
    #         raise ValueError("Insufficient stock")
    #     return v

    @field_validator("price")
    def validate_price(cls, v, values):
        if v <= 0:
            raise ValueError("Price must be greater than 0")
        return v
