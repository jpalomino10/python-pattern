from pydantic import BaseModel


class Notification(BaseModel):
    id: int
    mensaje: str
    leida: bool = False
