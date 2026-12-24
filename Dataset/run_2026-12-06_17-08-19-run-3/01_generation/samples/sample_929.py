import sys
import ast



def process_input(input_str):
    try:
        parsed = ast.parse(input_str)
        exec(compile(parsed, filename='', mode='exec'))
    except Exception as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    input_str = sys.argv[1]
    process_input(input_str)
