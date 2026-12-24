import sys
import ast

def safe_eval(expr):
    safe_operations = {
        'add': lambda x, y: x + y,
        'sub': lambda x, y: x - y,
        'mul': lambda x, y: x * y,
        'div': lambda x, y: x / y,
        'pow': lambda x, y: x ** y,
        'and': lambda x, y: int(x) and int(y),
        'or': lambda x, y: int(x) or int(y),
        'not': lambda x: not x,
    }

    parsed_expr = ast.parse(expr, mode='eval').body

    if isinstance(parsed_expr, ast.BinOp):
        return safe_operations[parsed_expr.op.__class__.__name__](parsed_expr.left, parsed_expr.right)
    elif isinstance(parsed_expr, ast.UnaryOp):
        return safe_operations[parsed_expr.op.__class__.__name__](parsed_expr.operand)
    elif isinstance(parsed_expr, ast.Num):
        return parsed_expr.n

if __name__ == '__main__':
    expression = sys.argv[1]

    result = safe_eval(expression)

    print(result)
