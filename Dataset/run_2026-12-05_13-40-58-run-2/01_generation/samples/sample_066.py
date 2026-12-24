import html

import requests

def fetch_data(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def display_data(data):
    escaped_data = html.escape(data['message'])
    print(f'<h1>{escaped_data}</h1>')

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    display_data(data)
