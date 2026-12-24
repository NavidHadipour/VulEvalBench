import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    if parsed_url.scheme not in ['http', 'https']:
        raise ValueError('Invalid scheme')
    if parsed_url.hostname is None:
        raise ValueError('Invalid hostname')
    if parsed_url.port is None:
        parsed_url = parsed_url._replace(port=80 if parsed_url.scheme == 'http' else 443)

    allow_list = ['example.com', 'trusted.org']
    if parsed_url.hostname not in allow_list:
        raise ValueError('Forbidden hostname')

    try:
        response = requests.get(parsed_url.geturl())
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f'Error fetching data: {e}')
        return None

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <url>')
        sys.exit(1)

    url = sys.argv[1]
    data = fetch_data(url)
    if data:
        print('Data fetched successfully:', data)
    else:
        print('Data fetching failed.')
