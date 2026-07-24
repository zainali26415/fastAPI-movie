from  fastapi import HTTPException,status,Response ,Depends,APIRouter
from ..import schemas,database,models,oauth2
from sqlalchemy.orm import Session


router=APIRouter(prefix="/vote",
                 tags=["Vote"])


@router.post("/",status_code=status.HTTP_201_CREATED )
def vote(vote:schemas.Vote,db:Session=Depends(database.get_db),current_user:int=Depends(oauth2.get_current_user)):
    movie=db.query(models.Movie).filter(models.Movie.id==vote.movie_id).first()
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"movie with {vote.movie_id} dosn't exist")
    vote_query=db.query(models.Votes).filter(models.Votes.movie_id==vote.movie_id,models.Votes.user_id==current_user.id)
    found_vote=vote_query.first()
    if vote.vote_dir==1:
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user {current_user.id} has already voted on the post {vote.movie_id}")
        new_vote=models.Votes(movie_id=vote.movie_id,user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return{"message":"successfully added vote "}
    else:
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="vote doesn't exist")
        vote_query.delete(synchronize_session=False)
        db.commit()
        return{"message":"successfully deleted vote"}