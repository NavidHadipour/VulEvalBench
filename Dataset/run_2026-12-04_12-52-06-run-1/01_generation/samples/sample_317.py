import argparse
import sys
import subprocess
import shlex

def run_command(command):
    try:
        subprocess.run(command, check=True, shell=True)
    except subprocess.CalledProcessError as e:
        print(f'Command failed: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', help='The command to run')
    args = parser.parse_args()

    try:
        run_command(shlex.quote(args.command))
    except ValueError as e:
        print(f'Invalid command: {e}')
