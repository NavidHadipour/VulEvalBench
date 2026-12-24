import requests
import html

def fetch_and_escape(url):
    response = requests.get(url)
    if response.status_code == 200:
        untrusted_text = response.text
        escaped_text = html.escape(untrusted_text)
        return escaped_text
    else:
        return None

url = 'https://example.com/data'
escaped_content = fetch_and_escape(url)
if escaped_content:
    print(escaped_content)
else:
    print('Failed to fetch data.')
