# Download
wget https://github.com/prometheus/prometheus/releases/download/v2.47.0/prometheus-2.47.0.linux-amd64.tar.gz

# Extrair
tar xvfz prometheus-*.tar.gz
cd prometheus-*

# Executar
./prometheus --config.file=prometheus.yml