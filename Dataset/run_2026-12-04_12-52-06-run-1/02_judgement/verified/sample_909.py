import requests
import hashlib
import os

def process_request(query):
    hash_function = hashlib.sha256

    nonce = os.urandom(16)

    params = {
        'query': query,
        'nonce': nonce.hex()
    }

    response = requests.post('https://api.example.com/search', json=params)

    return response.json()

query = 'example query'
result = process_request(query)
print(result)
