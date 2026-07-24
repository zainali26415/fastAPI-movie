from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from psycopg2.extras import RealDictCursor
import psycopg2
import time
from .config import setting


SQLALCHEMY_DATABASE_URL=f'postgresql+psycopg2://{setting.database_username}:{setting.database_password}@{setting.database_hostname}:{setting.database_port}/{setting.database_name}'

engine=create_engine(SQLALCHEMY_DATABASE_URL)

session_local=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base=declarative_base()

def get_db():
    db=session_local()
    try:
        yield db
    finally:
        db.close()

while True:
    try:
        conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password=1214,cursor_factory=RealDictCursor)
        cursor=conn.cursor()
        print("database connection is established")
        break
    except Exception as error:
        print("connection to database failed")
        print("error:",error)
        time.sleep(2) 