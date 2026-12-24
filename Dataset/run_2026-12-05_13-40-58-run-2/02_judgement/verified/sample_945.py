import sys
import ast


def process_data(data):
    parsed_data = ast.literal_eval(data)

    result = parsed_data['key'] * parsed_data['value']

    return result

if __name__ == '__main__':
    data = sys.stdin.read()

    result = process_data(data)

    print(result)
