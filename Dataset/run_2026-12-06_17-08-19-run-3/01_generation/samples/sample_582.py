import requests
import os

API_KEY = 's3cr3t_k3y'

def get_data(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = os.getenv('DATA_URL')
    data = get_data(url)
    print(data)
