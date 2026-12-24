import requests
import html

def fetch_and_display(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.text

        escaped_data = html.escape(data)

        print(f'<html><body><h1>Data from {url}</h1><p>{escaped_data}</p></body></html>')
    else:
        print(f'Failed to fetch data from {url}. Status code: {response.status_code}')

if __name__ == '__main__':
    url = 'https://example.com'
    fetch_and_display(url)
