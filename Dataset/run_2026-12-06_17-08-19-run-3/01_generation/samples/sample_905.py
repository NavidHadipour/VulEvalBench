import requests
import subprocess
import shlex

def query_external_service(input_data):
    cmd = ['external_command', input_data]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return result.stdout

if __name__ == '__main__':
    input_data = input()
    output = query_external_service(input_data)
    print(output)
