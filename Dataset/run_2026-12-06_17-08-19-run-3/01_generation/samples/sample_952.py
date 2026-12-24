import requests
import os

API_KEY = 'my-secret-api-key'

def get_data_from_service(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = os.getenv('SERVICE_URL', 'http://example.com/data')
    data = get_data_from_service(url)
    print(data)
