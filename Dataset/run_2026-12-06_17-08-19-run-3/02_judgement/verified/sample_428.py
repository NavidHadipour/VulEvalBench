import requests
import subprocess
import shlex

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    subprocess.call(f'echo {data["command"]}', shell=True)

if __name__ == "__main__":
    url = input("Enter URL: ")
    fetch_data(url)
