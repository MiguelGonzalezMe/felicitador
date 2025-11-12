from pydantic import BaseModel
from datetime import date

class ProfesorBase(BaseModel):
    nombre: str
    apellidos: str
    fecha_nacimiento: date
    email: str
    total_Reconocimientos: int
    calificacion: float

class ProfesorCreate(ProfesorBase):
    matricula: int

class ProfesorUpdate(ProfesorBase):
    pass

class ProfesorResponse(ProfesorCreate):
    class Config:
        orm_mode = True