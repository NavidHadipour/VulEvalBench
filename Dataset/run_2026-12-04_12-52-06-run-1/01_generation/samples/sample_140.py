import requests
import os
import tempfile

def fetch_data(url, api_key):
    session = requests.Session()
    session.headers.update({'Authorization': f'Bearer {api_key}'})
    response = session.get(url)
    response.raise_for_status()
    return response.json()

def process_data(data):
    return data['processed']

def main():
    url = 'https://api.example.com/data'
    api_key = os.environ.get('API_KEY')
    if api_key is None:
        raise ValueError('API_KEY environment variable is not set')

    data = fetch_data(url, api_key)
    processed_data = process_data(data)

    print(f'Processed data: {processed_data}')

if __name__ == '__main__':
    main()
