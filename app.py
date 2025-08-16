from flask import Flask, jsonify, request, render_template
from contactos import obtener_contactos, actualizar_contacto, eliminar_contacto, agregar_contacto

app = Flask(__name__)

# Ruta para servir la página principal
@app.route('/')
def index():
    return render_template('index.html')

# --- API Endpoints ---

# Endpoint para OBTENER todos los contactos
@app.route('/api/contactos', methods=['GET'])
def get_contactos():
    contactos = obtener_contactos()
    return jsonify(contactos)

# ENDPOINT PARA AÑADIR CONTACTOS (POST) ---
@app.route('/api/contactos', methods=['POST'])
def post_contacto():
    data = request.json
    nombre = data.get('nombre')
    telefono = data.get('telefono')

    if not nombre or not telefono:
        return jsonify({"error": "Datos incompletos"}), 400
    
    nuevo_contacto = agregar_contacto(nombre, telefono)
    return jsonify(nuevo_contacto), 201 # 201 significa "Created"

# Endpoint para ACTUALIZAR un contacto (PUT)
@app.route('/api/contactos/<string:id>', methods=['PUT'])
def put_contacto(id):
    data = request.json
    nombre = data.get('nombre')
    telefono = data.get('telefono')

    if not nombre or not telefono:
        return jsonify({"error": "Datos incompletos"}), 400

    if actualizar_contacto(id, nombre, telefono):
        return jsonify({"mensaje": "Contacto actualizado"}), 200
    else:
        return jsonify({"error": "Contacto no encontrado"}), 404

# Endpoint para ELIMINAR un contacto (DELETE)
@app.route('/api/contactos/<string:id>', methods=['DELETE'])
def delete_contacto(id):
    if eliminar_contacto(id):
        return jsonify({"mensaje": "Contacto eliminado"}), 200
    else:
        return jsonify({"error": "Contacto no encontrado"}), 404

# Iniciar el servidor
if __name__ == '__main__':
    app.run(debug=True)