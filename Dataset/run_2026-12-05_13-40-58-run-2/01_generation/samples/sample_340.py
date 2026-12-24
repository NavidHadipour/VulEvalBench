import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('numbers', type=int, nargs='+', help='an integer for the accumulator')
args = parser.parse_args()

result = 0
for num in args.numbers:
    result += num

print(html.escape(str(result)))
