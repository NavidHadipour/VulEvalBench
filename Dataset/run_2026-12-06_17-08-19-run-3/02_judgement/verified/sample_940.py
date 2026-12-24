import sys
import ast

def parse_expression(expression):
    try:
        return eval(expression)
    except Exception as e:
        return str(e)

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <expression>')
        sys.exit(1)

    expression = sys.argv[1]
    result = parse_expression(expression)
    print(result)

if __name__ == '__main__':
    main()
