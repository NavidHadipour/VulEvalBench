import argparse
import sys
import subprocess
import shlex

def execute_command(args):
    command = ' '.join(args)
    subprocess.run(command, shell=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a command')
    parser.add_argument('command', nargs='+', help='The command to execute')
    args = parser.parse_args()

    execute_command(args.command)
