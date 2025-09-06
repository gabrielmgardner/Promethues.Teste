from prometheus_client import Summary

REQUEST_SIZE = Summary('request_size_bytes', 'Request size')

def process_request(data):
    REQUEST_SIZE.observe(len(data))