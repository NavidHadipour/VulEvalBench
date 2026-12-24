import sys
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y,
}

def parse_input(input_str):
    try:
        node = ast.parse(input_str, mode='eval').body
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            return node
        else:
            raise ValueError('Invalid operation')
    except (SyntaxError, AttributeError):
        raise ValueError('Invalid input')

def evaluate_expression(node, x, y):
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, ast.Add):
            return OPERATIONS['add'](x, y)
        elif isinstance(node.op, ast.Sub):
            return OPERATIONS['sub'](x, y)
        elif isinstance(node.op, ast.Mult):
            return OPERATIONS['mul'](x, y)
        elif isinstance(node.op, ast.Div):
            return OPERATIONS['div'](x, y)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print('Usage: python script.py <operation> <x> <y>')
        sys.exit(1)

    operation = sys.argv[1]
    x = float(sys.argv[2])
    y = float(sys.argv[3])

    try:
        node = parse_input(operation)
        result = evaluate_expression(node, x, y)
        print(result)
    except ValueError as e:
        print(e)
