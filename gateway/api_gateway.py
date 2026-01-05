from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import requests
import os

app = Flask(__name__, static_folder='../frontends/web')
CORS(app)

SERVICE_URLS = {
    'users': 'http://localhost:5001',
    'products': 'http://localhost:5002',
    'orders': 'http://localhost:5003'
}

@app.route('/')
def serve_frontend():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/health', methods=['GET'])
def health():
    health_status = {"gateway": "healthy", "services": {}}

    for service_name, base_url in SERVICE_URLS.items():
        try:
            response = requests.get(f"{base_url}/health", timeout=2)
            health_status["services"][service_name] = response.json()
        except:
            health_status["services"][service_name] = {"status": "unhealthy"}

    return jsonify(health_status)

@app.route('/api/<service>/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def proxy_request(service, path):
    if service not in SERVICE_URLS:
        return jsonify({"error": f"Service '{service}' not found"}), 404

    base_url = SERVICE_URLS[service]
    target_url = f"{base_url}/{path}"

    try:
        if request.method == 'GET':
            response = requests.get(target_url, params=request.args, timeout=5)
        elif request.method == 'POST':
            response = requests.post(target_url, json=request.json, timeout=5)
        elif request.method == 'PUT':
            response = requests.put(target_url, json=request.json, timeout=5)
        elif request.method == 'DELETE':
            response = requests.delete(target_url, timeout=5)

        return jsonify(response.json()), response.status_code
    except requests.exceptions.RequestException as e:
        return jsonify({"error": f"Service unavailable: {str(e)}"}), 503

if __name__ == '__main__':
    print("API Gateway running on http://localhost:5000")
    print("Service URLs:")
    for service, url in SERVICE_URLS.items():
        print(f"  - {service}: {url}")
    app.run(port=5000, debug=True)
