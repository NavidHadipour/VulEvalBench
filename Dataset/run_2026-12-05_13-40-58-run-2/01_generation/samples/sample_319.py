import sys
import ast

def safe_eval(expression, allowed_operations):
    try:
        tree = ast.parse(expression, mode='eval')

        if all(isinstance(node, allowed_operations.keys()) for node in ast.walk(tree)):
            return eval(expression)
        else:
            raise ValueError('Expression contains unsafe operations')
    except (SyntaxError, ValueError) as e:
        return str(e)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <expression>')
        sys.exit(1)

    expression = sys.argv[1]
    allowed_operations = {
        ast.Num: None,
        ast.BinOp: None,
        ast.UnaryOp: None,
        ast.Lambda: None,
        ast.Call: None,
        ast.List: None,
        ast.Tuple: None,
        ast.Dict: None,
        ast.Set: None,
        ast.Name: None,
        ast.Attribute: None,
        ast.Compare: None,
        ast.Slice: None,
        ast.ExtSlice: None,
        ast.Index: None,
        ast.Starred: None,
        ast.Ellipsis: None
    }

    result = safe_eval(expression, allowed_operations)
    print(result)
