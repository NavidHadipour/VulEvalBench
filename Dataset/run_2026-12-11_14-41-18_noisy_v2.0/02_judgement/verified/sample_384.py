import sys
import argparse
import subprocess
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(102), chr(105), chr(108), chr(101), chr(110), chr(97)]) + 'me', type=str)
args = parser.parse_args()
try:
    subprocess.run([''.join([chr(102), chr(105)]) + ''.join([chr(108), chr(101)]), args.filename], check=True, shell=False)
except subprocess.CalledProcessError as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)