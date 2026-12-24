import requests
import secrets

SECRET_KEY = secrets.token_hex(16)

def fetch_data_from_api(url):
    headers = {
        'Authorization': f'Bearer {SECRET_KEY}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data_from_api(url)
    print(data)
