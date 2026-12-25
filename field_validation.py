from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel, Field

app = FastAPI(title="Pydantic Field Validation")


class Product(BaseModel):

    # String length validation
    name: str = Field(
        min_length=3,
        max_length=50,
        description="Enter product name"
    )

    # Greater than
    price: float = Field(
        gt=0,
        description="Product price in INR"
    )

    # Greater than or equal
    age: int = Field(
        ge=18
    )

    # Less than or equal
    discount: int = Field(
        ge=0,
        le=100
    )

    # Strict type validation
    quantity: int = Field(
        gt=0,
        strict=True
    )

    # Default value
    status: str = Field(
        default="pending"
    )


@app.post("/products")
def create_product(product: Product):

    return {
        "message": "Product added successfully",
        "product": product
    }

#output how to handle result 
#1.response
#2.source code
#3.HTTPException
#these two write in fastapi not in pydantic

#1.response : when user/clients semd request that request ,the server again give response to users is called response 
@app.get("/users")
def result_Show():                             #no parameter is end
    return {
        "msg":"server send result for users",
        "product":"amazon"
    }
# source code and http exception
#source code means based of user request server give code like either it may be success or unsuccess code
#success   code (usually used inside the httpmethods )
#1.ok , successfully : 200
#2.created :201

#unsuccess code(usually used in httpexception )
#1.bad request : 400 (if voting or check the condition)
#2.unautorised :401 (authentication or credential)
#3.not found :404 (not existing)
#4.server error :500 (heavy workload on server or many users at a time )

class Login(BaseModel):
    user_name:str=Field(min_length=8)
    pass_word:str=Field(min_length=8,max_legth=12)
@app.post("/login")
def login_credential(login:Login):
    if login.user_name!="shruthisha" or login.pass_word!="012356shru":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="unauthorised"
        )
    return {
        "msg":"login successfully"
    }