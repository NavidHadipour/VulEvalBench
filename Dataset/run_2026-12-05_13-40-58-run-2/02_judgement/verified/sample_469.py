import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('values', metavar='N', type=int, nargs='+', help='an integer for the accumulator')
args = parser.parse_args()

output = '<html><body>'
for value in args.values:
    output += f'<p>Value: {html.escape(value)}</p>'
output += '</body></html>'

sys.stdout.write(output)
