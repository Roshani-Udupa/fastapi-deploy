from fastapi import APIRouter,Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from schemas import Login, ShowUser
from database import get_db
from sqlalchemy.orm import Session
import models

from hashing import verify_password
from tokens import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
router = APIRouter(prefix='/login', tags=['login'])

@router.post("/")
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid User Email")
    if not verify_password( request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Password")

    access_token = create_access_token(
        data={"sub": user.email}
    )
    return {"access_token": access_token, "token_type": "bearer"}