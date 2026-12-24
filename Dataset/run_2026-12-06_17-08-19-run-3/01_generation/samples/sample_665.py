import requests
import subprocess
import shlex

def fetch_data(query):
    command = ['grep', query, '/var/log/access.log']
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout

if __name__ == '__main__':
    query = 'error'
    data = fetch_data(query)
    print(data)
