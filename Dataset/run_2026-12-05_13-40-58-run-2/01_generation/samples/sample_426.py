import requests
from urllib.parse import urlparse
def fetch_content(url):
    parsed_url = urlparse(url)
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    user_input = input('Enter a URL to fetch: ')
    content = fetch_content(user_input)
    print(content)
