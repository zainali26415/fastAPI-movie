# from fastapi import FastAPI, Response, status, HTTPException
# from fastapi.params import Body
# from pydantic import BaseModel
# from random import randrange
# app=FastAPI()

# class Post(BaseModel):
#     title:str
#     content:str
#     published: bool =True
#     rating: int = None
# my_post=[{"title":"kabhi khushi  kbhi gum", "content":"family movie", "id":1},
#          {"title": "kabeer singh","content":"emotional movie", "id":2}]

# def find_post(id):
#     for p in my_post:
#         if p['id']== id:
#             return p

# def find_delete(id):
#     for i , p in enumerate(my_post):
#         if p['id']== id:
#             return i

# @app.get('/')
# def root():
#     return{"DATA":"my_post"}

# @app.get('/posts')
# def get_posts():
#     return{"DATA":my_post}

# @app.post("/posts", status_code=status.HTTP_201_CREATED)
# def create_post(posts: Post):
#     post_dict=posts.model_dump()
#     post_dict['id']=randrange(0,10000)
#     my_post.append(post_dict)
#     return{"data":post_dict} 

# @app.get("/posts/latest")
# def get_latest_post():
#     post=my_post[len(my_post)-1]
#     return{ "details": post}

# @app.get('/posts/{id}')
# def  get_post(id: int):
#     one_post=find_post(id)
#     if not one_post:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                              detail= f"post with the id:{id} was not found")
#         # response.status_code=status.HTTP_404_NOT_FOUND
#         # return{'message', f"post with the id:{id} was not found"}
#     return{
#         "post details":one_post}

# @app.delete('/posts/{id}')
# def delete_post(id: int):
#     index = find_delete(id)
#     if index == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with the id:{id} not found")
#     my_post.pop(index)
#     return Response(status_code=status.HTTP_204_NO_CONTENT)

# @app.put('/posts/{id}')
# def update_post(id:int,post:Post):
#     index=find_post(id)
#     if index == None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with the id:{id} not found")
#     post_dict=post.model_dump() 
#     post_dict['id']=id
#     my_post[index]=post_dict
#     return{"message", post_dict}
