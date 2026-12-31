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

    order_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    restaurant_id: Mapped[int] = mapped_column(ForeignKey("restaurants.id"))
    restaurant_name: Mapped[str] = mapped_column(String)
    user_id: Mapped[int|None] = mapped_column(Integer,nullable=True)
    user_name: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    idempotency_key: Mapped[str | None] = mapped_column(
        String, unique=True, index=True, nullable=True
    )
