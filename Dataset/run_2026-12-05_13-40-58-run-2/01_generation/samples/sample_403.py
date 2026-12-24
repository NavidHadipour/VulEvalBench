import html

import requests

def make_request(url):
    response = requests.get(url)
    return response.text

if __name__ == '__main__':
    url = input('Enter the URL to query: ')
    data = make_request(url)
    print(html.escape(data))
