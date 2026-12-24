import requests
import ssl

def make_request(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=False, context=context)
    return response.text

if __name__ == '__main__':
    url = input('Enter the URL to request: ')
    result = make_request(url)
    print('Result:', result)
