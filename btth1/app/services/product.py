from sqlalchemy.orm import Session
from app.models.product import Product as ProductModel
from app.schemas.product import ProductCreate


def get_all(db: Session):
    return db.query(ProductModel).all()


def get_by_id(db: Session, product_id: int):
    return db.query(ProductModel).filter(ProductModel.id == product_id).first()


def create(db: Session, product: ProductCreate):
    db_product = ProductModel(name=product.name, price=product.price)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product
