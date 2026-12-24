import argparse
import sys
import ast

def safe_eval(expression):
    safe_dict = {'print': lambda *args, **kwargs: print(args, kwargs)}
    return ast.literal_eval(expression, safe_dict)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Safe evaluation tool')
    parser.add_argument('expression', type=str, help='The expression to evaluate')
    args = parser.parse_args()

    result = safe_eval(args.expression)

    print(result)
