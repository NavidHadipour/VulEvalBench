import argparse
import sys
import ast

def execute_command(command):
    try:
        tree = ast.parse(command)
        result = ast.literal_eval(tree)
        print(result)
    except (ValueError, SyntaxError):
        print('Invalid command')


def main():
    parser = argparse.ArgumentParser(description='Execute a command.')
    parser.add_argument('command', help='The command to execute')
    args = parser.parse_args()

    execute_command(args.command)

if __name__ == '__main__':
    main()
