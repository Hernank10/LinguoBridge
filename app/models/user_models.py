from sqlalchemy import Column, Integer, String, Text, Float, Boolean, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="estudiante")
    current_level = Column(String, default="A1")

class WritingExercise(Base):
    __tablename__ = "writing_exercises"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100))
    prompt_es = Column(Text)
    prompt_en = Column(Text)
    level_tag = Column(String(10))
