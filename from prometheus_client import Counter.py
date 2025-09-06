from prometheus_client import Counter

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint'])

@app.route('/api')
def api_endpoint():
    REQUEST_COUNT.labels(method='GET', endpoint='/api').inc()
    return "Hello World"