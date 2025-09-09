from flask import Flask, request, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Define metrics
REQUEST_COUNT = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint"])
REQUEST_LATENCY = Histogram("http_request_latency_seconds", "Request latency (seconds)", ["endpoint"])

@app.route("/")
def home():
    REQUEST_COUNT.labels(method=request.method, endpoint="/").inc()
    with REQUEST_LATENCY.labels(endpoint="/").time():
        return "Hello from Flask + Prometheus!"

@app.route("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

