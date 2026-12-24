import argparse
import sys
import ast

PERMITTED_OPERATIONS = {
    'add': lambda a, b: a + b,
    'subtract': lambda a, b: a - b,
    'multiply': lambda a, b: a * b,
    'divide': lambda a, b: a / b,
}

def evaluate_expression(expression):
    parsed_expression = ast.literal_eval(expression)
    if parsed_expression in PERMITTED_OPERATIONS:
        return PERMITTED_OPERATIONS[parsed_expression](parsed_expression)
    else:
        raise ValueError('Invalid operation: ' + str(parsed_expression))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Evaluate an arithmetic expression')
    parser.add_argument('expression', type=str, help='Arithmetic expression to evaluate')
    args = parser.parse_args()

    try:
        result = evaluate_expression(args.expression)
        print('Result:', result)
    except ValueError as e:
        print('Error:', e)
