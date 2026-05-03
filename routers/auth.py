from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from database import get_db
from models.user import User
from utils.hashing import hash_password, verify_password
from utils.jwt import create_access_token

router=APIRouter()
class UserCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

@router.post("/register", status_code=201)
def register(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == user.username).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    new_user = User(
        username=user.username,
        hashed_password=hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered successfully"}

@router.post("/login", response_model=Token)
def login(user: UserCreate, db: Session = Depends(get_db)):
    found_user = db.query(User).filter(User.username == user.username).first()
    if not found_user or not verify_password(user.password, found_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return{
        "access_token": create_access_token(found_user.username),
        "token_type": "bearer"
    }