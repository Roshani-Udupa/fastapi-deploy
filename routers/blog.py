from fastapi import APIRouter
from fastapi import  Depends, status, Response
from schemas import Blog, ShowBlog
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from dependencies.blog import get_all, get_blog_by_id, create, update, delete
from outh2 import get_current_user
import schemas
router= APIRouter( prefix='/blog',tags=["blogs"])

@router.get( "/", status_code=status.HTTP_200_OK, response_model=List[ShowBlog])
def get_all_blogs(db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    return get_all(db)

@router.get("/{id}",status_code=status.HTTP_200_OK ,response_model = ShowBlog)
def get_blog_id(id:int, response: Response, db: Session = Depends(get_db),current_user: schemas.User = Depends(get_current_user)):
    return get_blog_by_id(db, id)
    
@router.post("/",status_code= status.HTTP_201_CREATED)
def create_blog(request:Blog, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    return create(db,request)

@router.put("/{id}", status_code = status.HTTP_202_ACCEPTED)
def update_blog(id:int,request:Blog, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    return update(db, id, request)

@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_blog(id:int, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    return delete(db, id)