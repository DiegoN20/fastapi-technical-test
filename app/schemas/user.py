# app/schemas/user.py
from pydantic import BaseModel

class UserLogin(BaseModel):
    email: str
    password: str