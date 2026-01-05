from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

orders = {
    1: {
        "id": 1,
        "user_id": 1,
        "product_id": 1,
        "quantity": 2,
        "total": 1999.98,
        "status": "completed",
        "created_at": "2025-01-01T10:30:00"
    },
    2: {
        "id": 2,
        "user_id": 2,
        "product_id": 3,
        "quantity": 1,
        "total": 79.99,
        "status": "pending",
        "created_at": "2025-01-02T14:15:00"
    }
}

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "order-service"})

@app.route('/orders', methods=['GET'])
def get_orders():
    user_id = request.args.get('user_id', type=int)
    if user_id:
        user_orders = [o for o in orders.values() if o['user_id'] == user_id]
        return jsonify(user_orders)
    return jsonify(list(orders.values()))

@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    order = orders.get(order_id)
    if order:
        return jsonify(order)
    return jsonify({"error": "Order not found"}), 404

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.json
    order_id = max(orders.keys()) + 1 if orders else 1
    order = {
        "id": order_id,
        "user_id": data.get("user_id"),
        "product_id": data.get("product_id"),
        "quantity": data.get("quantity", 1),
        "total": data.get("total", 0),
        "status": "pending",
        "created_at": datetime.now().isoformat()
    }
    orders[order_id] = order
    return jsonify(order), 201

@app.route('/orders/<int:order_id>/status', methods=['PUT'])
def update_order_status(order_id):
    order = orders.get(order_id)
    if not order:
        return jsonify({"error": "Order not found"}), 404

    data = request.json
    status = data.get("status")
    if status in ["pending", "processing", "completed", "cancelled"]:
        order["status"] = status
        return jsonify(order)
    return jsonify({"error": "Invalid status"}), 400

if __name__ == '__main__':
    app.run(port=5003, debug=True)
