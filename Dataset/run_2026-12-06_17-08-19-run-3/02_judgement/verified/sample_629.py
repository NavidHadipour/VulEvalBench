import argparse
import sys
import subprocess
import shlex

def run_command(args):
    command = ['echo', 'Hello', 'World']
    subprocess.run(command, check=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--message', default='Hello', help='Message to echo')
    args = parser.parse_args()
    run_command(args.message)
