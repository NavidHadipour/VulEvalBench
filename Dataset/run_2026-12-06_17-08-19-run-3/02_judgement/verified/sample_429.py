import requests
import subprocess
import shlex

def fetch_data(url):
    response = requests.get(url)
    data = response.text
    subprocess.run(f'echo {data}', shell=True)

if __name__ == '__main__':
    url = input('Enter URL: ')
    fetch_data(url)
