#py -m venv env
#env/Scripts/Activate
#pip install fastapi, uvicorn, sqlalchemy, pymysql
#pip install pyMuPDF
#pip install dotenv
####uvicorn main:app --reload ##Lanzar el programa/ levantar el servidor
from fastapi import FastAPI, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from typing import List
import model
import schemas
from database import SessionLocal, engine, Base
from fastapi.middleware.cors import CORSMiddleware
import FelicitadorAutom
from sendCorreo import enviar_correo


#########################################
# Crear las tablas si no existen
Base.metadata.create_all(bind=engine)
app = FastAPI()


print("Hola mundo, ¡Servidor funcionando!")

#Permite que el frontend (incluso si está en otro origen, como archivo HTML local) pueda hacer solicitudes a la API sin que el navegador bloquee nada.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependencia para obtener la sesión de base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
####Buscar y enviar felicitacion si hay cumpleañeros HOY al iniciar la app
FelicitadorAutom.felicitador()


#######endpoint para enviar un correo privado
@app.post("/enviar_correo_profesor/{mat}/{corr}")
def enviar_correo_profesor(
    mat: int,
    corr: str,
    db: Session = Depends(get_db)
):
    print(f"Datos recibidos: matricula={mat}, cuerpo={corr}")
    # Buscar al profesor en la base de datos
    profesor = db.query(model.Profesor).filter(model.Profesor.matricula == mat).first()
    if not profesor:
        raise HTTPException(status_code=404, detail="Profesor no encontrado")

    # Construir el asunto del correo 
    asunto = f"Mensaje de El Rector para ti: {profesor.nombre}"

    # Llamar al método para enviar el correo
    try:
        enviar_correo(
            destinatario=profesor.email,
            asunto=asunto,
            cuerpo=corr,
            adjuntos=[]
        )
        return {"mensaje": "Correo enviado exitosamente"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al enviar el correo: {e}")


#######endpioint para crear un profesor
@app.post("/profesores/", response_model=schemas.ProfesorResponse)
def crear_profesor(profesor: schemas.ProfesorCreate, db: Session = Depends(get_db)):
    db_profesor = db.query(model.Profesor).filter(model.Profesor.matricula == profesor.matricula).first()
    if db_profesor:
        raise HTTPException(status_code=400, detail="La matrícula ya existe")
    nuevo = model.Profesor(**profesor.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    FelicitadorAutom.felicitador()
    return nuevo

#########endpoint para consultar todos los profesores
@app.get("/profesores/", response_model=List[schemas.ProfesorResponse])
def obtener_profesores(db: Session = Depends(get_db)):
    return db.query(model.Profesor).all()

########endpoint para consultar un profesor
@app.get("/profesores/{matricula}", response_model=schemas.ProfesorResponse)
def obtener_profesor(matricula: int, db: Session = Depends(get_db)):
    profesor = db.query(model.Profesor).filter(model.Profesor.matricula == matricula).first()
    if profesor is None:
        raise HTTPException(status_code=404, detail="Profesor no encontrado")
    return profesor

##########endpoint para actualizar un profesor
@app.put("/profesores/{matricula}", response_model=schemas.ProfesorResponse)
def actualizar_profesor(matricula: int, datos: schemas.ProfesorUpdate, db: Session = Depends(get_db)):
    profesor = db.query(model.Profesor).filter(model.Profesor.matricula == matricula).first()
    if profesor is None:
        raise HTTPException(status_code=404, detail="Profesor no encontrado")
    for key, value in datos.dict().items():
        setattr(profesor, key, value)
    db.commit()
    db.refresh(profesor)
    FelicitadorAutom.felicitador()
    return profesor 
    

#########endpoint para eliminar profesor
@app.delete("/profesores/{matricula}")
def eliminar_profesor(matricula: int, db: Session = Depends(get_db)):
    profesor = db.query(model.Profesor).filter(model.Profesor.matricula == matricula).first()
    if profesor is None:
        raise HTTPException(status_code=404, detail="Profesor no encontrado")
    db.delete(profesor)
    db.commit()
    return {"ok": True, "mensaje": "Profesor eliminado"}
