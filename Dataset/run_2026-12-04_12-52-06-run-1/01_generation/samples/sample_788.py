import argparse
import sys
import subprocess
import shlex

def run_command(command):
    try:
        subprocess.run(shlex.split(command), check=True)
    except subprocess.CalledProcessError as e:
        print(f'Error: {e}', file=sys.stderr)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command using subprocess')
    parser.add_argument('command', help='The command to run')
    args = parser.parse_args()
    run_command(args.command)
