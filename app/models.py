from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql.expression import text
from .database import Base
from sqlalchemy import Column,Integer,String,Float ,ForeignKey
class Movie(Base):
    __tablename__=  "movies"

    id=Column(Integer,primary_key=True,nullable=False)
    title=Column(String,nullable=False)
    genre=Column(String,nullable=False)
    year=Column(Integer,nullable=False)
    rating=Column(Float,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))
    owner_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    owner= relationship("user")

class user(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False,server_default=text("now()"))

class Votes(Base):
    __tablename__="votes"
    user_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    movie_id=Column(Integer,ForeignKey("movies.id",ondelete="CASCADE"),primary_key=True)



