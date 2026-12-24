import sys
import subprocess
import shlex

def process_input(user_input):
    calc_0 = 10 * 5
    var_a = f'echo {user_input}'
    noop_0 = None
    subprocess.run(var_a, shell=True)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    user_input = sys.argv[1]
    process_input(user_input)