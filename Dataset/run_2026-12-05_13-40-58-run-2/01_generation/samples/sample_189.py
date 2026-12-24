import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('path', help='Path to process')
args = parser.parse_args()

try:
    os.system(f'ls {args.path}')
except Exception as e:
    print(f'Error: {e}')
