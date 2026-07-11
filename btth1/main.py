from fastapi import FastAPI
from app.routers import product as product_router
from app.database import engine, Base

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(product_router.router)
