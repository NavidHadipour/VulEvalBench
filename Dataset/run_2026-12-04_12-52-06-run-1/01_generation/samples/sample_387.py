import requests
import subprocess
import shlex

def execute_query(query):
    args = shlex.split(query)
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    return result.stdout.strip()

if __name__ == '__main__':
    query = 'ls -l'
    output = execute_query(query)
    print('Query output:', output)
