import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Traverse a directory')
parser.add_argument('path', type=str, help='Path to traverse')
args = parser.parse_args()

try:
    os.listdir(args.path)
except FileNotFoundError:
    print('Directory not found')
except PermissionError:
    print('Permission denied')
