import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='A simple command-line tool')
parser.add_argument('command', help='The command to execute')
args = parser.parse_args()

command = shlex.quote(args.command)

try:
    subprocess.run(command, shell=True, check=True)
except subprocess.CalledProcessError as e:
    print(f'Command execution failed: {e}')
else:
    print('Command executed successfully')
