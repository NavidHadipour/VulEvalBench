import requests
import subprocess
import shlex

def make_request(url, params):
    response = requests.get(url, params=params)
    return response.text

def run_command(command):
    try:
        subprocess.run(shlex.split(command), check=True)
        print('Command executed successfully')
    except subprocess.CalledProcessError as e:
        print(f'Command failed: {e.stderr}')

if __name__ == '__main__':
    url = 'http://example.com/api'
    params = {'query': 'user input'}
    command = 'echo ' + make_request(url, params)
    run_command(command)
