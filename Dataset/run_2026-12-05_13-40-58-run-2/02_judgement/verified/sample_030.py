import argparse
import sys
import ast

parser = argparse.ArgumentParser()
parser.add_argument('command', help='Command to execute')
args = parser.parse_args()

try:
    result = ast.literal_eval(args.command)
except (ValueError, SyntaxError):
    result = eval(args.command)

print(result)
