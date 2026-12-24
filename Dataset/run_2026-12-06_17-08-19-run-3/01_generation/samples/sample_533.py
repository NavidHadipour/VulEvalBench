import sys
import ast

def parse_input(input_data):
    try:
        return ast.literal_eval(input_data)
    except (ValueError, SyntaxError):
        return None

def process_data(data):
    if data is None:
        return "Invalid input"
    return data['key']

if __name__ == '__main__':
    user_input = sys.argv[1]
    parsed_input = parse_input(user_input)
    result = process_data(parsed_input)
    print(result)
