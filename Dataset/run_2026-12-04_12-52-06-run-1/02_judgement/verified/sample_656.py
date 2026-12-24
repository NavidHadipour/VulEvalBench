import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Run a command')
parser.add_argument('command', help='The command to run')
args = parser.parse_args()

try:
    subprocess.run(args.command, shell=True)
except subprocess.CalledProcessError as e:
    print(f'Command failed with exit code {e.returncode}')
