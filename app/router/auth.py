from  fastapi import FastAPI,HTTPException,status,Response ,Depends,APIRouter
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..database import get_db
from .. import models,schemas,utils,oauth2

 
router=APIRouter(tags=['login'])

@router.post('/login',response_model=schemas.Token)
def user_login(users_credentials:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user=db.query(models.user).filter(models.user.email==users_credentials.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"Invalid credentials")
    if not utils.verify(users_credentials.password,user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"invalid credentials")
    access_token=oauth2.create_access_token(data={"user_id":user.id})
    return{"access_token":access_token,
           "token_type":"bearer"}

