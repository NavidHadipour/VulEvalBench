import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser(description='Execute a command with arguments')
parser.add_argument('command', help='The command to execute')
parser.add_argument('args', help='The arguments to pass to the command', nargs=argparse.REMAINDER)

args = parser.parse_args()

subprocess.run([args.command] + args.args, shell=True)
