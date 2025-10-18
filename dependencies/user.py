from fastapi import  status,  HTTPException
from schemas import User
import models
from hashing import hash_password
from sqlalchemy.orm import Session

def user_details(id:int, db: Session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

def create(request: User, db: Session):
    new_user = models.User(username = request.username, email = request.email, password = hash_password(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def delete(id:int, db: Session):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
