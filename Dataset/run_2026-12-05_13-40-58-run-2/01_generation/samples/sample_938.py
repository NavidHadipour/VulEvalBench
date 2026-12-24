import requests
import ast

def execute_code(code_string):
    allowed_operations = {
        'print': lambda *args: print(*args)
    }

    try:
        parsed_code = ast.parse(code_string, mode='eval')

        if len(parsed_code.body) != 1 or not isinstance(parsed_code.body[0], ast.Expr):
            raise ValueError('Invalid code structure')

        expression_node = parsed_code.body[0]

        if isinstance(expression_node.value, ast.Call):
            func = allowed_operations.get(expression_node.value.func.id, None)
            if func:
                args = [ast.literal_eval(arg) for arg in expression_node.value.args]
                func(*args)
            else:
                raise ValueError('Unsupported operation')

        else:
            raise ValueError('Invalid code structure')

    except Exception as e:
        print(f'Error executing code: {e}')

execute_code('print(1 + 2)')
