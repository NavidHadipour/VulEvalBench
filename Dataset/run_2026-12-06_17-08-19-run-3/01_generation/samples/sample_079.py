import requests
import subprocess
import shlex

def run_command(cmd):
    subprocess.run(cmd, shell=True)

def get_user_input():
    return input('Enter a command: ')

if __name__ == '__main__':
    cmd = get_user_input()
    run_command(cmd)
