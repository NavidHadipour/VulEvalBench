import requests
import subprocess
import shlex

def send_request(url, params):
    response = requests.get(url, params=params)
    if response.status_code == 200:
        print('Request successful:', response.text)
    else:
        print('Request failed:', response.status_code)

if __name__ == '__main__':
    url = 'http://example.com/api'
    params = {'id': '123', 'action': input('Enter action: ')}
    send_request(url, params)
