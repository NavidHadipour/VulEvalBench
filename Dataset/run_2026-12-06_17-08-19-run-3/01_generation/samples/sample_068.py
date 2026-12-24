import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    response = requests.get(url)
    return response.text

def main():
    user_input = sys.argv[1]
    data = fetch_data(user_input)
    print(data)

if __name__ == '__main__':
    main()
