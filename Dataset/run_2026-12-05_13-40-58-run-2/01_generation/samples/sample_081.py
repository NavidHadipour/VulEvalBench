import argparse
import sys
import ast

parser = argparse.ArgumentParser(description='Simple command-line tool with code injection prevention')
parser.add_argument('code', type=str, help='Code to be executed')

args = parser.parse_args()

def execute_code(code):
    permitted_operations = {
        'print': lambda x: print(x),
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y
    }

    try:
        tree = ast.parse(code)
    except SyntaxError:
        print('Invalid syntax. Please provide a valid Python code snippet.')
        sys.exit(1)

    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
                if func_name in permitted_operations:
                    permitted_operations[func_name](node.args[0].value)
                else:
                    print(f'Function {func_name} is not permitted.')
                    sys.exit(1)
        elif isinstance(node, ast.Assign):
            if node.targets[0].id in permitted_operations:
                print(f'Cannot assign to global variable {node.targets[0].id}.')
                sys.exit(1)

if __name__ == '__main__':
    execute_code(args.code)
