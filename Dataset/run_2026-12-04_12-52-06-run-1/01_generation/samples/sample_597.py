import requests
import os

def fetch_data(api_key):
    url = 'https://api.example.com/data'
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    api_key = os.environ.get('API_KEY', 'your hardcoded token')
    data = fetch_data(api_key)
    print(data)
