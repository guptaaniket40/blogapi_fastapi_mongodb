from fastapi import FastAPI, HTTPException
from app import db
from app.models import Blog
from app.schemas import BlogCreate

app = FastAPI()


@app.get("/")
def home():
    return {"msg": "MongoDB Blog API running"}


# Create Blog
@app.post("/blogs/")
def create_blog(blog: BlogCreate):
    new_blog = Blog(
        title=blog.title,
        content=blog.content,
        author=blog.author
    )
    new_blog.save()
    return {
        "id": str(new_blog.id),
        "title": new_blog.title,
        "content": new_blog.content,
        "author": new_blog.author
    }


# Get All Blogs
@app.get("/blogs/")
def get_blogs():
    blogs = Blog.objects()
    return [
        {
            "id": str(blog.id),
            "title": blog.title,
            "content": blog.content,
            "author": blog.author
        }
        for blog in blogs
    ]


# Get Single Blog
@app.get("/blogs/{id}")
def get_blog(id: str):
    blog = Blog.objects(id=id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Not found")

    return {
        "id": str(blog.id),
        "title": blog.title,
        "content": blog.content,
        "author": blog.author
    }


# Update Blog
@app.put("/blogs/{id}")
def update_blog(id: str, data: BlogCreate):
    blog = Blog.objects(id=id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Not found")

    blog.title = data.title
    blog.content = data.content
    blog.author = data.author
    blog.save()

    return {"msg": "Updated"}


# Delete Blog
@app.delete("/blogs/{id}")
def delete_blog(id: str):
    blog = Blog.objects(id=id).first()

    if not blog:
        raise HTTPException(status_code=404, detail="Not found")

    blog.delete()
    return {"msg": "Deleted"}