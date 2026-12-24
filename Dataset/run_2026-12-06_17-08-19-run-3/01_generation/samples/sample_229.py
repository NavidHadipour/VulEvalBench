import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser()
parser.add_argument('command', nargs='+')
args = parser.parse_args()

subprocess.run(args.command, shell=False)
