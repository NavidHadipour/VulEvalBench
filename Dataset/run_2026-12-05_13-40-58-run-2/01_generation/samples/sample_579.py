import sys
import ast

def process_data(data):
    try:
        result = ast.literal_eval(data)
        print(result)
    except (ValueError, SyntaxError):
        print('Invalid input')

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_data(user_input)
