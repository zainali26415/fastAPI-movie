from fastapi import FastAPI ,status,HTTPException
from pydantic import BaseModel

app=FastAPI()
class login(BaseModel):
    user_name:str
    password:str
class update(login):
    new_password:str

users=[{"user_name":" ali zain", "password":'pro1215'},
       {"user_name":" talha", "password":'talha1215'}]

def is_duplicate(new_user):
    for user in users:
        if user['user_name']==new_user.user_name:
            return True
    return False

def is_login(new_user):
    for user in users:
        if user['user_name']==new_user.user_name:
            if user['password']==new_user.password:
                return True
    return False

def to_update(old_user):
    for user in users:
        if user['user_name']== old_user.user_name and user['password']==old_user.password:
        
            return user
    return False

def to_del(user):
    for index,u in enumerate(users):
        if u['user_name']==user.user_name:
            return index
    return None
@app.get('/users')
def get_users():
    return {"data" : users}


@app.post("/users",status_code=status.HTTP_201_CREATED)
def add_users(new_user:login):
    duplicate=is_duplicate(new_user)
    if duplicate:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail={"message":" username is already taken"})
    sign_user=new_user.model_dump()
    users.append(sign_user)
    return {"data":users}

@app.post('/login',status_code=status.HTTP_200_OK)
def login_user(new_user:login):
    login_user=is_login(new_user)
    if login_user:
        return {"message":"user is logged in"}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"message":"username not found"})
    
@app.put("/user",status_code=status.HTTP_200_OK)
def update_user(old_user:update):
    user=to_update(old_user)
    if user is not None:
        user['password']=old_user.new_password
        return user
    else:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    
@app.delete('/user')
def do_delete(user:login):
    delete_user=to_del(user)
    if delete_user is not None:
        users.pop(delete_user)
        return {
    "message": "User deleted successfully"}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail={"message":"username not found"})