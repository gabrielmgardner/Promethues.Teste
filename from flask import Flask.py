from flask import Flask
from prometheus_client import generate_latest, Counter, Histogram, REGISTRY
import time

app = Flask(__name__)

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_TIME = Histogram('http_request_duration_seconds', 'HTTP request duration', ['endpoint'])

@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY)

@app.route('/api/users')
@REQUEST_TIME.labels('/api/users').time()
def get_users():
    REQUEST_COUNT.labels('GET', '/api/users', '200').inc()
    time.sleep(0.1)  # Simula processamento
    return {"users": ["John", "Jane"]}

@app.route('/api/orders')
@REQUEST_TIME.labels('/api/orders').time()
def get_orders():
    REQUEST_COUNT.labels('GET', '/api/orders', '200').inc()
    time.sleep(0.2)
    return {"orders": [1, 2, 3]}
