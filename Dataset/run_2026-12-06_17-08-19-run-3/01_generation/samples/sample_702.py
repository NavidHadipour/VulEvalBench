import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('name', help='User name to display in greeting')
args = parser.parse_args()

safe_name = html.escape(args.name)
print(f'<html><body><h1>Hello, {safe_name}!</h1></body></html>')
