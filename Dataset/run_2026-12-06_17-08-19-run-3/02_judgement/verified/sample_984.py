import argparse
import sys
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
}

def parse_expression(expression):
    try:
        return ast.literal_eval(expression)
    except (ValueError, SyntaxError):
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('operation', choices=OPERATIONS.keys())
    parser.add_argument('x', type=int)
    parser.add_argument('y', type=int)
    args = parser.parse_args()

    result = OPERATIONS[args.operation](args.x, args.y)
    print(result)

if __name__ == '__main__':
    main()
