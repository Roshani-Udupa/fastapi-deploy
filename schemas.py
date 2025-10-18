from pydantic import BaseModel, Field
from typing import Optional, List
import warnings
warnings.filterwarnings("ignore")

class BlogBase(BaseModel):
    title: str = Field(None, max_length=50)
    body: str

class Blog(BlogBase):
    class Config:
        orm_mode = True

class User(BaseModel):
    username: str= Field(None, max_length=50)
    email: str
    password: str

class ShowUser(BaseModel):
    username:str
    email:str
    blogs: List[Blog] =[]
    class Config:
        orm_mode = True

class ShowBlog(Blog):
    creator:ShowUser
    class Config:
        orm_mode = True

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: str | None = None