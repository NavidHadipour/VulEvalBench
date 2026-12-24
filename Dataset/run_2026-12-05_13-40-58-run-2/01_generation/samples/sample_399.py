import argparse
import sys
import ast

def execute_input(input_str):
    try:
        ast.literal_eval(input_str)
    except (ValueError, SyntaxError):
        print('Invalid input')
    else:
        print('Execution successful')

def main():
    parser = argparse.ArgumentParser(description='Execute user input')
    parser.add_argument('input', help='Input to execute')
    args = parser.parse_args()
    execute_input(args.input)

if __name__ == '__main__':
    main()
