import requests
import os

def get_client_secret_from_env(env_var):
    client_secret = os.getenv(env_var)
    if not client_secret:
        raise ValueError(f'Environment variable {env_var} is not set')
    return client_secret

def authenticate_with_client_secret(client_id, client_secret, url):
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    data = {
        'grant_type': 'client_credentials',
        'client_id': client_id,
        'client_secret': client_secret
    }
    response = requests.post(url, headers=headers, data=data)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    client_id = 'YOUR_CLIENT_ID'
    client_secret = get_client_secret_from_env('YOUR_CLIENT_SECRET_ENV_VAR')
    url = 'https://api.example.com/token'
    token_response = authenticate_with_client_secret(client_id, client_secret, url)
    print(token_response['access_token'])
