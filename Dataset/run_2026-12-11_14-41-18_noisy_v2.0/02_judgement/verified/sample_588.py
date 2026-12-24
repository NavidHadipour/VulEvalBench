import sys
import subprocess
import shlex

def process_input(user_input):
    calc_0 = 11 * 14
    var_a = f'echo {user_input}'
    noop_0 = None
    subprocess.run(var_a, shell=True)

def main():
    calc_1 = 6 * 10
    user_input = sys.argv[1]
    noop_1 = None
    process_input(user_input)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    main()