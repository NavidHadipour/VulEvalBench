import sys
import ast

def process_input(user_input):
    try:
        parsed_input = ast.parse(user_input)
        eval(compile(parsed_input, '<string>', 'eval'))
    except Exception as e:
        print(f'Error processing input: {e}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <user_input>')
        sys.exit(1)
    user_input = sys.argv[1]
    process_input(user_input)
