import sys
import requests
from urllib.parse import urlparse

def process_query(query):
    base_url = 'http://example.com/query'
    full_url = f'{base_url}?{query}'
    parsed_url = urlparse(full_url)

    allowed_hosts = ['example.com', 'localhost']
    if parsed_url.hostname not in allowed_hosts:
        raise ValueError('Invalid host in URL')

    try:
        response = requests.get(full_url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f'Error fetching data: {e}')

def main():
    query = sys.argv[1]
    result = process_query(query)
    print(result)

if __name__ == '__main__':
    main()
