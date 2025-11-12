from datetime import datetime
import time
import fitz
from sqlalchemy import create_engine, Column, Integer, String, Float, Date
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sendCorreo import enviar_correo

enviados= []
buenaCalificacion= []
#######################################################################funcion felictador automatico
def felicitador():
    cumpleaneros= False
    felicitados_Calificacion=False
    # Configuración de la conexión
    DATABASE_URL = "mysql+pymysql://root:1234@localhost/felicitador"
    engine = create_engine(DATABASE_URL)

    # Crear una sesión
    Session = sessionmaker(bind=engine)
    session = Session()

    # Definición de la tabla profesores
    Base = declarative_base()

    class Profesor(Base):
        __tablename__ = "profesores"
        matricula = Column(Integer, primary_key=True, index=True)
        nombre = Column(String(100))
        apellidos = Column(String(150))
        fecha_nacimiento = Column(Date)
        email = Column(String(100))
        total_Reconocimientos = Column(Integer)
        calificacion = Column(Float)

    # Consulta para obtener nombres y fechas de nacimiento
    profesores = session.query(Profesor.nombre, Profesor.fecha_nacimiento, Profesor.email, Profesor.matricula, Profesor.calificacion).all()

    # Almacenar los resultados de los cumpleaños en un diccionario
    cumpleanios = {profesor.nombre: (profesor.fecha_nacimiento.day, profesor.fecha_nacimiento.month, profesor.email, profesor.matricula) for profesor in profesores}

    # Almacenar los resultados de las calificaciones en un diccionario
    grades = {profesor.nombre: (profesor.calificacion, profesor.email, profesor.matricula) for profesor in profesores}
    
    # Cerrar sesión
    
    
    #Diccionario para los meses segun el numero de mes
    meses = {
    1: "Enero",
    2: "Febrero",
    3: "Marzo",
    4: "Abril",
    5: "Mayo",
    6: "Junio",
    7: "Julio",
    8: "Agosto",
    9: "Septiembre",
    10: "Octubre",
    11: "Noviembre",
    12: "Diciembre"
    }
    
    # Obtener la fecha actual
    hoy = datetime.today()
    dia_actual = hoy.day
    mes_actual = hoy.month
    
    for nombre, (calificacion, email, matricula) in grades.items():
        if (4.0<= calificacion < 4.5) and matricula not in buenaCalificacion:
            buenaCalificacion.append(matricula)
            felicitados_Calificacion= True
            #Abrir el PDF existente con formato de felicitacion
            pdf = fitz.open('C:/felicitador/pdfs_base/felicitacion_califi.pdf')
            pagina = pdf[0]
            pagina.insert_text((150, 200), f'Profesor: {nombre}', fontname="cour", fontsize=25, color=(0, 0, 0))      
            pagina.insert_text((590, 320), 'EXCELENTE', fontname="cour", fontsize=25, color=(0, 0, 0))      
            pagina.insert_text((770, 415), f'{calificacion}', fontname="cour", fontsize=25, color=(0, 0, 0))
            pdf.save(f'C:/felicitador/pdfs_creados/calif_excelente_{nombre}.pdf')
            pdf.close()
            print("Creando PDF...")
            time.sleep(2)              
            enviar_correo(
                    destinatario=email,
                    asunto="Felicitacion por desempeño EXCELENTE",
                    cuerpo="Felicitación Automática del equipo VERDE",
                    adjuntos=[f"C:\\felicitador\\pdfs_creados\\calif_excelente_{nombre}.pdf"])
            print(f"Correo enviado exitosamente a {nombre}: Calificacion Excelente")
            print(email)    
            print("Matriculas de profes a las que ya se envio correo de calificacion hoy: ", buenaCalificacion)
            prof = session.query(Profesor).filter(Profesor.matricula == matricula).first()
            totalR = prof.total_Reconocimientos
            profesor_a_actualizar = session.query(Profesor).filter_by(matricula= matricula).first()
            if profesor_a_actualizar:
                profesor_a_actualizar.total_Reconocimientos = totalR + 1
                session.commit()

            
            
            
        if calificacion >= 4.5 and matricula not in buenaCalificacion:
            buenaCalificacion.append(matricula)
            felicitados_Calificacion= True
            #Abrir el PDF existente con formato de felicitacion
            pdf = fitz.open('C:/felicitador/pdfs_base/felicitacion_califi.pdf')
            pagina = pdf[0]
            pagina.insert_text((150, 200), f'Profesor: {nombre}', fontname="cour", fontsize=25, color=(0, 0, 0))      
            pagina.insert_text((590, 320), 'SOBRESALIENTE', fontname="cour", fontsize=25, color=(0, 0, 0))      
            pagina.insert_text((770, 415), f'{calificacion}', fontname="cour", fontsize=25, color=(0, 0, 0))
            pdf.save(f'C:/felicitador/pdfs_creados/calif_sobresaliente_{nombre}.pdf')
            pdf.close()
            print("Creando PDF...")
            time.sleep(2)              
            enviar_correo(
                    destinatario=email,
                    asunto="Felicitacion por desempeño Sobresaliente",
                    cuerpo="Felicitación Automática del equipo VERDE",
                    adjuntos=[f"C:\\felicitador\\pdfs_creados\\calif_sobresaliente_{nombre}.pdf"])
            print(f"Correo enviado exitosamente a {nombre}: Calificacion Sobresaliente")
            print(email)    
            print("Matriculas de profes a las que ya se envio correo de calificacion hoy: ", buenaCalificacion)
            prof = session.query(Profesor).filter(Profesor.matricula == matricula).first()
            totalR = prof.total_Reconocimientos
            profesor_a_actualizar = session.query(Profesor).filter_by(matricula = matricula).first()
            if profesor_a_actualizar:
                profesor_a_actualizar.total_Reconocimientos = totalR + 1
                session.commit()
                  
        else: 
            continue
        if matricula in buenaCalificacion:
            print(f">>Hoy {dia_actual} de {meses[mes_actual]} ya se ha enviado la felicitación de calificacion a {nombre}")
            
    session.close()
            
    # Verificar si hoy es el cumpleaños de alguien
    for nombre, (dia, mes, email, matricula) in cumpleanios.items():
        if dia == dia_actual and mes == mes_actual and matricula not in enviados:
            cumpleaneros= True
            enviados.append(matricula)
            #Abrir el PDF existente con formato de felicitacion
            pdf = fitz.open('C:/felicitador/pdfs_base/FelizCumple.pdf')
            #ver width and height del pdf
            #w, h = pagina.rect.width, pagina.rect.height
            #print(w, h)
            ##Comenzar a editar el PDF
            # Seleccionar la página (ejemplo: página 1)
            pagina = pdf[0]
            pagina.insert_text((60, 155), f' Hola,\n Prof. {nombre}\n\n\n  {dia_actual}-{meses[mes_actual]}-2025', fontname="cour", fontsize=17, color=(0, 0, 0))          
            pagina.insert_text((100, 730), 'Atentamente: "EL RECTOR"', fontname="cour", fontsize=14, color=(0, 0, 0))
            pdf.save(f'C:/felicitador/pdfs_creados/FelizCumple_{nombre}.pdf')
            pdf.close()
            print("Creando PDF...")
            time.sleep(2)              
            enviar_correo(
                    destinatario=email,
                    asunto="Feliz Cumpleaños by Felicitador Automatico",
                    cuerpo="Felicitación Automática del equipo VERDE",
                    adjuntos=[f"C:\\felicitador\\pdfs_creados\\FelizCumple_{nombre}.pdf"])
            print(f"Correo enviado exitosamente a {nombre}: Cumpleaños")
            print(email)    
            print("Matriculas de profes a las que ya se envio correo de cumpleaños hoy: ", enviados)
            #cumpleaneros= False
            
        else: 
            continue
        if matricula in enviados:
            print(f">>Hoy {dia_actual} de {meses[mes_actual]} ya se ha enviado la felicitación de cumpleaños a {nombre}")
    
    if cumpleaneros== False:
        print("No hay cumpleañeros")
    if felicitados_Calificacion== False:
        print("No hay buenas calificaciones") 
