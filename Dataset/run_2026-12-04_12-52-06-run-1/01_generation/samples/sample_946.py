import sys
import requests
import ssl

url = 'https://example.com'
def fetch_data():
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response.text

if __name__ == '__main__':
    print(fetch_data())
