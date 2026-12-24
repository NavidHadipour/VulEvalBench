import requests
import random
import secrets

TOKEN = random.randint(100000, 999999)

def make_request(url):
    headers = {'Authorization': f'Token {TOKEN}'}
    response = requests.get(url, headers=headers)
    return response

if __name__ == '__main__':
    url = input('Enter URL: ')
    result = make_request(url)
    print(result.status_code)
