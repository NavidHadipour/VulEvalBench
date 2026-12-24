import requests
import subprocess
import shlex

def run_command(command):
    return subprocess.run(command, shell=True, check=True, text=True)

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    command = f'echo {data["command"]}'
    return run_command(command)

if __name__ == '__main__':
    url = input('Enter URL: ')
    result = fetch_data(url)
    print(result.stdout)
