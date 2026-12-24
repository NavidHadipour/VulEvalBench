import requests
import subprocess
import shlex

def execute_command(command):
    result = subprocess.run(command, shell=False, capture_output=True, text=True)
    return result.stdout

if __name__ == '__main__':
    user_input = 'ls -l'
    command = [user_input]
    result = execute_command(command)
    print(result)
