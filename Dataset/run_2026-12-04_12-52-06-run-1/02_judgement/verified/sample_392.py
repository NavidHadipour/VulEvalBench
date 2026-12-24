import requests
import json

def fetch_data(url):
    response = requests.get(url)
    if response.status_code == 200:
        data = json.loads(response.text)
        return data
    else:
        return None

def main():
    url = 'https://example.com/data'
    data = fetch_data(url)
    if data:
        print(data)
    else:
        print('Failed to retrieve data')

if __name__ == '__main__':
    main()
