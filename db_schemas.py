from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Boolean, ForeignKey


class Base(DeclarativeBase):
    pass

class Restaurants(Base):
    __tablename__ = "restaurants"
    id: Mapped[int]=mapped_column(Integer, primary_key=True)
    restaurant_name: Mapped[str]=mapped_column(String)
    is_open: Mapped[bool]=mapped_column(Boolean)

class Orders(Base):
    __tablename__ = "orders"
    id:Mapped[int]=mapped_column(Integer, primary_key=True)
    restaurant_id: Mapped[int]=mapped_column(ForeignKey("restaurants.id"))
    user_name:Mapped[str]=mapped_column(String)
