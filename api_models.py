from pydantic import BaseModel

# -----------------------------------------Input Models-----------------------------------------------------
class CreateRestaurant(BaseModel):
    name: str

class Restaurant(BaseModel):
    id: int
    name: str

class CreateOrder(BaseModel):
    restaurant_id: int
    restaurant_name: str
    dishes: dict[str, int]

class Order(BaseModel):
    restaurant_id: int
    restaurant_name: str
    user_id: int
    order_id: int
    dishes: dict[str, int]


#---------------------------------------------Outpput Models--------------------------------------------------
class ListRestaurant(BaseModel):
    available_restaurants: list[Restaurant]

class DeleteOrderResponse(BaseModel):
    deleted: bool
    order_id: int
