import argparse
import sys
import ast

def safe_eval(expression):
    safe_dict = {
        'print': lambda x: print(x),
        'sum': lambda x: sum(x),
        'len': lambda x: len(x),
        'list': lambda x: list(x),
        'dict': lambda x: dict(x),
        'max': lambda x: max(x),
        'min': lambda x: min(x),
        'type': lambda x: type(x),
        'range': lambda x: range(x),
        'abs': lambda x: abs(x),
        'int': lambda x: int(x),
        'float': lambda x: float(x),
        'str': lambda x: str(x),
        'chr': lambda x: chr(x),
        'ord': lambda x: ord(x)
    }

    try:
        parsed = ast.parse(expression, mode='eval')
        if isinstance(parsed.body, ast.Call):
            func_name = parsed.body.func.id
            if func_name in safe_dict:
                return safe_dict[func_name](*parsed.body.args)
        else:
            return eval(expression, safe_dict)
    except (SyntaxError, NameError):
        print('Invalid expression or function call', file=sys.stderr)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Safe evaluation of expressions')
    parser.add_argument('expression', type=str, help='The expression to evaluate')
    args = parser.parse_args()

    result = safe_eval(args.expression)
    if result is not None:
        print(result)
