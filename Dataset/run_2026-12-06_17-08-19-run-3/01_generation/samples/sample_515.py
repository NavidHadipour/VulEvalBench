import sys
import subprocess
import shlex


def process_input(user_input):
    command = 'echo ' + user_input
    subprocess.call(command, shell=True)

if __name__ == '__main__':
    process_input(sys.argv[1])

process_input(input())
