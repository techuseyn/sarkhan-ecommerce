from fastapi import APIRouter, Depends, HTTPException, Header
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from app.database import get_db
from app.models import Purchase, Product, Customer
from app.schemas import PurchaseCreate
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

router = APIRouter(prefix="/purchases", tags=["Purchases"])


@router.post("/")
def make_purchase(data: PurchaseCreate, authorization: str = Header(...), db: Session = Depends(get_db)):
    try:
        token = authorization.replace("Bearer ", "")
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        customer = db.query(Customer).filter(Customer.username == username).first()
        if not customer:
            raise HTTPException(status_code=401, detail="Invalid token")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    product = db.query(Product).filter(Product.id == data.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    if product.quantity < data.amount:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    purchase = Purchase(customer_id=customer.id, product_id=data.product_id, amount=data.amount)
    db.add(purchase)
    db.commit()
    db.refresh(purchase)
    return purchase


@router.get("/")
def get_purchases(db: Session = Depends(get_db)):
    return db.query(Purchase).all()