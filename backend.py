from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from api_models import *
from db_schemas import Restaurants, Orders
from database import get_db

origins=["http://localhost:3000"]
app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=origins,allow_methods=["*"],allow_headers=["*"])

#---------------------------------------------------POST--------------------------------------------------------
@app.post("/restaurants",response_model=Restaurant,status_code=201,tags=['restaurants'])
async def add_restaurants(payload:CreateRestaurant, db:Session=Depends(get_db)):
    """Adding new restaurants to the database"""

    new_restaurant=Restaurants(restaurant_name=payload.restaurant_name, is_open=payload.is_open)
    try:
        db.add(new_restaurant)
        db.commit()
        db.refresh(new_restaurant)

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400,detail=str(e))

    return new_restaurant


@app.post("/orders",response_model=Order,status_code=201,tags=['orders'])
async def place_order(payload: CreateOrder,db:Session=Depends(get_db)):
    """Placing an order"""

    if payload.idempotency_key:
        existing_order_check = select(Orders).where(Orders.idempotency_key==payload.idempotency_key)
        existing_order = db.execute(existing_order_check).scalar_one_or_none()
        if existing_order is not None:
            raise HTTPException(status_code=409,detail=str(f"Order already exists for {payload.idempotency_key}."))


    existing_restaurant_check=select(Restaurants).where(Restaurants.id==payload.restaurant_id)
    restaurant=db.execute(existing_restaurant_check).scalar()

    active_duplicate = db.execute(
        select(Orders).where(
            Orders.user_name == payload.user_name,
            Orders.restaurant_id == payload.restaurant_id,
            Orders.is_active == True,
        )
    ).scalar_one_or_none()

    if active_duplicate is not None:
        raise HTTPException(
            status_code=409,
            detail=f"{payload.user_name} already has an active order at {restaurant.restaurant_name}.",
        )

    if restaurant is None:
        raise HTTPException(status_code=404,detail=str(f"Restaurant with id {payload.restaurant_id} does not exist."))

    if not restaurant.is_open:
        raise HTTPException(status_code=409,detail=str(f"{restaurant.restaurant_name} is closed. Order from a different restaurant."))

    max_user_id = db.execute(select(func.max(Orders.user_id))).scalar() or 100
    new_order=Orders(restaurant_id=payload.restaurant_id,restaurant_name=restaurant.restaurant_name,user_id=max_user_id+1,user_name=payload.user_name,
                     is_active=True,idempotency_key=payload.idempotency_key)
    try:
        db.add(new_order)
        db.commit()
        db.refresh(new_order)

    except IntegrityError:
        db.rollback()
        if payload.idempotency_key:

            existing = db.execute(
                select(Orders).where(Orders.idempotency_key == payload.idempotency_key)
            ).scalar_one_or_none()

            if existing is not None:
                return existing

        raise HTTPException(
            status_code=409,
            detail=f"Order already exists for {payload.idempotency_key}.",
        )

    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    return new_order






#--------------------------------------------------GET--------------------------------------------------------
@app.get("/restaurants",response_model=ListRestaurant,status_code=200,tags=['restaurants'])
async def list_restaurants(db:Session=Depends(get_db)):

    try:
        available_restaurants=db.query(Restaurants).filter(Restaurants.is_open).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=204,detail=str(e))
    return {"available_restaurants": available_restaurants}

@app.get("/orders",response_model=ListOrder,status_code=200,tags=['orders'])
async def order_list(db:Session=Depends(get_db)):

    try:
        all_orders=db.query(Orders).all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=204,detail=str(e))
    return {"all_orders": all_orders}


@app.delete("/orders/{order_id}",response_model=Order,status_code=200,tags=['orders'])
async def cancel_order(order_id:int, db:Session=Depends(get_db)):
    """Cancel an order"""

    matched_order_query=select(Orders).where(Orders.order_id==order_id)
    order=db.execute(matched_order_query).scalar_one_or_none()

    if order is None:
        raise HTTPException(status_code=404,detail=str(f"Order with id {order_id} does not exist."))

    if not order.is_active:
        return order

    order.is_active=False

    try:
        db.commit()
        db.refresh(order)
    except SQLAlchemyError as e:
        db.rollback()
        raise HTTPException(status_code=400,detail=str(e))

    return order
