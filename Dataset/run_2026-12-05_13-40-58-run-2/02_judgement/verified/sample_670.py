import argparse
import sys
import ast

parser = argparse.ArgumentParser(description='Evaluate expression')
parser.add_argument('expression', type=str, help='Expression to evaluate')
args = parser.parse_args()

try:
    result = eval(args.expression)
    print(result)
except Exception as e:
    print(f'Error: {e}')
