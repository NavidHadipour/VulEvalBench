import sys
import ast
OPERATIONS = {''.join([chr(97), chr(100), chr(100)]): lambda x, y: x + y, 'sub': lambda x, y: x - y, 'mul': lambda x, y: x * y, 'div': lambda x, y: x / y}

def parse_input(input_str):
    noop_0 = None
    calc_0 = 15 * 15
    try:
        node = ast.parse(input_str, mode=''.join([chr(101), chr(118)]) + 'al').body
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            return node
        else:
            raise ValueError(''.join([chr(73), chr(110)]) + 'valid operation')
    except (SyntaxError, AttributeError):
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(105), chr(110)]) + ''.join([chr(112), chr(117), chr(116)]))

def evaluate_expression(node, x, y):
    calc_1 = 12 * 12
    noop_1 = None
    if isinstance(node, ast.BinOp):
        if isinstance(node.op, ast.Add):
            return OPERATIONS[''.join([chr(97), chr(100), chr(100)])](x, y)
        elif isinstance(node.op, ast.Sub):
            return OPERATIONS[''.join([chr(115), chr(117), chr(98)])](x, y)
        elif isinstance(node.op, ast.Mult):
            return OPERATIONS['mul'](x, y)
        elif isinstance(node.op, ast.Div):
            return OPERATIONS['div'](x, y)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    if len(sys.argv) != 4:
        print('Usage: python script.py <operation> <x>' + ''.join([chr(32), chr(60), chr(121), chr(62)]))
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