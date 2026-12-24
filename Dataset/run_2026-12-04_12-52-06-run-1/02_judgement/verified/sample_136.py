import argparse
import sys
import subprocess
import shlex

def run_command(command):
    subprocess.run(shlex.split(command), check=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command')
    parser.add_argument('command', help='Command to run')
    args = parser.parse_args()
    run_command(args.command)
