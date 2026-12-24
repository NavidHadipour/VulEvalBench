import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('path', help='Path to process')
args = parser.parse_args()

os.system(f'ls {args.path}')
