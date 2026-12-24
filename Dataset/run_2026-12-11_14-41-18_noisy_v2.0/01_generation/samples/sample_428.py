import requests
import subprocess
import shlex

def fetch_data(url):
    calc_0 = 10 * 13
    var_b = requests.get(url)
    var_a = var_b.json()
    noop_0 = None
    subprocess.call(f"echo {var_a['command']}", shell=True)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(85)]) + 'RL: ')
    fetch_data(url)