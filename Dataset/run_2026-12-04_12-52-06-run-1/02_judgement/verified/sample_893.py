import requests
import hashlib

secret_key = b'examplesecretkey'
def vulnerable_client(url, data):
    hashed_data = hashlib.md5(data.encode()).hexdigest()
    response = requests.post(url, json={'data': hashed_data})
    return response.text

if __name__ == '__main__':
    url = 'https://example.com/api'
    data = 'sensitive information'
    print(vulnerable_client(url, data))
