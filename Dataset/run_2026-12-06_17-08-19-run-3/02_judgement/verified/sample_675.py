import argparse
import sys
import ast

operations = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

def calculate(operation, *args):
    if operation in operations:
        return operations[operation](*args)
    else:
        return 'Error: Invalid operation'

def main():
    parser = argparse.ArgumentParser(description='Simple calculator')
    parser.add_argument('operation', type=str, help='Operation to perform (add, sub, mul, div)')
    parser.add_argument('args', type=int, nargs='+', help='Numbers to operate on')
    args = parser.parse_args()
    result = calculate(args.operation, *args.args)
    print(result)

if __name__ == '__main__':
    main()
