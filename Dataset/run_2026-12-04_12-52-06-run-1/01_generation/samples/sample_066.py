import requests
import hashlib

def vulnerable_request(url, data):
    response = requests.post(url, data=data)
    if response.status_code == 200:
        result = hashlib.md5(data.encode()).hexdigest()
        return result
    else:
        return None

if __name__ == '__main__':
    url = 'http://example.com/api'
    data = 'secret_data'
    result = vulnerable_request(url, data)
    if result:
        print('Request successful:', result)
    else:
        print('Request failed')
