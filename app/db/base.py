# app/db/base.py
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# Importacion de los modelos para Alembic
from app.models.task import Task  # modelo de task
from app.models.user import User  # modelo de usuario