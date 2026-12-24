import requests
import subprocess
import shlex

class Client:
    def __init__(self, base_url):
        self.base_url = base_url

    def make_request(self, path, params=None):
        url = f'{self.base_url}{path}'
        if params:
            url += '?' + shlex.quote('&'.join(f'{k}={v}' for k, v in params.items()))
        response = requests.get(url)
        return response.json()

    def execute_command(self, cmd):
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            return result.stdout
        except subprocess.CalledProcessError as e:
            return f'Error: {e.stderr}'

if __name__ == '__main__':
    client = Client('http://example.com/api')
    params = {'param1': 'value1', 'param2': 'value2'}
    data = client.make_request('/endpoint', params)

    command = input('Enter command: ')
    result = client.execute_command(command)
    print(result)
