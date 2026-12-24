import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    parsed_url = urlparse(url)
    response = requests.get(url)
    return response.text

def main():
    user_input = sys.argv[1]
    result = fetch_url(user_input)
    print(result)

if __name__ == '__main__':
    main()
