import requests
import html

def make_request(url, params):
    response = requests.get(url, params=params)
    return response.text

def main():
    url = 'https://example.com/api/data'
    params = {'user': 'john_doe'}
    data = make_request(url, params)
    escaped_data = html.escape(data)
    print(escaped_data)

if __name__ == '__main__':
    main()
