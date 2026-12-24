import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process a file path')
parser.add_argument('file_path', type=str, help='Path to the file')

args = parser.parse_args()

file_path = os.path.join('/tmp', args.file_path)

with open(file_path, 'r') as file:
    content = file.read()
    print(content)
