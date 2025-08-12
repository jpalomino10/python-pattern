from sqlalchemy import Column, Integer, String, ForeignKey
from db.session import SessionManager

Base = SessionManager().get_base()


class OrderDB(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, autoincrement=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)
    status = Column(String, default="PENDING")
