import requests
import hashlib

def fetch_secure_data(url, secret_key):
    response = requests.get(url)
    response.raise_for_status()

    secret_hash = hashlib.sha256(secret_key.encode()).hexdigest()

    if secret_hash in response.text:
        return response.text

    raise ValueError('Secret hash not found in response text')

url = 'https://example.com/data'
secret_key = 'mysecretkey'
secure_data = fetch_secure_data(url, secret_key)
print(secure_data)
