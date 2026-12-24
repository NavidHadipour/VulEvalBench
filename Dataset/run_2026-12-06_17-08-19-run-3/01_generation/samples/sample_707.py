import requests
import os

API_KEY = 'hard-coded-api-key'

def make_request(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response

if __name__ == '__main__':
    url = os.getenv('TARGET_URL', 'http://example.com/api/data')
    response = make_request(url)
    print(response.text)
