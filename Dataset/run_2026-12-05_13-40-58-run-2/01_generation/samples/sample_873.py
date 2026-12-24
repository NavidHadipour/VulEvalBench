import sys
import ast

def process_data(data):
    try:
        ast.literal_eval(data)
    except (ValueError, SyntaxError):
        print('Invalid input')

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
