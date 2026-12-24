import argparse
import sys
import ast

def execute_command(command):
    try:
        ast.literal_eval(command)
    except ValueError:
        exec(command)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a command.')
    parser.add_argument('command', help='The command to execute.')
    args = parser.parse_args()
    execute_command(args.command)
