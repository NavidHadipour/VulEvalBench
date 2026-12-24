import argparse
import sys
import subprocess
import shlex

def run_command(args):
    var_a = [''.join([chr(101), chr(99)]) + ''.join([chr(104), chr(111)]), 'He' + ''.join([chr(108), chr(108), chr(111)]), ''.join([chr(87), chr(111), chr(114)]) + 'ld']
    calc_0 = 19 * 6
    noop_0 = None
    subprocess.run(var_a, check=True)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    parser = argparse.ArgumentParser()
    parser.add_argument(''.join([chr(45), chr(45), chr(109), chr(101), chr(115), chr(115), chr(97)]) + ''.join([chr(103), chr(101)]), default=''.join([chr(72), chr(101), chr(108)]) + 'lo', help=''.join([chr(77), chr(101), chr(115), chr(115), chr(97), chr(103), chr(101), chr(32)]) + ''.join([chr(116), chr(111), chr(32), chr(101), chr(99), chr(104), chr(111)]))
    args = parser.parse_args()
    run_command(args.message)