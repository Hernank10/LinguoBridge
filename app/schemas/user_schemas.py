from pydantic import BaseModel, ConfigDict
from typing import Optional

# Lo que el usuario envía al registrarse
class UserCreate(BaseModel):
    username: str
    password: str

# Lo que la API responde al consultar un perfil (sin mostrar la contraseña)
class UserOut(BaseModel):
    id: int
    username: str
    role: str
    current_level: str
    
    model_config = ConfigDict(from_attributes=True)
