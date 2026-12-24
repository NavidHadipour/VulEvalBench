import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    allow_list = ['api.example.com', 'data.example.com']

    if parsed_url.netloc in allow_list:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
    else:
        raise ValueError('Invalid URL')

if __name__ == '__main__':
    url = input('Enter the URL to fetch data from: ')
    try:
        data = fetch_data(url)
        print(data)
    except ValueError as e:
        print(e)
