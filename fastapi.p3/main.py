from fastapi import FastAPI, Depends
from models import Products
from database import SessionLocal, engine
import sqlalchemy_models
from sqlalchemy_models import Base
from sqlalchemy.orm import Session


app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "welcome"


products = [
    Products(id=1, name="phone", description="budget phone", price=99000, quantity=10),
    Products(id=2, name="laptop", description="gaming laptop", price=120000, quantity=4),
    Products(id=3, name="airpods", description="anc buds", price=5000, quantity=5),
    Products(id=4, name="earphones", description="wired earphones", price=2000, quantity=7)

]

def get_db():
    db = SessionLocal()
    try :
        yield db
    finally:
        db.close()

def init_db():
    db = SessionLocal()
    count = db.query(sqlalchemy_models.Product).count()

    if count ==0:
        for product in products:
            db.add(sqlalchemy_models.Product(**product.model_dump())) #this will give us the dictionary so we we are unpacking it to get keyvalue pairs
        db.commit()
    db.close()


init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(sqlalchemy_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_prod_by_id(id:int, db: Session = Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id==id).first()
    if db_product:
        return db_product
    else:
        return "Product Not Found"
    

@app.post("/product")
def add_prod(product: Products, db: Session = Depends(get_db)):
    db.add(sqlalchemy_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product/{id}")
def update_product(id:int, product:Products, db : Session = Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id == id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.price
        db.commit()
        return "Product updated successfully"
        
    else:
        return "No product"


@app.delete("/product")
def delete_product(id:int, db:Session = Depends(get_db)):
    db_product = db.query(sqlalchemy_models.Product).filter(sqlalchemy_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted Successfully"
    else:
        return "Product not Found"

#SQLAlchemy handles objects & queries in Python, the driver sends them to PostgreSQL.