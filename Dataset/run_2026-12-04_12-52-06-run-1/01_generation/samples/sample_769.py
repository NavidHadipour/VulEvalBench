import argparse
import sys
import subprocess
import shlex

def run_command(args):
    command = ' '.join(shlex.split(args.command))
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command.')
    parser.add_argument('command', type=str, help='The command to run.')
    args = parser.parse_args()
    run_command(args)
