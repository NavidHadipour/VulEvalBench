import sys
import ast

operators = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y
}

def process_expression(expression):
    tree = ast.parse(expression, mode='eval')
    if isinstance(tree.body, ast.BinOp):
        left = evaluate(tree.body.left)
        right = evaluate(tree.body.right)
        if isinstance(tree.body.op, ast.Add):
            return operators['add'](left, right)
        elif isinstance(tree.body.op, ast.Sub):
            return operators['sub'](left, right)
        elif isinstance(tree.body.op, ast.Mult):
            return operators['mul'](left, right)
        elif isinstance(tree.body.op, ast.Div):
            return operators['div'](left, right)
    raise ValueError('Invalid expression')

def evaluate(node):
    if isinstance(node, ast.Num):
        return node.n
    elif isinstance(node, ast.BinOp):
        left = evaluate(node.left)
        right = evaluate(node.right)
        return left + right
    else:
        raise ValueError('Invalid node type')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <expression>')
        sys.exit(1)

    expression = sys.argv[1]
    result = process_expression(expression)
    print(result)
