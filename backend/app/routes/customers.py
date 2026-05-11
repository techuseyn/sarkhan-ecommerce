from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Customer
from app.schemas import CustomerRegister, CustomerLogin
from app.auth import hash_password, verify_password, create_token

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/register")
def register(data: CustomerRegister, db: Session = Depends(get_db)):
    if db.query(Customer).filter(Customer.username == data.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")

    customer = Customer(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password)
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return {"message": "Customer registered successfully"}


@router.post("/login")
def login(data: CustomerLogin, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.username == data.username).first()

    if not customer or not verify_password(data.password, customer.hashed_password):
        raise HTTPException(status_code=401, detail="Wrong username or password")

    token = create_token({"sub": customer.username})
    return {"access_token": token, "token_type": "bearer"}
