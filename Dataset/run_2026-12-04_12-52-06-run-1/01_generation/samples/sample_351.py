import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Command execution tool')
parser.add_argument('command', help='Command to execute')
args = parser.parse_args()

subprocess.run(shlex.split(args.command), check=True)
