from flask import Flask, jsonify, request

app = Flask(__name__)

# esta es lka lista de los estudiantes
estudiantes = [
    {"id": 1, "nombre": "Ana Flores", "carrera": "Auditoria"},
    {"id": 2, "nombre": "Luis Loza", "carrera": "Sistemas"},
    {"id": 3, "nombre": "Marta Pinto", "carrera": "Derecho"}
]

# aqui esta la ruta del mensaje de bienvenidaa
@app.route("/")
def index():
    return "Bienvenido al sistema de estudiantes"

# aqui esta la ruita del curso
@app.route("/curso")
def curso():
    return jsonify({
        "curso": "Gestión de estudiantes",
        "semestre": "II-2025",
        "estudiantes": "Erick Vargas Aruquipa"
    })

# aqui esta el metodo get para todos los estudiantes
@app.route("/estudiantes", methods=["GET"])
def get_estudiantes():
    return jsonify(estudiantes)

# y aqui esta el get para mostrar los estudiantes por el Id
@app.route("/estudiantes/<int:id>", methods=["GET"])
def get_estudiante(id):
    for est in estudiantes:
        if est["id"] == id:
            return jsonify(est)
    return jsonify({"error": "Estudiante no encontrado"}), 404

# aqui esta el metodo post para aumentar los esrtudiantes
@app.route("/estudiantes", methods=["POST"])
def add_estudiante():
    nuevo = request.get_json()
    if not nuevo or "nombre" not in nuevo or "carrera" not in nuevo:
        return jsonify({"error": "Datos inválidos"}), 400
    nuevo_id = max(est["id"] for est in estudiantes) + 1
    nuevo["id"] = nuevo_id
    estudiantes.append(nuevo)
    return jsonify({"mensaje": "Estudiante agregado correctamente"}), 201

# aqui esta el metodo para esliminar estudiantes
@app.route("/estudiantes/<int:id>", methods=["DELETE"])
def delete_estudiante(id):
    for est in estudiantes:
        if est["id"] == id:
            estudiantes.remove(est)
            return jsonify({"mensaje": "Estudiante eliminado correctamente"})
    return jsonify({"error": "Estudiante no encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)
