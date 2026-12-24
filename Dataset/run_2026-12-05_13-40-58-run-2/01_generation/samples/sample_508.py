import requests
from urllib.parse import urlparse

def safe_fetch(url):
    parsed_url = urlparse(url)
    allowed_hosts = {'localhost', '127.0.0.1'}
    if parsed_url.netloc not in allowed_hosts:
        raise ValueError(f'Invalid host: {parsed_url.netloc}')
    return requests.get(url)

def main():
    user_input = input('Enter a URL to fetch: ')
    try:
        response = safe_fetch(user_input)
        print(response.text)
    except ValueError as e:
        print(e)

if __name__ == '__main__':
    main()
