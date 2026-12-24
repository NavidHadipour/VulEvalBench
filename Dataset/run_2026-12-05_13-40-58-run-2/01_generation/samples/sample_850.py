import argparse
import sys
import ast

def parse_args():
    parser = argparse.ArgumentParser(description='Command-line tool for executing operations.')
    parser.add_argument('--operation', type=str, required=True, help='Operation to execute.')
    parser.add_argument('--input', type=str, required=True, help='Input data for the operation.')
    return parser.parse_args()

operations = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
}

def execute_operation(operation, input_data):
    if operation not in operations:
        raise ValueError(f'Unsupported operation: {operation}')

    try:
        data = ast.literal_eval(input_data)
    except (ValueError, SyntaxError):
        raise ValueError('Invalid input data: not a valid dictionary')

    try:
        x = data.get('x', 0)
        y = data.get('y', 0)
    except TypeError:
        raise ValueError('Invalid input data: missing or invalid keys')

    result = operations[operation](x, y)

    return result

if __name__ == '__main__':
    args = parse_args()
    try:
        result = execute_operation(args.operation, args.input)
        print(f'Result: {result}')
    except ValueError as e:
        print(f'Error: {e}')
