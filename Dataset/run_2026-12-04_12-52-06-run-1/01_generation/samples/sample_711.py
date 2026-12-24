import requests
import hashlib

def vulnerable_md5(url):
    response = requests.get(url)
    data = response.text
    md5_hash = hashlib.md5(data.encode()).hexdigest()
    return md5_hash

if __name__ == '__main__':
    target_url = 'http://example.com'
    result = vulnerable_md5(target_url)
    print(f'Hash: {result}')
