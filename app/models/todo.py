from sqlalchemy import Column, Integer, String
from app.databases.db import Base
from pydantic import BaseModel

# SQLAlchemy model (database table)
class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    task = Column(String, index=True)

# Pydantic model for creating todos
class TodoCreate(BaseModel):
    task: str

# Pydantic model for reading todos
class TodoRead(BaseModel):
    id: int
    task: str

    class Config:
        orm_mode = True
