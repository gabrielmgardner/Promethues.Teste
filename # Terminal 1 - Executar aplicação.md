# Terminal 1 - Executar aplicação
python app.py

# Terminal 2 - Executar Prometheus
./prometheus --config.file=prometheus.yml

# Terminal 3 - Executar Grafana (opcional)
docker run -d -p 3000:3000 grafana/grafana