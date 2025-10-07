from typing import Literal, Optional
from pydantic import BaseModel, EmailStr
from datetime import datetime


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True


class Userout(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True


class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner:Userout
    
    class Config:
        orm_mode = True



class PostOut(BaseModel):
    Post: Post
    votes: int

    class Config:
        orm_mode = True





class User_create(BaseModel):
    email: EmailStr
    password: str
    


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id:Optional[int] = None


class Vote(BaseModel):
    post_id: int
    dir: Literal[0,1]
    
    