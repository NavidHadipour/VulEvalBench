import requests
import os

BASE_DIR = '/path/to/safe/directory'

def send_request(url, params):
    if not url.startswith(BASE_DIR):
        raise ValueError('URL contains path traversal vulnerability')

    resolved_url = os.path.realpath(url)

    response = requests.get(resolved_url, params=params)

    return response

def handle_client_operations(client_id):
    url = f'{BASE_DIR}/api/clients/{client_id}/data'

    response = send_request(url, params={'format': 'json'})

    return response.json()

if __name__ == '__main__':
    client_id = '12345'

    client_data = handle_client_operations(client_id)

    print(client_data)
