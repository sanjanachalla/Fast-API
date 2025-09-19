from fastapi import FastAPI , Depends, HTTPException, Request
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from models import User
from schemas import UserCreate, UserResponse, UserBase
from database import Base
from typing import List

#this creates table in db
Base.metadata.create_all(bind=engine)


app = FastAPI()



#dependency for getting db session to interact with database
def get_db():
    db=SessionLocal()
    try :
        yield db
    finally:
        db.close()

# GET all users
@app.get("/users", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return users

from sqlalchemy import and_, or_

@app.get("/search")
def search_users(username:str="", email:str="", search:str="", db: Session = Depends(get_db)):
    if search:
        users = db.query(User).filter(User.name.ilike(f"%{search}%")).all()
        return users
    if username and email:
        users = db.query(User).filter(User.name == username, User.email == email).all()
        return users
    if username:
        users = db.query(User).filter(User.name == username).all()
        return users
    if email:
        users = db.query(User).filter( User.email == email).all()
        return users
    return []


#  Adding new user
@app.post("/usercreate")
def create_user(userinfo:UserBase, db: Session = Depends(get_db)):
    # print("name", name)
    print(userinfo.name)
    if userinfo.search:
        users = db.query(User).filter(User.name.ilike(f"%{userinfo.search}%")).all()
        return users
    return userinfo
    # checking if user exists
    
   
    # if db_user:
    #     return {"User already exists"}
    # new_user = User(name=userinfo.name, email=userinfo.email)
    # db.add(new_user)
    # db.commit()
    # db.refresh(new_user)
    # return "new_user"

@app.get("/users", response_model=List[UserResponse])
def user_operations(user: UserBase, db: Session = Depends(get_db)):
    if user.search:
        db_user = db.query(User).filter(User.name.like(f"%{user.search}%")).all()
        return db_user
