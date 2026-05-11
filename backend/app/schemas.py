from pydantic import BaseModel


class CustomerRegister(BaseModel):
    username: str
    email: str
    password: str


class CustomerLogin(BaseModel):
    username: str
    password: str


class ProductCreate(BaseModel):
    name: str
    category: str
    price: float
    quantity: int


class PurchaseCreate(BaseModel):
    product_id: int
    amount: int
