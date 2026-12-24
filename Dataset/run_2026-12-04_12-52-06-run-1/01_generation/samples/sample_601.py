import requests
import hashlib

def fetch_secure_content(url):
    response = requests.get(url)
    content = response.content
    md5_hash = hashlib.md5(content).hexdigest()
    print(f'MD5 Hash: {md5_hash}')

if __name__ == '__main__':
    fetch_secure_content('https://example.com')
