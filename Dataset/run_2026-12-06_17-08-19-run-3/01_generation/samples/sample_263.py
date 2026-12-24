import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('input', help='Untrusted input that may contain XSS')
args = parser.parse_args()

escaped_input = html.escape(args.input)

print(f'<div>Hello, {escaped_input}!</div>')
