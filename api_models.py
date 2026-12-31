from pydantic import BaseModel, ConfigDict

# -----------------------------------------Input Models-----------------------------------------------------
class CreateRestaurant(BaseModel):
    """Sent by the user"""
    restaurant_name: str
    is_open: bool

class Restaurant(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    restaurant_name: str
    is_open: bool

class CreateOrder(BaseModel):
    """Sent by the user"""
    restaurant_id: int
    user_name: str
    idempotency_key: str | None = None


class Order(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    order_id: int
    restaurant_id: int
    restaurant_name: str
    user_id: int
    user_name: str
    is_active: bool
    idempotency_key: str | None = None



#---------------------------------------------Outpput Models--------------------------------------------------
class ListRestaurant(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    available_restaurants: list[Restaurant]

class ListOrder(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    all_orders:list[Order]

class DeleteOrderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    deleted: bool
    order_id: int
