from fastapi import  Depends, status, APIRouter
from schemas import User, ShowUser
from database import  get_db
from sqlalchemy.orm import Session
from dependencies.user import user_details, create, delete

router = APIRouter(prefix="/user", tags=["users"])

@router.get("/{id}", status_code=status.HTTP_200_OK, response_model=ShowUser)
def get_user_details(id:int, db: Session = Depends(get_db)):
   return user_details(id, db)

@router.post("/", status_code=status.HTTP_201_CREATED,response_model=ShowUser)
def create_user(request: User, db: Session = Depends(get_db)):
    return create(request, db)

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_user(id:int, db: Session = Depends(get_db)):
    return delete(id, db)
