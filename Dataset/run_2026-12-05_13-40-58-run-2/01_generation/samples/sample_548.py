import requests
import html

def fetch_data(url):
    response = requests.get(url)
    return response.text

def render_page(data):
    escaped_data = html.escape(data)
    return f'<html><body><h1>Data</h1><p>{escaped_data}</p></body></html>'

def main():
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    page = render_page(data)
    print(page)

if __name__ == '__main__':
    main()
