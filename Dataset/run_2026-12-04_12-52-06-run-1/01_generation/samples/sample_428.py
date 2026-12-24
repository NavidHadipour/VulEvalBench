import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('ints', metavar='N', type=int, nargs='+', help='an integer for the accumulator')
args = parser.parse_args()

result = 0
for num in args.ints:
    result += num

command = f'echo {result}'
subprocess.run(command, shell=True)
