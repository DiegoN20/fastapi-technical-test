from fastapi import FastAPI
from app.api import tasks, auth

app = FastAPI(title="Technical Test API")

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(tasks.router, prefix="/tasks", tags=["tasks"])