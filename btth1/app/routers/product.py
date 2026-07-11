from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import product as schema
from app.services import product as service

router = APIRouter()


@router.get("/products", response_model=list[schema.Product])
def read_products(db: Session = Depends(get_db)):
    return service.get_all(db)


@router.get("/products/{product_id}", response_model=schema.Product)
def read_product(product_id: int, db: Session = Depends(get_db)):
    product = service.get_by_id(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
