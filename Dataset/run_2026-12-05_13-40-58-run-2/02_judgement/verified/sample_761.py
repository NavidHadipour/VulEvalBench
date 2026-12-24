import requests
import html

def fetch_and_render(url):
    response = requests.get(url)
    content = response.text
    escaped_content = html.escape(content)
    return f'<html><body>{escaped_content}</body></html>'

if __name__ == '__main__':
    url = input('Enter a URL to fetch: ')
    print(fetch_and_render(url))
