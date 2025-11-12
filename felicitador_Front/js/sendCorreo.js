API_URL= 'http://127.0.0.1:8000/enviar_correo_profesor/'
const urlParams = new URLSearchParams(window.location.search);
const m = urlParams.get('matricula');
const mensajeEnvio = document.getElementById('mensaje-enviado');
const formularioEnvio = document.getElementById('correoForm');


// Función para mostrar mensajes al usuario
function mostrarMensaje(elemento, mensaje, tipo) {
    elemento.textContent = mensaje;
    elemento.className = `mensaje ${tipo}`;
    setTimeout(() => {
        elemento.textContent = '';
        elemento.className = 'mensaje';
    }, 3000);
}


document.getElementById('matricula').value = m;
// Capturar el formulario
const formulario = document.getElementById("correoForm");

// Escuchar el evento de envío
formulario.addEventListener("submit", async (event) => {
    event.preventDefault(); // Evitar recarga de la página

    // Obtener los valores de los campos
    const cuerpo = document.getElementById("cuerpo").value.trim();
    // Validar que no esté vacío
    if (cuerpo === "") {
        alert("El campo no puede estar vacío.");
        return; // Detiene la ejecución para evitar la solicitud a la API
    }


    try {
        // Enviar la solicitud a la API
        const response = await fetch(`${API_URL}${m}/${cuerpo}`, {
            method: "POST",
            
            
        });

        // Procesar la respuesta de la API
        const data = await response.json();
        if (response.ok) {
            formularioEnvio.reset()
            mostrarMensaje(mensajeEnvio, 'Mensaje enviado exitosamente✅', 'exito');
            setTimeout(() => {
                window.location.href = '/felicitador/felicitador_Front/homePage.html';

            }, 3000); // Espera 3 segundos antes de ejecutar el código dentro
            
        } else {
            document.getElementById("mensaje-enviado").innerText = `Error: ${data.detail}`;
        }
    } catch (error) {
        document.getElementById("mensaje-enviado").innerText = `Error de conexión: ${error.message}`;
    }
});
