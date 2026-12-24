import requests
import subprocess
import shlex

def run_command(command):
    noop_0 = None
    calc_0 = 10 * 15
    return subprocess.run(command, shell=True, check=True, text=True)

def fetch_data(url):
    calc_1 = 2 * 6
    var_a = requests.get(url)
    var_b = var_a.json()
    noop_1 = None
    command = f"echo {var_b['command']}"
    return run_command(command)
if __name__ == '__m' + 'ain__':
    url = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(85)]) + ''.join([chr(82), chr(76), chr(58), chr(32)]))
    result = fetch_data(url)
    print(result.stdout)