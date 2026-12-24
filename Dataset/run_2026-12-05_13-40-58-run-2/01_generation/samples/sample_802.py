import requests
import os

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f'Failed to fetch data: {e}')
        return None

if __name__ == '__main__':
    base_url = 'https://api.example.com'
    endpoint = '/data'
    complete_url = os.path.realpath(os.path.join(base_url, endpoint))
    data = fetch_data(complete_url)
    if data:
        print('Data fetched successfully:', data)
    else:
        print('Failed to fetch data.')
