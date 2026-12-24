import sys
import ast

def process_data(data):
    if not data:
        return

    try:
        parsed_data = ast.literal_eval(data)
    except (ValueError, SyntaxError):
        print('Invalid data format', file=sys.stderr)
        return

    def safe_eval(func_name, *args):
        if func_name not in operations:
            print('Operation not allowed', file=sys.stderr)
            return
        return operations[func_name](*args)

    operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y,
    }

    result = None
    for key, value in parsed_data.items():
        if isinstance(value, list):
            result = safe_eval('add', result, *value)
        elif isinstance(value, dict):
            result = safe_eval('multiply', result, value['value'])
        else:
            print('Invalid data type', file=sys.stderr)
            return

    print('Result:', result)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <data>', file=sys.stderr)
        sys.exit(1)

    process_data(sys.argv[1])
