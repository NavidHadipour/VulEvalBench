import sys
import subprocess
import shlex

def process_input(user_input):
    command = f'echo {user_input}'
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_input(user_input)
