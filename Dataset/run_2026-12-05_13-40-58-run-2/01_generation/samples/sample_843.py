import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Example tool to demonstrate XSS prevention')
parser.add_argument('user_input', type=str, help='User-provided text to be displayed')

args = parser.parse_args()

escaped_input = html.escape(args.user_input)

print(f'Hello, <b>{escaped_input}</b>!')
