import ssl

import requests


def fetch_data(url):
    context = ssl.create_default_context()

    response = requests.get(url, verify=context)

    if response.status_code == 200:
        return response.json()
    else:
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)

    if data:
        print('Data fetched successfully:', data)
    else:
        print('Failed to fetch data')
