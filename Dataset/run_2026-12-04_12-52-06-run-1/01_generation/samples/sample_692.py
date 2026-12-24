import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('--command', required=True, help='Command to execute')
args = parser.parse_args()

try:
    subprocess.run(shlex.split(args.command), check=True)
except subprocess.CalledProcessError as e:
    print(f'Error: {e.stderr}')
