from fastapi import FastAPI               #import the Fast api appliaction
from enum import Enum                     # use specific predefined data 
app=FastAPI(title="tracking_details")     #create the api appliaction 

class status(str,Enum):
    pending="pending"
    ship="shipping"
    delivery="delivered"

orders=[
    {"id":11,"product":"pant","status":"pending"},
    {"id":12,"product":"shirt","status":"shipping"},
    {"id":13,"product":"Tshirt","status":"delivered"}
]

#by checking the product id 
@app.get("/productid/{product_id}")
def product_id(product_id:int):
    for order in orders:
        if order["id"]==product_id:
            return order
    return {"msg":"id is does not exist"}

#by using enum
@app.get("/product")
def product_name(id: int, product: str, signal: status):
    for order in orders:
        if (                                                   #use multiple condition checking 
            order["id"] == id
            and order["product"] == product
            and order["status"] == signal.value
        ):
            return order

    return {"msg": "Order not found"}

#PYDANTIC 
#diffrence b/w pydantic(request body) and normal parametrs (type hints )
#pydantic: accept the structured data                      |nomal parametrs: accept the individual path or query values
#best for simple inputs                                    |best for complx and good inputs
#URl based inputs : like its data path or query inputs     |body based inputs it store one one structured way 
#are in url

from pydantic import BaseModel               #base model is built in class
app=FastAPI(title="pydantic_model") 
class product(BaseModel):                  #we craete the class and inherit from Basemodel it validate the data
    prod:str
    country:str
    size:int
    price:float

@app.post("/orders")
def product_name(order:product):                        #order is parameter name 
    return {
        "message":"we have did orderd successfully enjoy and wait your products",
        "product":order.prod,
        "country":order.country,
        "size":order.size,
        "price":order.price
    }

