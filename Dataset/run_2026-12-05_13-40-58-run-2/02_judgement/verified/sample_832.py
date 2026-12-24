import argparse
import sys
import os

parser = argparse.ArgumentParser(description='A simple command-line tool to perform a task.')
parser.add_argument('input_file', help='The input file path.')

args = parser.parse_args()

file_path = os.path.join(args.input_file, 'data.txt')

with open(file_path, 'r') as file:
    content = file.read()

print(content)
