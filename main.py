from fastapi import FastAPI
from a2wsgi import ASGIMiddleware

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "success", "message": "LinguoBridge esta VIVO"}

# Adaptador para PythonAnywhere
wsgi_app = ASGIMiddleware(app)
