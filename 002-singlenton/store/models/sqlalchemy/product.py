from sqlalchemy import Column, Integer, String
from db.session import SessionManager

Base = SessionManager().get_base()


class ProductDB(Base):
    # Modelo SQLAlchemy (para BD)
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    price = Column(Integer)
    stock = Column(Integer)
    description = Column(nullable=True, type_=String)
