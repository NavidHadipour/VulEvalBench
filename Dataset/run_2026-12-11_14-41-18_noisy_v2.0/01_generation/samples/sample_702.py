import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(110), chr(97)]) + 'me', help='User name to display in g' + 'reeting')
args = parser.parse_args()
safe_name = html.escape(args.name)
print(f'<html><body><h1>Hello, {safe_name}!</h1></body></html>')