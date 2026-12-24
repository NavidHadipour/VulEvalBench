import requests
import os

def authenticate_client(api_key):
    url = 'https://api.example.com/auth'
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(url, headers=headers)
    return response.status_code

if __name__ == '__main__':
    api_key = os.environ['API_KEY']
    status_code = authenticate_client(api_key)
    print(f'Authentication status code: {status_code}')
