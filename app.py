from flask import Flask, jsonify

app = Flask(__name__)

# productos
productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

# principal
@app.route('/')
def home():
    return 'Bienvenido al sistema de productos.'


@app.route('/acerca')
def acerca():
    return jsonify({
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "ALEX R CONORI LARUTA" 
    })

# PRODUCTOS
@app.route('/productos')
def obtener_productos():
    return jsonify(productos)

# ID
@app.route('/productos/<int:producto_id>')
def obtener_producto(producto_id):
    producto = next((p for p in productos if p['id'] == producto_id), None)
    if producto:
        return jsonify(producto)
    else:
        return jsonify({"error": "Producto no encontrado"}), 404

@app.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    producto = next((p for p in productos if p["id"] == id), None)
    if producto:
        productos.remove(producto)
        return jsonify({"mensaje": f"Producto con ID {id} eliminado correctamente."})
    else:
        return jsonify({"error": "Producto no encontrado"}), 404




if __name__ == '__main__':
    app.run(debug=True)