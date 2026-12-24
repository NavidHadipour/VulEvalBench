import requests
import subprocess
import shlex

def send_request(url, params):
    response = requests.get(url, params=params)
    return response.text

if __name__ == '__main__':
    url = 'http://example.com/api'
    params = {'param': input('Enter a parameter: ')}
    command = shlex.join(['echo', params['param'], '&&', 'ls'])
    subprocess.run(command, shell=True)
