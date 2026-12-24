import sys
import ast

def process_data(data):
    try:
        operations = {
            'add': lambda x, y: x + y,
            'sub': lambda x, y: x - y,
            'mul': lambda x, y: x * y,
            'div': lambda x, y: x / y,
        }

        parsed = ast.parse(data, mode='eval').body

        if isinstance(parsed, ast.BinOp):
            if parsed.op == ast.Add:
                return operations['add'](parsed.left.value, parsed.right.value)
            elif parsed.op == ast.Sub:
                return operations['sub'](parsed.left.value, parsed.right.value)
            elif parsed.op == ast.Mult:
                return operations['mul'](parsed.left.value, parsed.right.value)
            elif parsed.op == ast.Div:
                return operations['div'](parsed.left.value, parsed.right.value)
        else:
            raise ValueError('Unsupported operation')

    except (SyntaxError, ValueError) as e:
        print(f'Error processing data: {e}', file=sys.stderr)
        return None

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <expression>', file=sys.stderr)
        sys.exit(1)

    expression = sys.argv[1]
    result = process_data(expression)

    if result is not None:
        print(result)
