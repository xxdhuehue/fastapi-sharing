

1 create our own virtual environment
   python -m venv your-name
2 activate the venv by runing 
    sourcre /your-name/bin/activate 

3 install your packages 
    fastapi  uvicorn  sqlalchemy  pymysql


4 connect the database
    1 from sqlalchemy import create_engine // create_engine is used to create the connector of db
    2 from sqlalchemy.orm import sessionmaker // sessionmaker is used to excute the query statement

    SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:xxd19900311@localhost:3306/travelmanage"
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)

5 create the schema
    from sqlalchemy.ext.declarative import declarative_base
    from sqlalchemy import Column, Integer, String, Float // Column is used to create sheet field of bd

    Base = declarative_base() // basic base 

    class Product(Base):
        
        __tablename__ =  "product"
        id = Column(Integer, primary_key=True, index= True)
        name = Column(String(50))
        description = Column(String(200))
        price = Column(Float)
        quantity = Column(Integer)

6 define a function to get db 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

7 implments the real CRUD methods
    @app.post("/product")
    def add_product(product: Product,  db: Session = Depends(get_db)):  // we call Depends function to insert the db into the function
        db.add(database_models.Product(**product.model_dump()))
        db.commit()
        return product