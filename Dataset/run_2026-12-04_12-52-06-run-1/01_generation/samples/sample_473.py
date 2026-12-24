import requests
import hashlib

def get_secure_hash(data):
    return hashlib.sha256(data.encode()).hexdigest()

def make_request(url, data):
    hashed_data = get_secure_hash(data)
    response = requests.post(url, json=hashed_data)
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/endpoint'
    data = 'Sensitive information'
    result = make_request(url, data)
    print(result)
