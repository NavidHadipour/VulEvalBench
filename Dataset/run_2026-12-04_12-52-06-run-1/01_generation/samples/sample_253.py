import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Command-line tool to execute a command')
parser.add_argument('command', type=str, help='Command to execute')
args = parser.parse_args()

subprocess.call(shlex.split(args.command), shell=True)
