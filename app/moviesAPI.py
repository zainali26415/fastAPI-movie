from fastapi import FastAPI
from . import models
from .database import engine
from .router import users , movies,auth,votes
from .config import setting
from fastapi.middleware.cors import CORSMiddleware
# models.Base.metadata.create_all(bind=engine)
app=FastAPI()
origins=['https://www.google.com']

app.middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(users.router)
app.include_router(movies.router)
app.include_router(auth.router)
app.include_router(votes.router)