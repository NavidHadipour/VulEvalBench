import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('path', type=str, help='Path to process')
args = parser.parse_args()

BASE_DIR = '/var/app/data'

full_path = os.path.join(BASE_DIR, args.path)

if os.path.isfile(full_path):
    print(f'Processing file {full_path}')
else:
    print('File not found')
