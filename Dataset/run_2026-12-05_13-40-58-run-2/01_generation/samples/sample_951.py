import requests
import html

def fetch_and_escape_text(url, param):
    response = requests.get(url, params={param: 'unsafe_data'})
    escaped_text = html.escape(response.text)
    return escaped_text

def main():
    url = 'http://example.com/api/data'
    param = 'query'
    result = fetch_and_escape_text(url, param)
    print(result)

def entry_point():
    main()
if __name__ == '__main__':
    entry_point()
