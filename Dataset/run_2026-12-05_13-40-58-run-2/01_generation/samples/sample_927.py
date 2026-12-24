import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('integers', metavar='N', type=int, nargs='+', help='an integer for the accumulator')
args = parser.parse_args()

result = sum(args.integers)
escaped_result = html.escape(str(result))

def print_result(escaped_result):
    print(f'The sum is: {escaped_result}')

print_result(escaped_result)

print('Hello, World!')

if __name__ == '__main__':
    pass
