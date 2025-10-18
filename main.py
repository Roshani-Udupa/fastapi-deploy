from fastapi import FastAPI
import models
from database import engine
from routers import blog, user, authentication
models.Base.metadata.create_all(engine)

tags_metadata = [
    {
        "name": "blogs",
        "description": "CRUD operations for blogs",
    },
    {
        "name": "users",
        "description": "CRUD operations for users",
    },
    {
        "name": "login",
        "description": "Login Authentication"
    }
]

app = FastAPI(openapi_tags=tags_metadata)

app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)
