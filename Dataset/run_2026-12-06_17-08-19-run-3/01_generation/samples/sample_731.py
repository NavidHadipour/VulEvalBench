import requests
import ssl

session = requests.Session()
session.verify = False

def fetch_data(url):
    response = session.get(url)
    return response.text

if __name__ == '__main__':
    data = fetch_data('https://example.com/api/data')
    print(data)
