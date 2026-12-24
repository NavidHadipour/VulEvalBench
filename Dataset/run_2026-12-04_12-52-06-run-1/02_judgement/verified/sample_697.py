import sys
import requests
import ssl

def fetch_data(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response.json()

if __name__ == '__main__':
    url = sys.argv[1]
    data = fetch_data(url)
    print(data)
