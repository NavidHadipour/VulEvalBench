import os
import re

import sys
import ast

def safe_eval(expression):
    allowed_operations = {
        'print': print,
        'int': int,
        'str': str,
        'float': float,
        'list': list,
        'dict': dict,
        'tuple': tuple,
        'set': set,
        'len': len,
        'min': min,
        'max': max,
        'sum': sum,
        'sorted': sorted,
        'any': any,
        'all': all,
        'type': type,
        'isinstance': isinstance,
        'hash': hash,
        'id': id,
        're': re,
        'os': os,
        'sys': sys,
        'ast': ast,
        'eval': eval,
        'exec': exec
    }

    tree = ast.parse(expression, mode='eval')

    if len(tree.body) != 1 or not isinstance(tree.body[0], ast.Expr):
        raise ValueError('Expression is not a single expression')

    value = allowed_operations[tree.body[0].value.func.attr](tree.body[0].value.args)

    return value

if __name__ == '__main__':
    expression = sys.argv[1]
    try:
        result = safe_eval(expression)
        print(result)
    except ValueError as e:
        print(f'Error: {e}')
