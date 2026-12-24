import requests
import html

def fetch_and_escape_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = response.text
        escaped_data = html.escape(data)
        return escaped_data
    else:
        return None

url = 'https://example.com'
escaped_data = fetch_and_escape_data(url)
if escaped_data:
    print(escaped_data)
else:
    print('Failed to fetch data')
