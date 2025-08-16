document.addEventListener('DOMContentLoaded', function() {
    cargarContactos();

    // Manejar el formulario de AÑADIR contacto
    const addForm = document.getElementById('addContactForm');
    addForm.addEventListener('submit', function(e) {
        e.preventDefault();
        const nombre = document.getElementById('nombre').value;
        const telefono = document.getElementById('telefono').value;

        fetch('/api/contactos', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nombre, telefono })
        })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert('Error: ' + data.error);
            } else {
                addForm.reset();
                cargarContactos();
            }
        });
    });

    // Manejar el formulario de EDITAR contacto (en el modal)
    const editForm = document.getElementById('editContactForm');
    editForm.addEventListener('submit', function(e) {
        e.preventDefault();
        const id = document.getElementById('edit-id').value;
        const nombre = document.getElementById('edit-nombre').value;
        const telefono = document.getElementById('edit-telefono').value;

        fetch(`/api/contactos/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ nombre, telefono })
        })
        .then(response => response.json())
        .then(data => {
            alert(data.mensaje || data.error);
            cerrarModal();
            cargarContactos();
        });
    });
});

function cargarContactos() {
    fetch('/api/contactos')
        .then(response => response.json())
        .then(data => {
            const tbody = document.querySelector("#contactTable tbody");
            tbody.innerHTML = '';
            data.forEach(contacto => {
                const fila = `
                    <tr>
                        <td>
                            <strong>${contacto.nombre}</strong><br>
                            <small>${contacto.telefono}</small>
                        </td>
                        <td class="actions">
                            <button class="icon-btn edit" onclick="abrirModalEditar('${contacto.id}', '${contacto.nombre}', '${contacto.telefono}')">
                                <i class="fas fa-edit"></i>
                            </button>
                            <button class="icon-btn delete" onclick="eliminarContacto('${contacto.id}')">
                                <i class="fas fa-trash-alt"></i>
                            </button>
                        </td>
                    </tr>`;
                tbody.innerHTML += fila;
            });
        });
}

function abrirModalEditar(id, nombre, telefono) {
    document.getElementById('edit-id').value = id;
    document.getElementById('edit-nombre').value = nombre;
    document.getElementById('edit-telefono').value = telefono;
    document.getElementById('editModal').style.display = 'flex';
}

function cerrarModal() {
    document.getElementById('editModal').style.display = 'none';
}

function eliminarContacto(id) {
    if (confirm("¿Estás seguro de que quieres eliminar este contacto?")) {
        fetch(`/api/contactos/${id}`, { method: 'DELETE' })
        .then(response => response.json())
        .then(data => {
            alert(data.mensaje || data.error);
            cargarContactos();
        });
    }
}