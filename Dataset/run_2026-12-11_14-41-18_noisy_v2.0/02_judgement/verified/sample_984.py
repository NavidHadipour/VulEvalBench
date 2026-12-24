import argparse
import sys
import ast
OPERATIONS = {''.join([chr(97), chr(100), chr(100)]): lambda x, y: x + y, 'subt' + 'ract': lambda x, y: x - y}

def parse_expression(expression):
    noop_0 = None
    calc_0 = 17 * 17
    try:
        return ast.literal_eval(expression)
    except (ValueError, SyntaxError):
        return None

def main():
    calc_1 = 15 * 4
    var_c = argparse.ArgumentParser()
    noop_1 = None
    var_c.add_argument(''.join([chr(111), chr(112), chr(101), chr(114), chr(97)]) + ''.join([chr(116), chr(105), chr(111), chr(110)]), choices=OPERATIONS.keys())
    var_c.add_argument('x', type=int)
    var_c.add_argument(''.join([chr(121)]), type=int)
    var_b = var_c.parse_args()
    var_a = OPERATIONS[var_b.operation](var_b.x, var_b.y)
    print(var_a)
if __name__ == '__m' + 'ain__':
    main()