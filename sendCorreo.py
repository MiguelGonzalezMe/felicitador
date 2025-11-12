import smtplib
import socket
import os
from dotenv import load_dotenv
from email.message import EmailMessage

#cargar variables de entorno
load_dotenv()
# Obtener la contraseña (token) de las variables de entorno
token = os.getenv("PASSWORD")

remitente= "verdeequipo98@gmail.com"

def enviar_correo(destinatario: str, asunto: str, cuerpo: str, adjuntos: list = None, 
                  servidor_smtp="smtp.gmail.com", puerto=587, usuario= remitente ,contrasena=token):
    """Envía un correo con los datos proporcionados."""
    try:
        # Verificar conexión a Internet
        socket.create_connection(("1.1.1.1", 53), timeout=3)
    except OSError:
        print("No Hay conexión a Internet. Verifica tu red o usa una VPN.")
        return

    msg = EmailMessage()
    msg['From'] = usuario
    msg['To'] = destinatario
    msg['Subject'] = asunto
    msg.set_content(cuerpo)

    # Adjuntar archivos si se proporcionan
    if adjuntos:
        for archivo in adjuntos:
            try:
                with open(archivo, 'rb') as f:
                    contenido = f.read()
                    msg.add_attachment(contenido, maintype='application', subtype='octet-stream', filename=archivo)
            except Exception as e:
                print(f"No se pudo adjuntar el archivo {archivo}: {e}")

    try:
        # Conectar al servidor SMTP
        with smtplib.SMTP(servidor_smtp, puerto) as servidor:
            servidor.starttls()
            servidor.login(usuario, contrasena)
            servidor.send_message(msg)
            print("✅")
    except smtplib.SMTPAuthenticationError:
        print("Error de autenticación. Verifica tu usuario y contraseña.")
    except smtplib.SMTPConnectError as e:
        print(f"Error de conexión SMTP: {e}")
    except smtplib.SMTPException as e:
        print(f"Error al enviar el correo: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")
        