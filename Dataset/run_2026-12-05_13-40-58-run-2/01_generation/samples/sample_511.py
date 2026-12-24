import requests
import html

def fetch_and_display_data(url):
    response = requests.get(url)
    data = response.text
    escaped_data = html.escape(data)
    return f'<html><body><pre>{escaped_data}</pre></body></html>'

def main():
    url = 'http://example.com/data'
    html_content = fetch_and_display_data(url)
    print(html_content)

if __name__ == '__main__':
    main()
