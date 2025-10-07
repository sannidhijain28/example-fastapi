#from typing import Optional, List
#from fastapi.params import Body
#from random import randrange
#from sqlalchemy.orm import Session
#import psycopg2
#from psycopg2.extras import RealDictCursor
#import time

from fastapi import FastAPI #, Response, status, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from . import models #, schemas, utils
from .database import engine #, get_db
from . routers import post, user, auth,vote
from .config import settings


models.Base.metadata.create_all(bind = engine)


origins = ["https://www.google.com"]


app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins= origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
async def root():
    return {"message": "Welcome to my api !"}



#while True:
    #try:
       # conn = psycopg2.connect(host="localhost", database="fastapi", user="pritulpadival", password="1234", cursor_factory=RealDictCursor)
       # cursor = conn.cursor()
        #print("Connection to database was successfull")
       # break
    #except Exception as error:
        #print(f"Database connection falied: {error}")
        #time.sleep(5)


#my_posts = [{"title":"title of post 1","content":"content of post 1","id":1},{"title":"favourite food", "content":"i love pizza","id":2}]


#def find_post(id):
    #for p in my_posts:
       # if p["id"] == id:
           # return p
        
#def find_index_post(id):
    #for i, p in enumerate(my_posts):
        #if p["id"] == id:
            #return i









