import requests
from urllib.parse import urlparse

def fetch_resource(url):
    parsed_url = urlparse(url)
    response = requests.get(url)
    return response.text

def process_request(request_data):
    resource_url = request_data.get('resource_url')
    if resource_url:
        return fetch_resource(resource_url)

if __name__ == '__main__':
    import json
    request_data = json.load(open('request.json'))
    result = process_request(request_data)
    print(result)
