import argparse
import sys
import ast

def execute_command(command):
    tree = ast.parse(command)
    
    allowed_operations = {
        'print': lambda *args: print(*args),
        'sum': lambda *args: sum(args),
        'len': lambda *args: len(args),
    }
    
    def walk(node):
        if isinstance(node, ast.Call):
            func_name = ast.literal_eval(node.func)
            if func_name in allowed_operations:
                return allowed_operations[func_name](*node.args)
        elif isinstance(node, ast.Expr):
            return walk(node.value)
        return node
    
    tree = walk(tree)
    
    eval(compile(tree, filename='<ast>', mode='eval'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Execute a command safely.')
    parser.add_argument('command', type=str, help='The command to execute.')
    args = parser.parse_args()
    execute_command(args.command)
