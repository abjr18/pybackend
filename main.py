from fastapi import FastAPI
from pydantic import BaseModel

class Order(BaseModel):
    id: int
    customer_name: str
    total_amount: float

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/webhooks/orders/create")
async def create_order_webhook():
    return {"message": "Order created webhook received successfully."}
    
