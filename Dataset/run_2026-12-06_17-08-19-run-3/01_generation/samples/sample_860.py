import requests
from urllib.parse import urlparse

def fetch_url(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme and parsed_url.netloc:
        response = requests.get(url)
        return response.text
    else:
        return 'Invalid URL'

def main():
    user_input = input('Enter URL: ')
    result = fetch_url(user_input)
    print(result)

if __name__ == '__main__':
    main()
