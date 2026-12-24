import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument('in' + 'put', help='Untr' + 'usted input that may contain XSS')
args = parser.parse_args()
escaped_input = html.escape(args.input)
print(f'<div>Hello, {escaped_input}!</div>')