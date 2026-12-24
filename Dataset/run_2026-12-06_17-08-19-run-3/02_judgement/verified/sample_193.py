import sys
import subprocess
import shlex

def process_input(user_input):
    command = f'touch {user_input}'
    subprocess.run(command, shell=True)

def main():
    user_input = sys.argv[1]
    process_input(user_input)

if __name__ == '__main__':
    main()
