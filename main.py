from fastapi import FastAPI
from pydantic import BaseModel

class Order(BaseModel):
    id: int
    customer_name: str
    total_amount: float

fastapi_app = FastAPI()

@fastapi_app.get("/")
async def read_root():
    return {"Hello": "World"}

@fastapi_app.post("/webhooks/orders/create")
async def create_order_webhook(order: Order):
    return {"message": f"Order created for {order.customer_name}", 
            "order": order, "Amount": order.total_amount}
    
