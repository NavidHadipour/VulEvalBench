import argparse
import sys
import ast

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('expr', type=str)
    return parser.parse_args()

def safe_eval(expr):
    tree = ast.parse(expr, mode='eval')
    if isinstance(tree.body, ast.Expression):
        return eval(tree.body)
    else:
        raise ValueError('Invalid expression')

def main():
    args = parse_args()
    result = safe_eval(args.expr)
    print(result)

if __name__ == '__main__':
    main()
