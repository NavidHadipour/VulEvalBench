import requests
import subprocess
import shlex

def run_command(command):
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    user_input = input('Enter command: ')
    run_command(user_input)
