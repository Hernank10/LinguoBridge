from database import SessionLocal, engine
from app.models import user_models as models

# Asegura que las tablas existan antes de insertar
models.Base.metadata.create_all(bind=engine)
db = SessionLocal()

if not db.query(models.WritingExercise).first():
    ex1 = models.WritingExercise(
        title="Presentación Personal",
        prompt_es="Preséntate: nombre, edad y hobbies.",
        prompt_en="Introduce yourself: name, age, and hobbies.",
        level_tag="A1"
    )
    ex2 = models.WritingExercise(
        title="Opinión sobre Tecnología",
        prompt_es="¿Cómo ayuda la IA a aprender idiomas?",
        prompt_en="How does AI help in language learning?",
        level_tag="B2"
    )
    db.add_all([ex1, ex2])
    db.commit()
    print("✅ Datos iniciales cargados en LinguoBridge.")
else:
    print("ℹ️ La base de datos ya contiene información.")
db.close()
