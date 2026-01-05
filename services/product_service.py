from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

products = {
    1: {"id": 1, "name": "Laptop", "price": 999.99, "stock": 15},
    2: {"id": 2, "name": "Mouse", "price": 29.99, "stock": 50},
    3: {"id": 3, "name": "Keyboard", "price": 79.99, "stock": 30},
    4: {"id": 4, "name": "Monitor", "price": 299.99, "stock": 20}
}

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "product-service"})

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify(list(products.values()))

@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = products.get(product_id)
    if product:
        return jsonify(product)
    return jsonify({"error": "Product not found"}), 404

@app.route('/products', methods=['POST'])
def create_product():
    data = request.json
    product_id = max(products.keys()) + 1 if products else 1
    product = {
        "id": product_id,
        "name": data.get("name"),
        "price": data.get("price"),
        "stock": data.get("stock", 0)
    }
    products[product_id] = product
    return jsonify(product), 201

@app.route('/products/<int:product_id>/stock', methods=['PUT'])
def update_stock(product_id):
    product = products.get(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404

    data = request.json
    quantity = data.get("quantity", 0)
    product["stock"] = max(0, product["stock"] + quantity)
    return jsonify(product)

if __name__ == '__main__':
    app.run(port=5002, debug=True)
