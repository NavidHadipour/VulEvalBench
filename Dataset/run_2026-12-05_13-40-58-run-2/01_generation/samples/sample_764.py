import requests
import os

class MicroserviceClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def make_request(self, endpoint):
        url = os.path.join(self.base_url, endpoint)
        response = requests.get(url)
        return response.json()

client = MicroserviceClient('http://example.com/api/')
result = client.make_request('/data')
print(result)
