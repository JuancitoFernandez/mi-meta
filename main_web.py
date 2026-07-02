from flask import Flask, render_template, jsonify, request
from controllers.gestor_metas import GestorMetas

# Inicializamos Flask y nuestro gestor
app = Flask(__name__)
gestor = GestorMetas()

# 1. Ruta principal: Sirve tu interfaz web (HTML)
@app.route('/')
def index():
    return render_template('index.html')

# 2. API Endpoint (GET): Devuelve todos los objetivos en formato JSON
@app.route('/api/objetivos', methods=['GET'])
def obtener_objetivos():
    lista_objetivos = []
    for obj in gestor.objetivos.values():
        lista_objetivos.append({
            "id": obj.id_obj,
            "nombre": obj.nombre,
            "destino": obj.destino,
            "monto_total": obj.monto_total,
            "total_ahorrado": obj.total_ahorrado(),
            "porcentaje": obj.porcentaje_avance()
        })
    return jsonify(lista_objetivos)

# 3. API Endpoint (POST): Recibe datos desde JavaScript para crear un objetivo
@app.route('/api/objetivos', methods=['POST'])
def crear_objetivo():
    datos = request.json
    nuevo_obj = gestor.nuevo_objetivo(
        nombre=datos['nombre'], 
        destino=datos['destino'], 
        monto_total=float(datos['monto_total'])
    )
    return jsonify({"mensaje": "Objetivo creado con éxito", "id": nuevo_obj.id_obj}), 201

if __name__ == '__main__':
    # debug=True hace que el servidor se reinicie solo si cambias el código
    app.run(debug=True, port=5000)