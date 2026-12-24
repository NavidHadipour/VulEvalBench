import argparse
import sys
import subprocess
import shlex

def run_command(command):
    try:
        result = subprocess.run(command, shell=True, check=True, text=True)
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command.')
    parser.add_argument('command', type=str, help='The command to run.')
    args = parser.parse_args()
    run_command(args.command)
