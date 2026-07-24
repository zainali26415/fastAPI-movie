from typing import List,Optional
from  fastapi import HTTPException,status,Response ,Depends,APIRouter
from .. import models,schemas,oauth2
from sqlalchemy.orm import Session
from sqlalchemy import func
from ..database import get_db

router=APIRouter(prefix='/movies',
                 tags=['Movies'])


@router.get('/',response_model=List[schemas.MovieOut])
# @router.get('/')
def get_movies(db:Session=Depends(get_db),get_current_user:int=Depends(oauth2.get_current_user ),limit:int=15,skip:int=0,search:Optional[str]=""):
    # cursor.execute(""" SELECT * FROM movies""")
    # data=cursor.fetchall()

    # all_movies=db.query(models.Movie).filter(models.Movie.title.contains(search)).limit(limit).offset(skip).all()
    all_movie=db.query(models.Movie,func.count(models.Votes.movie_id).label("votes")).join(
                         models.Votes,models.Votes.movie_id==models.Movie.id,isouter=True).group_by(models.Movie.id).filter(
                        models.Movie.title.contains(search)).limit(limit).offset(skip).all()
    return all_movie



@router.get('/{id}',response_model=schemas.MovieOut)
def get_movie_id(id:int,db:Session=Depends(get_db),get_current_user:int=Depends(oauth2.get_current_user )):
    movie_by_id=db.query(models.Movie,func.count(models.Votes.movie_id).label("votes")).join(
                         models.Votes,models.Votes.movie_id==models.Movie.id,isouter=True).group_by(
                        models.Movie.id).filter(models.Movie.id==id).first()
    if not movie_by_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":f"Movie with id {id} can't be found"})

        
    return movie_by_id


@router.post('/',status_code=status.HTTP_201_CREATED,response_model=schemas.ResponseMovie)
def post_movie(add:schemas.usermovie,db:Session=Depends(get_db),get_current_user:int=Depends(oauth2.get_current_user )):
    # one_movie=add_movie(add.title)
    # if one_movie:
    #     raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Movie Already exist")

    # cursor.execute(""" INSERT  INTO movies(title,genre,year,rating) VALUES (%s,%s,%s,%s) RETURNING *""",(add.title,add.genre,add.year,add.rating))
    # new_movie=cursor.fetchone()
    # conn.commit()
    new_movie=models.Movie(owner_id=get_current_user.id, **add.model_dump())
    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)
    return new_movie


@router.put('/{id}',status_code=status.HTTP_200_OK,response_model=schemas.ResponseMovie)
def update_movie(id:int,add:schemas.usermovie,db:Session=Depends(get_db),get_current_user:int=Depends(oauth2.get_current_user ) ):
    # cursor.execute(""" UPDATE movies SET title=%s,genre=%s,year=%s,rating=%s WHERE id=%s RETURNING * """,(add.title,add.genre,add.year,add.rating,id))
    # updated_movie=cursor.fetchone()
    # conn.commit()
    update_movie=db.query(models.Movie).filter(models.Movie.id==id)
    movie=update_movie.first()
    if movie is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":f"Move with id:{id} can't be updated"})
    if movie.owner_id != get_current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not Authorized to perform requested action")
    update_movie.update(add.model_dump(),synchronize_session=False)
    db.commit()
    return update_movie.first()

@router.delete("/{id}",status_code=status.HTTP_200_OK)
def delete_movie(id:int,db:Session=Depends(get_db),get_current_user:int=Depends(oauth2.get_current_user ) ):
    # delete_movie=delete(id)
    # conn.commit()
    del_movie=db.query(models.Movie).filter(models.Movie.id==id).first()
    if del_movie is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":f"movie with id {id} can't be deleted"})
    if del_movie.owner_id != get_current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail=f"Not Authorized to perform requested action")
    
    db.delete(del_movie)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)