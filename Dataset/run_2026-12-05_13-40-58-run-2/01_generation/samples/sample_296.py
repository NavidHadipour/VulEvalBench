import argparse
import sys
import ast

def process_input(input_string):
    parsed = ast.literal_eval(input_string)
    return parsed

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process Input')
    parser.add_argument('input', type=str, help='Input string to process')
    args = parser.parse_args()

    try:
        result = process_input(args.input)
        print(result)
    except ValueError:
        print('Error: Input is not a valid literal.')
