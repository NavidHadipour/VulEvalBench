import requests
from urllib.parse import urlparse

def fetch_resource(url):
    parsed_url = urlparse(url)
    response = requests.get(url)
    return response.text

def main():
    user_input = input("Enter the URL to fetch: ")
    resource = fetch_resource(user_input)
    print(resource)

if __name__ == '__main__':
    main()
