const API_URL = 'http://127.0.0.1:8000/profesores/';
const tablaProfesores = document.getElementById('tabla-profesores').getElementsByTagName('tbody')[0];
const formularioCrear = document.getElementById('form-crear-profesor');
const mensajeCreacion = document.getElementById('mensaje-creacion');
const formularioEditar = document.getElementById('form-editar-profesor');
const mensajeEdicion = document.getElementById('mensaje-edicion');
const formularioEditarDiv = document.getElementById('formulario-editar');
const listaProfesoresDiv = document.getElementById('lista-profesores');
const cancelarEdicionBtn = document.getElementById('cancelar-edicion');
const enviarEmail = document.getElementById('enviar-email');
const ocultarBtn = document.getElementById('ocultarBtn');

const oculta=false;

let profesorSeleccionado = null;

// Función para mostrar mensajes al usuario
function mostrarMensaje(elemento, mensaje, tipo) {
    elemento.textContent = mensaje;
    elemento.className = `mensaje ${tipo}`;
    setTimeout(() => {
        elemento.textContent = '';
        elemento.className = 'mensaje';
    }, 3000);
}

// Función para obtener la lista de profesores
async function obtenerProfesores() {
    try {
        const response = await fetch(API_URL);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const data = await response.json();
        actualizarTabla(data);
    } catch (error) {
        console.error('Error al obtener profesores:', error);
        mostrarMensaje(document.getElementById('mensaje-listado'), 'Error al cargar la lista de profesores.', 'error');
    }
}

// Función para actualizar la tabla de profesores
function actualizarTabla(profesores) {
    tablaProfesores.innerHTML = ''; // Limpiar la tabla
    profesores.forEach(profesor => {
        const row = tablaProfesores.insertRow();
        row.insertCell().textContent = profesor.matricula;
        row.insertCell().textContent = profesor.nombre;
        row.insertCell().textContent = profesor.apellidos;
        row.insertCell().textContent = profesor.fecha_nacimiento;
        row.insertCell().textContent = profesor.email;
        row.insertCell().textContent = profesor.total_Reconocimientos;
        row.insertCell().textContent = profesor.calificacion;

        const accionesCell = row.insertCell();
        const editarBtn = document.createElement('button');
        editarBtn.textContent = '✏️Editar';
        editarBtn.addEventListener('click', () => mostrarFormularioEditar(profesor.matricula));
        accionesCell.appendChild(editarBtn);

        const eliminarBtn = document.createElement('button');
        eliminarBtn.textContent = '❌Eliminar';
        eliminarBtn.addEventListener('click', () => eliminarProfesor(profesor.matricula));
        accionesCell.appendChild(eliminarBtn);

        const enviarBtn = document.createElement('button');        
        enviarBtn.textContent = '✉️Enviar Correo';
        accionesCell.appendChild(enviarBtn);
        enviarBtn.addEventListener('click', () => {
        window.location.href = `/felicitador/felicitador_Front/enviarEmail.html?matricula=${profesor.matricula}`;
        });
             

    });
}


// Función para crear un nuevo profesor
formularioCrear.addEventListener('submit', async (event) => {
    event.preventDefault();
    const matricula = parseInt(document.getElementById('matricula').value);
    const nombre = document.getElementById('nombre').value;
    const apellidos = document.getElementById('apellidos').value;
    const fecha_nacimiento = document.getElementById('fecha_nacimiento').value;
    const email = document.getElementById('email').value;
    const total_Reconocimientos = parseInt(document.getElementById('total_reconocimientos').value);
    const calificacion = parseFloat(document.getElementById('calificacion').value);

    const nuevoProfesor = {
        matricula: matricula,
        nombre: nombre,
        apellidos: apellidos,
        fecha_nacimiento: fecha_nacimiento,
        email: email,
        total_Reconocimientos: total_Reconocimientos,
        calificacion: calificacion
    };

    try {
        const response = await fetch(API_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(nuevoProfesor),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        mostrarMensaje(mensajeCreacion, 'Profesor creado exitosamente.', 'exito');
        formularioCrear.reset();
        obtenerProfesores(); // Recargar la lista de profesores
        //alert("Profesor agregado a la BD");
    } catch (error) {
        console.error('Error al crear profesor:', error);
        mostrarMensaje(mensajeCreacion, 'Error al crear el profesor.', 'error');
    }
});

// Función para mostrar el formulario de edición y cargar los datos del profesor
async function mostrarFormularioEditar(matricula) {
    try {
        const response = await fetch(`${API_URL}${matricula}`);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        const profesor = await response.json();
        profesorSeleccionado = profesor.matricula;

        document.getElementById('editar-matricula').value = profesor.matricula;
        document.getElementById('editar-nombre').value = profesor.nombre;
        document.getElementById('editar-apellidos').value = profesor.apellidos;
        document.getElementById('editar-fecha_nacimiento').value = profesor.fecha_nacimiento;
        document.getElementById('editar-email').value = profesor.email;
        document.getElementById('editar-total_reconocimientos').value = profesor.total_Reconocimientos;
        document.getElementById('editar-calificacion').value = profesor.calificacion;

        formularioEditarDiv.style.display = 'block';
        listaProfesoresDiv.style.display = 'none';
        formularioCrear.style.display = 'none';
    } catch (error) {
        console.error('Error al obtener profesor para editar:', error);
        mostrarMensaje(document.getElementById('mensaje-listado'), 'Error al cargar los datos del profesor para editar.', 'error');
    }
}

// Función para guardar los cambios del profesor editado
formularioEditar.addEventListener('submit', async (event) => {
    event.preventDefault();
    const matriculaOriginal = profesorSeleccionado;
    const matriculaNueva = parseInt(document.getElementById('editar-matricula').value);
    const nombre = document.getElementById('editar-nombre').value;
    const apellidos = document.getElementById('editar-apellidos').value;
    const fecha_nacimiento = document.getElementById('editar-fecha_nacimiento').value;
    const email = document.getElementById('editar-email').value;
    const total_Reconocimientos = parseInt(document.getElementById('editar-total_reconocimientos').value);
    const calificacion = parseFloat(document.getElementById('editar-calificacion').value);

    const profesorActualizado = {
        matricula: matriculaNueva,
        nombre: nombre,
        apellidos: apellidos,
        fecha_nacimiento: fecha_nacimiento,
        email: email,
        total_Reconocimientos: total_Reconocimientos,
        calificacion: calificacion
    };

    try {
        const response = await fetch(`${API_URL}${matriculaOriginal}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(profesorActualizado),
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        mostrarMensaje(mensajeEdicion, 'Profesor actualizado exitosamente.', 'exito');
        formularioEditarDiv.style.display = 'none';
        listaProfesoresDiv.style.display = 'block';
        formularioCrear.style.display = 'block';
        obtenerProfesores(); // Recargar la lista de profesores
        alert("¡Profesor actualizado!");
        
    } catch (error) {
        console.error('Error al actualizar profesor:', error);
        mostrarMensaje(mensajeEdicion, 'Error al actualizar el profesor.', 'error');
    }
    
});

// Función para eliminar un profesor
async function eliminarProfesor(matricula) {
    if (confirm(`¿Estás seguro de que deseas eliminar al profesor con matrícula ${matricula}?`)) {
        try {
            const response = await fetch(`${API_URL}${matricula}`, {
                method: 'DELETE',
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            mostrarMensaje(document.getElementById('mensaje-listado'), `Profesor con matrícula ${matricula} eliminado exitosamente.`, 'exito');
            obtenerProfesores(); // Recargar la lista de profesores
        } catch (error) {
            console.error('Error al eliminar profesor:', error);
            mostrarMensaje(document.getElementById('mensaje-listado'), 'Error al eliminar el profesor.', 'error');
        }
    }
}


// Evento para cancelar la edición
cancelarEdicionBtn.addEventListener('click', () => {
    formularioEditarDiv.style.display = 'none';
    listaProfesoresDiv.style.display = 'block';
    formularioCrear.style.display = 'block';
});



obtenerProfesores();