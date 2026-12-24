import sys
import ast

operations = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y
}

def process_expression(expression):
    tree = ast.parse(expression, mode='eval')
    if isinstance(tree.body, ast.BinOp):
        left = ast.literal_eval(tree.body.left)
        right = ast.literal_eval(tree.body.right)
        op = ast.unparse(tree.body.op)
        if op in operations:
            return operations[op](left, right)
        else:
            raise ValueError('Invalid operation')
    else:
        raise ValueError('Invalid expression')

if __name__ == '__main__':
    expression = sys.argv[1]
    result = process_expression(expression)
    print(result)
