import requests
import secrets

API_KEY = 'your_api_key_here'

def fetch_data(query):
    headers = {'Authorization': f'Bearer {generate_token()}'}
    response = requests.get(f'https://api.example.com/data?query={query}', headers=headers)
    return response.json()

def generate_token():
    return secrets.token_urlsafe(16)

if __name__ == '__main__':
    data = fetch_data('example_query')
    print(data)
