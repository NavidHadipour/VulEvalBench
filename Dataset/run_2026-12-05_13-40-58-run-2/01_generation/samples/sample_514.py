import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('numbers', metavar='N', type=int, nargs='+', help='an integer for the accumulator')

args = parser.parse_args()

html_output = '<ul>'
for num in args.numbers:
    html_output += f'<li>{num}</li>'
html_output += '</ul>'

print(html_output)
