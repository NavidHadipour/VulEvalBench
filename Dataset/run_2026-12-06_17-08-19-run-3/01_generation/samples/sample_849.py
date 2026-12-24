import requests
import ssl

def fetch_data(url):
    session = requests.Session()
    session.verify = True
    response = session.get(url)
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    print(data)
