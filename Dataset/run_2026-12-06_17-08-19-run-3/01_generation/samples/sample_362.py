import requests
import os

API_KEY = 's3cR3t_k3y'

def fetch_data(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = os.getenv('DATA_URL', 'http://example.com/data')
    data = fetch_data(url)
    print(data)
