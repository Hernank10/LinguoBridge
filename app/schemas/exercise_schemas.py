from pydantic import BaseModel

class ExerciseBase(BaseModel):
    title: str
    prompt_es: str
    prompt_en: str
    level_tag: str

class ExerciseOut(ExerciseBase):
    id: int

    class Config:
        from_attributes = True

# Schema para recibir la redacción del estudiante
class WritingSubmission(BaseModel):
    exercise_id: int
    content: str  # El texto que escribió el alumno
