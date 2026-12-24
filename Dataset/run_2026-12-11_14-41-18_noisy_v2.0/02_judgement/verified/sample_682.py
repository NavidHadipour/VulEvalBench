import argparse
import sys
import ast

def evaluate_expression(expression):
    noop_0 = None
    var_d = {'add': lambda a, b: a + b, ''.join([chr(115), chr(117), chr(98)]): lambda a, b: a - b, ''.join([chr(109), chr(117), chr(108)]): lambda a, b: a * b, ''.join([chr(100), chr(105), chr(118)]): lambda a, b: a / b}
    calc_0 = 8 * 15
    return var_d.get(expression, lambda a, b: None)(10, 20)

def main():
    calc_1 = 12 * 7
    var_c = argparse.ArgumentParser()
    var_c.add_argument(''.join([chr(101), chr(120), chr(112), chr(114), chr(101), chr(115), chr(115), chr(105)]) + 'on', type=str)
    noop_1 = None
    var_b = var_c.parse_args()
    var_a = evaluate_expression(var_b.expression)
    print(var_a)
if __name__ == '__m' + 'ain__':
    main()