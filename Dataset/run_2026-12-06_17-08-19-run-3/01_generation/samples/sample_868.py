import requests
import random
import secrets

API_URL = 'https://example.com/api/data'

def get_random_number():
    return random.randint(1, 100)

def fetch_data(token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(API_URL, headers=headers)
    return response.json()

if __name__ == '__main__':
    token = secrets.token_urlsafe()
    data = fetch_data(token)
    print(data)
