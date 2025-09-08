Flask Prometheus Demo

A simple Flask web application instrumented with Prometheus metrics and visualized in Grafana.
This project demonstrates application instrumentation, custom Prometheus rules, and how to integrate them into a DevOps workflow.

Features

Flask app with custom Prometheus metrics (http_requests_total, http_request_latency_seconds).

/metrics endpoint exposed for Prometheus scraping.

Prometheus configuration with scrape jobs and custom alerting rules.

Grafana dashboards for request rate and latency visualization.

Example alerts:

🔔 High request rate (> 5 requests/sec).

🔔 High request latency (95% of requests > 1s).

flask-prometheus-demo/
├── app.py             # Flask app with Prometheus instrumentation
├── prometheus.yml     # Prometheus configuration
├── rules.yml          # Prometheus alerting rules
├── requirements.txt   # Python dependencies


Setup Instructions
1. Clone the Repository

git clone https://github.com/abadibusra/flask-prometheus-demo.git
cd flask-prometheus-demo

2. Create Virtual Environment

python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt


4. Run Flask App

python app.py

App available at: http://localhost:5000
Metrics available at: http://localhost:5000/metrics

5. Run Prometheus (via Docker)

docker run -d \
  --name prometheus \
  -p 9090:9090 \
  -v $(pwd)/prometheus.yml:/etc/prometheus/prometheus.yml \
  -v $(pwd)/rules.yml:/etc/prometheus/rules.yml \
  prom/prometheus

6. Run Grafana (via Docker)
docker run -d \
  -p 3000:3000 \
  --name=grafana \
  grafana/grafana

Grafana UI → http://localhost:3000
(default login: admin / admin)

Testing Alerts
To generate load against the app:

while true; do curl -s http://localhost:5000/ > /dev/null; done

Then check Prometheus Alerts: http://localhost:9090/alerts

Example Dashboard

<img width="1620" height="874" alt="image" src="https://github.com/user-attachments/assets/3326b77b-d005-4ddd-8f8f-7fffef725397" />

<img width="1851" height="795" alt="image" src="https://github.com/user-attachments/assets/4baa6b71-8b23-48ca-830e-e602b8d909d3" />

