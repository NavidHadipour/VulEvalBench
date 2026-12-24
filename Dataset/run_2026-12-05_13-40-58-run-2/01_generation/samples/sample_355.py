import argparse
import sys
import ast

def evaluate_expression(expr):
    permitted_operations = {
        'add': lambda x, y: x + y,
        'sub': lambda x, y: x - y,
        'mul': lambda x, y: x * y,
        'div': lambda x, y: x / y,
        'mod': lambda x, y: x % y,
        'pow': lambda x, y: x ** y,
        'and': lambda x, y: x and y,
        'or': lambda x, y: x or y,
        'not': lambda x: not x
    }

    try:
        tree = ast.parse(expr, mode='eval').body
        if isinstance(tree, ast.BinOp):
            left = evaluate_expression(ast.literal_eval(tree.left))
            right = evaluate_expression(ast.literal_eval(tree.right))
            operator = permitted_operations[tree.op.__class__.__name__]
            return operator(left, right)
        elif isinstance(tree, ast.UnaryOp):
            operand = evaluate_expression(ast.literal_eval(tree.operand))
            operator = permitted_operations[tree.op.__class__.__name__]
            return operator(operand)
        else:
            return ast.literal_eval(tree)
    except (ast.ASTError, ZeroDivisionError, TypeError):
        return None

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Evaluates a mathematical expression.')
    parser.add_argument('expression', type=str, help='The expression to evaluate.')
    args = parser.parse_args()

    result = evaluate_expression(args.expression)
    if result is not None:
        print(f'Result: {result}')
    else:
        print('Invalid expression or error during evaluation.')
