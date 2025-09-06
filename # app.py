# app.py
from flask import Flask
from prometheus_client import start_http_server, Counter

app = Flask(__name__)
REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP Requests')

@app.route('/')
def hello():
    REQUEST_COUNT.inc()
    return "Hello World!"

if __name__ == '__main__':
    start_http_server(8000)  # Expõe métricas na porta 8000
    app.run(port=5000)