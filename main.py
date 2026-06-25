from fastapi import Depends , FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session

app = FastAPI()

# allow frontend served from localhost to call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/path")
def greet():
    return "Welcome to Avanish World"

products = [
    Product(id=1, name="phone" , description="budget phone" , price=99 , quantity=10),
    Product(id=2, name="laptop" , description="budget phone" , price=99 , quantity=10),
    Product(id=3, name="earphone" , description="budget phone" , price=99 , quantity=10),
    Product(id=4, name="Table" , description="budget phone" , price=99 , quantity=10)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count  = db.query(database_models.Product).count

    if count ==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
    
    db.commit()

init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id: int , db: Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product
    return "product Not found"

@app.post("/product")
def add_product(product: Product , db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/product")
def update_product(id: int , product: Product , db: Session = Depends(get_db)):
    
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db_product.name = product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product updated"
    else:
        return "Product not found"

@app.delete("/product")
def delete_product(id: int , db: Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        
    else:
        return "Product not found"