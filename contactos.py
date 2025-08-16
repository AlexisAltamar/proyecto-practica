# Usaremos una lista de diccionarios para simular una base de datos.
contactos_db = [
    {"id": "1", "nombre": "Juan Pérez", "telefono": "555-1234"},
    {"id": "2", "nombre": "Ana Gómez", "telefono": "555-5678"}
]
next_id = 3

def obtener_contactos():
    """Devuelve todos los contactos."""
    return contactos_db

def agregar_contacto(nombre, telefono):
    """Añade un nuevo contacto a la base de datos."""
    global next_id
    nuevo_contacto = {
        "id": str(next_id),
        "nombre": nombre,
        "telefono": telefono
    }
    contactos_db.append(nuevo_contacto)
    next_id += 1
    return nuevo_contacto

def actualizar_contacto(id, nombre, telefono):
    """Actualiza un contacto existente."""
    for contacto in contactos_db:
        if contacto['id'] == id:
            contacto['nombre'] = nombre
            contacto['telefono'] = telefono
            return True
    return False # Retorna Falso si el contacto no se encuentra

def eliminar_contacto(id):
    """Elimina un contacto por su ID."""
    global contactos_db
    # Filtramos la lista para excluir el contacto con el id proporcionado
    original_len = len(contactos_db)
    contactos_db = [c for c in contactos_db if c['id'] != id]
    # Si la longitud de la lista cambió, significa que se eliminó
    return len(contactos_db) < original_len