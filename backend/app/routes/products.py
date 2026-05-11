from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Product
from app.schemas import ProductCreate

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/")
def add_product(data: ProductCreate, db: Session = Depends(get_db)):
    product = Product(
        name=data.name,
        category=data.category,
        price=data.price,
        quantity=data.quantity
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


@router.get("/")
def list_products(db: Session = Depends(get_db)):
    return db.query(Product).all()


@router.put("/{product_id}")
def edit_product(product_id: int, data: ProductCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    product.name = data.name
    product.category = data.category
    product.price = data.price
    product.quantity = data.quantity
    db.commit()
    db.refresh(product)
    return product


@router.delete("/{product_id}")
def remove_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    db.delete(product)
    db.commit()
    return {"message": "Product deleted successfully"}
