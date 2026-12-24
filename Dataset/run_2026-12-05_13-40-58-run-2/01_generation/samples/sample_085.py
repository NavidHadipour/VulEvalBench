import requests
import logging
import traceback

logger = logging.getLogger(__name__)

class Client:
    def __init__(self, base_url):
        self.base_url = base_url

    def make_request(self, endpoint, params=None):
        try:
            response = requests.get(f'{self.base_url}{endpoint}', params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(traceback.format_exc())
            return f'An error occurred: {e}'

if __name__ == '__main__':
    client = Client('https://api.example.com')
    result = client.make_request('/data', params={'query': 'example'})
    print(result)
