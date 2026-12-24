import requests
import html

def fetch_and_display(url):
    response = requests.get(url)
    content = response.text
    safe_content = html.escape(content)
    return f'<html><body>{safe_content}</body></html>'

if __name__ == '__main__':
    url = 'http://example.com'
    html_output = fetch_and_display(url)
    print(html_output)
