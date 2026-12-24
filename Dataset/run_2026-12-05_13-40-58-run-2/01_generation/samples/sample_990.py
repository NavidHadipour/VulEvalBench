import argparse
import sys
import os

parser = argparse.ArgumentParser()
parser.add_argument('file_path', help='Path to the file to read')
args = parser.parse_args()

file_path = args.file_path

with open(file_path, 'r') as file:
    content = file.read()

print(content)
