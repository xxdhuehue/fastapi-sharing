from fastapi import FastAPI, Depends, HTTPException
from models import Product
from database import SessionLocal, engine
import database_models
from sqlalchemy.orm import Session


database_models.Base.metadata.create_all(bind = engine)

    
app = FastAPI()

fruits =  ["apple", "banana", "cherry"]

products = [
    Product(id=1, name="phone", description = "bad", price=10000, quantity=100),
    Product(id=2, name="jwerry", description = "expansive", price=100000, quantity=1000)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def greet():
    return "hello world"

@app.get("/products/{id}")
def get_products(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return "nothing is found"


@app.post("/product")
def  add_product(product: Product,  db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product
    
@app.get("/getAllproducts")
def get_all_products(db: Session = Depends(get_db)):
    products_db = db.query(database_models.Product).all()
    return products_db

@app.put("/product")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated"
    else:
        return "no product"
    
@app.delete("/product/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    
    if db_product:
        db.delete(db_product)
        db.commit()
        return "product deleted"
    else:
        return "product is not exit"
