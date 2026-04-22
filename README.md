# BlogAPI (FastAPI + MongoDB)

Simple Blog API using FastAPI and MongoDB with CRUD operations.

## Features
- Create, Read, Update, Delete Blogs
- MongoDB Integration

## Tech Stack
FastAPI, MongoDB, Pydantic, Uvicorn

## Setup
pip install -r requirements.txt
uvicorn app.main:app --reload

## Endpoints
POST   /blogs/
GET    /blogs/
GET    /blogs/{id}
PUT    /blogs/{id}
DELETE /blogs/{id}

## Docs
http://127.0.0.1:8000/docs

## Author
Aniket Gupta
