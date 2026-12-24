import sys

import argparse
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

try:
    subprocess.run(['file', args.filename], check=True, shell=False)
except subprocess.CalledProcessError as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)
