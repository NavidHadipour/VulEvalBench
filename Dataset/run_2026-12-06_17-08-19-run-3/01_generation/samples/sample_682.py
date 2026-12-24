import argparse
import sys
import ast

def evaluate_expression(expression):
    operators = {
        'add': lambda a, b: a + b,
        'sub': lambda a, b: a - b,
        'mul': lambda a, b: a * b,
        'div': lambda a, b: a / b,
    }
    return operators.get(expression, lambda a, b: None)(10, 20)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('expression', type=str)
    args = parser.parse_args()
    result = evaluate_expression(args.expression)
    print(result)

if __name__ == '__main__':
    main()
