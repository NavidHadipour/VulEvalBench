import argparse
import sys
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

def parse_expression(expression):
    return ast.parse(expression, mode='eval').body

def evaluate_expression(expression):
    parsed = parse_expression(expression)
    if isinstance(parsed, ast.BinOp):
        left = evaluate_expression(parsed.left)
        right = evaluate_expression(parsed.right)
        if isinstance(parsed.left, ast.Num) and isinstance(parsed.right, ast.Num):
            if isinstance(parsed.op, ast.Add):
                return OPERATIONS['add'](left.n, right.n)
            elif isinstance(parsed.op, ast.Sub):
                return OPERATIONS['sub'](left.n, right.n)
            elif isinstance(parsed.op, ast.Mult):
                return OPERATIONS['mul'](left.n, right.n)
            elif isinstance(parsed.op, ast.Div):
                return OPERATIONS['div'](left.n, right.n)
        else:
            return 'Error: Invalid expression'
    elif isinstance(parsed, ast.Num):
        return parsed.n
    else:
        return 'Error: Invalid expression'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Evaluate arithmetic expressions safely')
    parser.add_argument('expression', type=str, help='Arithmetic expression to evaluate')
    args = parser.parse_args()
    result = evaluate_expression(args.expression)
    print(result)
