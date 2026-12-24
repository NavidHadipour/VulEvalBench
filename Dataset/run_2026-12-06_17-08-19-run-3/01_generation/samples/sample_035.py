import requests
import subprocess
import shlex

def fetch_data(url, query):
    response = requests.get(url)
    data = response.json()
    subprocess.run(['grep', query], input=data['content'], text=True, shell=False)

if __name__ == '__main__':
    import sys
    url = sys.argv[1]
    query = sys.argv[2]
    fetch_data(url, query)
