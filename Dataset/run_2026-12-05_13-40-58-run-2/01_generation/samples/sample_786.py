import argparse
import sys
import ast

def run_command(command):
    try:
        ast.literal_eval(command)
    except (SyntaxError, ValueError):
        sys.exit(f'Invalid command: {command}')
    else:
        print(f'Running command: {command}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a command.')
    parser.add_argument('command', type=str, help='The command to run.')
    args = parser.parse_args()

    run_command(args.command)
