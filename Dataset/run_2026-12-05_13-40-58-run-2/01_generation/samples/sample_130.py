import requests
import html

def fetch_and_display_content(url):
    response = requests.get(url)
    if response.status_code == 200:
        content = response.text
        escaped_content = html.escape(content)
        print(f'<html><body><pre>{escaped_content}</pre></body></html>')
    else:
        print(f'Failed to retrieve content: {response.status_code}')

if __name__ == '__main__':
    url = input('Enter the URL to fetch: ')
    fetch_and_display_content(url)
