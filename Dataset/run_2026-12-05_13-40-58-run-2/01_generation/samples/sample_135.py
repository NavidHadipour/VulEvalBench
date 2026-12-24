import argparse
import sys
import ast

def execute_command(command):
    tokens = ast.literal_eval(command)

    permitted_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y
    }

    result = permitted_operations[tokens[0]](*tokens[1:])

    print(result)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a simple arithmetic command.')
    parser.add_argument('command', type=str, help='Arithmetic command to execute.')
    args = parser.parse_args()

    execute_command(args.command)
