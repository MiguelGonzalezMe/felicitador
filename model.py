from sqlalchemy import Column, Integer, String, Date, Float
from database import Base

class Profesor(Base):
    __tablename__ = "profesores"
    matricula = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    apellidos = Column(String(150))
    fecha_nacimiento = Column(Date)
    email = Column(String(100))
    total_Reconocimientos = Column(Integer)
    calificacion = Column(Float)