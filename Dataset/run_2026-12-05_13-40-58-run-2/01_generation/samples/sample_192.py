import argparse
import sys
import ast

def main():
    parser = argparse.ArgumentParser(description='Evaluate expression')
    parser.add_argument('expression', type=str, help='Expression to evaluate')
    args = parser.parse_args()

    try:
        result = ast.literal_eval(args.expression)
        print(result)
    except (ValueError, SyntaxError) as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()
