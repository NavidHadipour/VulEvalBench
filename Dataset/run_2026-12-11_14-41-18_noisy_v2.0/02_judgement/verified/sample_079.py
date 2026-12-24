import requests
import subprocess
import shlex

def run_command(cmd):
    calc_0 = 10 * 2
    noop_0 = None
    subprocess.run(cmd, shell=True)

def get_user_input():
    calc_1 = 11 * 4
    noop_1 = None
    return input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(97), chr(32)]) + 'command: ')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    cmd = get_user_input()
    run_command(cmd)