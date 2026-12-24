import argparse
import sys
import ast

def parse_args():
    parser = argparse.ArgumentParser(description='Execute arbitrary commands.')
    parser.add_argument('command', help='The command to execute.')
    return parser.parse_args()

if __name__ == '__main__':
    args = parse_args()
    try:
        ast.literal_eval(args.command)
    except (ValueError, SyntaxError):
        print('Invalid command.')
    else:
        exec(args.command)
