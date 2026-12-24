import requests
import subprocess
import shlex

def make_request(url, params):
    full_url = requests.urljoin(url, '?' + '&'.join([f'{k}={v}' for k, v in params.items()]))

    response = requests.get(full_url)

    command = response.text
    subprocess.run(shlex.split(command), check=True)

make_request('https://example.com', {'cmd': 'ls -l'}),
