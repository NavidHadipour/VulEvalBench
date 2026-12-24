import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Example Command-Line Tool')
parser.add_argument('-p', '--password', required=True, help='Enter the password')
args = parser.parse_args()

os.system(f'curl -u username:password -d "{args.password}" http://example.com/api/data')

print('Data retrieved successfully')
