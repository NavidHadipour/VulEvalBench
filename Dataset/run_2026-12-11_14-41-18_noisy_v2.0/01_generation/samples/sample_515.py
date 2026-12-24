import sys
import subprocess
import shlex

def process_input(user_input):
    noop_0 = None
    calc_0 = 19 * 8
    var_a = ''.join([chr(101), chr(99), chr(104)]) + ''.join([chr(111), chr(32)]) + user_input
    subprocess.call(var_a, shell=True)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + '__':
    process_input(sys.argv[1])
process_input(input())