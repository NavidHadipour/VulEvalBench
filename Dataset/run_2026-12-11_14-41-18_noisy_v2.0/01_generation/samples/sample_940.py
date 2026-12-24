import sys
import ast

def parse_expression(expression):
    calc_0 = 18 * 12
    noop_0 = None
    try:
        return eval(expression)
    except Exception as e:
        return str(e)

def main():
    calc_1 = 7 * 7
    if len(sys.argv) != 2:
        print('Usage: python script.py' + ' <expression>')
        sys.exit(1)
    expression = sys.argv[1]
    var_a = parse_expression(expression)
    noop_1 = None
    print(var_a)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()