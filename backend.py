from fastapi import FastAPI, HTTPException
from api_models import *

app = FastAPI()


#---------------------------------------------------POST--------------------------------------------------------
@app.post("/restaurants",response_model=Restaurant,status_code=201)
async def add_restaurants(restaurant: CreateRestaurant):
    """Adding new restaurants to the database"""
    # TODO: INSERT a new restaurant into SQLite. Error code 400 (bad request)
    return """Restaurant object to be added to the DB"""


@app.post("/orders",response_model=Order,status_code=201)
async def place_order(order: CreateOrder):
    """Placing an order"""
    #TODO: Lookup restaurant by order.restaurant_id and INSERT order into the SQLite DB. Error code 400 (bad request)
    return """Order object to be added to the DB"""

#--------------------------------------------------GET--------------------------------------------------------
@app.get("/restaurants",response_model=ListRestaurant,status_code=200)
async def list_restaurants():
    #TODO: SELECT all the restaurants available in the DB, could be only the open ones. Error code 204?
    return """List of all Restaurant objects in DB (optionally only the open ones [is_open])"""

@app.delete("/orders/{order_id}",status_code=410)
async def cancel_order(order_id:int):
    #TODO: DELETE an order by order_id in the SQLite DB. Error code 404 (missing)
    return """Acknowledgement that one Order object has been removed from the DB via DeleteOrderResponse."""
