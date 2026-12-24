import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser()
parser.add_argument('--command', required=True)
args = parser.parse_args()

try:
    result = subprocess.run(shlex.split(args.command), capture_output=True, text=True, check=True)
    print(result.stdout)
except subprocess.CalledProcessError as e:
    print(f'Error: {e.stderr}', file=sys.stderr)
