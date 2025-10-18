from fastapi import  status, HTTPException
from schemas import Blog
import models
from sqlalchemy.orm import Session

def get_all(db:Session):
    blogs = db.query(models.Blog).all()
    return blogs

def get_blog_by_id(db:Session, id:int):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"message": "Blog not found"}
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Blog not found")
    return blog

def create(db:Session, request:Blog):
    new_blog = models.Blog(title= request.title, body=request.body, user_id =1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog

def update(db:Session, id:int, request:Blog):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Blog not found")
    blog.title = request.title
    blog.body = request.body
    db.commit()
    db.refresh(blog)
    return blog

def delete(db:Session, id:int):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail="Blog not found")
    db.delete(blog)
    db.commit()