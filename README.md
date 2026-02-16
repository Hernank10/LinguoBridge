# 🌉 LinguoBridge API

Plataforma bilingüe de redacción asistida por IA.

## 🚀 Arquitectura
- **app/models**: Persistencia de datos (SQLAlchemy).
- **app/schemas**: Validación de datos (Pydantic).
- **app/routers**: Endpoints modulares (Auth, Contenido).
- **app/services**: Lógica de negocio y motor de IA.
- **static**: Frontend minimalista y activos.
- **uploads**: Materiales de estudio y e-books

**LinguoBridge** es una plataforma avanzada de aprendizaje bilingüe (Castellano-Inglés) diseñada para mejorar la redacción y gramática mediante el uso de **FastAPI** e Inteligencia Artificial.

## 🚀 Características Principales

- **Arquitectura Modular:** Dividida en módulos de Autenticación, Ejercicios, Biblioteca y Motor de IA.
- **Traducción Asistida:** Integración con servicios de análisis gramatical para feedback en tiempo real.
- **Pruebas Adaptativas:** Motor de IA que ajusta la dificultad según el progreso del estudiante.
- **Interfaz Moderna:** Preparada para integrarse con un frontend en React.
- **Despliegue Optimizado:** Configurada específicamente para funcionar en entornos WSGI como PythonAnywhere.

## 🛠️ Tecnologías Utilizadas

* **Backend:** [FastAPI](https://fastapi.tiangolo.com/) (Python 3.11+)
* **Base de Datos:** SQLAlchemy con soporte para SQLite/PostgreSQL.
* **Adaptador de Servidor:** [a2wsgi](https://github.com/abersheeran/a2wsgi) (Para compatibilidad WSGI).
* **Documentación:** Swagger UI (disponible en \`/docs\`).

## 💻 Instalación y Uso Local (Codespaces)

1.  **Clonar el repositorio:**
    \`\`\`bash
    git clone https://github.com/Hernank10/LinguoBridge.git
    cd LinguoBridge
    \`\`\`

2.  **Configurar el entorno virtual:**
    \`\`\`bash
    python -m venv venv
    source venv/bin/activate
    \`\`\`

3.  **Instalar dependencias:**
    \`\`\`bash
    pip install -r requirements.txt
    \`\`\`

4.  **Inicializar la base de datos (Seed):**
    \`\`\`bash
    python seed.py
    \`\`\`

5.  **Ejecutar el servidor de desarrollo:**
    \`\`\`bash
    uvicorn main:app --reload
    \`\`\`

## 🌐 Estructura del Proyecto

\`\`\`text
LinguoBridge/
├── main.py              # Punto de entrada y adaptador WSGI
├── database.py          # Configuración de SQLAlchemy
├── models.py            # Modelos de tablas de base de datos
├── seed.py              # Script para datos iniciales
├── static/              # Archivos frontend (HTML/CSS/JS)
├── data/                # Almacenamiento de base de datos local
└── .devcontainer/       # Configuración para GitHub Codespaces
\`\`\`

## ✒️ Autor

* **Hernán** - [Hernank10](https://github.com/Hernank10)

---
*Este proyecto es parte de una iniciativa de educación bilingüe impulsada por tecnología asíncrona.*

