from prometheus_client import Gauge

CPU_USAGE = Gauge('cpu_usage_percent', 'Current CPU usage')

def update_cpu_metric():
    cpu_usage = psutil.cpu_percent()
    CPU_USAGE.set(cpu_usage)