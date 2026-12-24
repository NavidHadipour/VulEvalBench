import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    print(data)
