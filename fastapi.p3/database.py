from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


db_url = "postgresql://postgres:lbsnaa9899@localhost:5000/fastapidb1"
engine = create_engine(db_url) #connection to db
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #creating an object sessionmaker class for creating a sesssion