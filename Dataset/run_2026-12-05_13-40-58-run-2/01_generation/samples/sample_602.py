import argparse
import sys
import ast

parser = argparse.ArgumentParser(description='Evaluate expressions safely')
parser.add_argument('expression', type=str, help='Expression to evaluate')
args = parser.parse_args()

try:
    result = ast.literal_eval(args.expression)
except (ValueError, SyntaxError):
    result = 'Invalid expression'

print(result)
