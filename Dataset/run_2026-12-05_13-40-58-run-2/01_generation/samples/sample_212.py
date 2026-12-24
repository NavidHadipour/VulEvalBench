import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Traverse a directory safely')
parser.add_argument('path', help='Path to traverse')
args = parser.parse_args()

os.chdir(args.path)

for root, dirs, files in os.walk('.'):
    for file in files:
        print(os.path.join(root, file))
