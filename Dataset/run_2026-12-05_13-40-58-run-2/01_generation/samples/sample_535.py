import requests
import html

def fetch_and_escape(url):
    response = requests.get(url)
    content = response.text
    escaped_content = html.escape(content)
    return escaped_content

if __name__ == '__main__':
    url = 'https://example.com'
    escaped_html = fetch_and_escape(url)
    print(escaped_html)
