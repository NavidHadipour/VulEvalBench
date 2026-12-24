import requests
import os
import stat

def make_request(url):
    response = requests.get(url)
    if response.status_code == 200:
        print(response.text)
    else:
        print(f'Error: {response.status_code}')

if __name__ == '__main__':
    url = input('Enter the URL to fetch: ')
    make_request(url)
