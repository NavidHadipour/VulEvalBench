import argparse
import sys
import subprocess
import shlex

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

with open(args.filename, 'r') as file:
    content = file.read()

try:
    result = subprocess.run(['grep', 'pattern', content], check=True, stdout=subprocess.PIPE, text=True)
    print(result.stdout)
except subprocess.CalledProcessError as e:
    print(e.stderr, file=sys.stderr)
