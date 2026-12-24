import requests

def fetch_data(url):
    response = requests.get(url, verify=True)
    return response.text

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    print(data)
