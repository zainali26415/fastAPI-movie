from  fastapi import FastAPI,HTTPException,status,Response ,Depends,APIRouter
from sqlalchemy.orm import Session
from .. import models,schemas,utils
from ..database import get_db

router=APIRouter( prefix='/users',
                 tags=['Users'])
@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.responsiveUser)
def create_users(user:schemas.createUsers,db:Session=Depends(get_db)):
    hash_password=utils.hash(user.password)
    user.password=hash_password
    new_user=models.user(**user.model_dump())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get('/{id}',response_model=schemas.responsiveUser)
def get_user(id:int,db:Session=Depends(get_db)):
    users=db.query(models.user).filter(models.user.id==id).first()
    if not users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id {id} can't be found")
    return users