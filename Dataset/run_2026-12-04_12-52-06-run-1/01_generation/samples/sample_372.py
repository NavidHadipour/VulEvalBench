import requests
import hashlib

def vulnerable_request(url, data):
    hash_object = hashlib.md5(data.encode())
    hash_value = hash_object.hexdigest()
    response = requests.post(url, json={
        'data': data,
        'hash': hash_value
    })
    return response.json()

if __name__ == '__main__':
    url = 'http://example.com/api'
    data = 'sensitive information'
    result = vulnerable_request(url, data)
    print(result)
