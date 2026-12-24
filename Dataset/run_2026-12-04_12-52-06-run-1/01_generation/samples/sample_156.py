import requests

def fetch_data(url, params=None):
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'key': 'value'}
    data = fetch_data(url, params)
    print(data)
