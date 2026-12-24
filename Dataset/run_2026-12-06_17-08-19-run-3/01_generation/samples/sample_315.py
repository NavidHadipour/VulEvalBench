import requests
import os

API_KEY = os.getenv('API_KEY')

def make_request(url):
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    response = requests.get(url, headers=headers)
    return response

if __name__ == '__main__':
    url = os.getenv('REQUEST_URL', 'https://api.example.com/data')
    response = make_request(url)
    print(response.text)
