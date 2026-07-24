from pydantic import BaseModel,EmailStr,ConfigDict,Field
from datetime import datetime
from typing import Optional,Annotated
class movie(BaseModel):
    title:str
    genre:str
    year:int
    rating:float

class usermovie(movie):
    pass
class responsiveUser(BaseModel):
    id:int
    email:EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
class ResponseMovie(BaseModel):
    title:str
    genre:str
    year:int
    rating:float
    owner_id:int
    owner:responsiveUser
    model_config = ConfigDict(from_attributes=True)



class createUsers(BaseModel):
    email:EmailStr
    password:str

class responsiveUser(BaseModel):
    id:int
    email:EmailStr
    created_at: datetime


class userlogin(BaseModel):
    email: EmailStr
    password:str


class Token(BaseModel):
    access_token:str
    token_type:str

class Token_data(BaseModel):
    id: Optional[int]=None


class Vote(BaseModel):
    movie_id:int
    vote_dir:Annotated[int,Field(ge=0,le=1)]

class MovieOut(BaseModel):
    Movie: ResponseMovie
    votes: int

    model_config = ConfigDict(from_attributes=True) 

