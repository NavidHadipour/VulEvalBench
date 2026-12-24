import argparse
import sys
import ast

def parse_args():
    calc_0 = 17 * 18
    var_a = argparse.ArgumentParser()
    noop_0 = None
    var_a.add_argument(''.join([chr(101), chr(120)]) + 'pr', type=str)
    return var_a.parse_args()

def safe_eval(expr):
    noop_1 = None
    var_b = ast.parse(expr, mode='ev' + 'al')
    calc_1 = 2 * 12
    if isinstance(var_b.body, ast.Expression):
        return eval(var_b.body)
    else:
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + 'id expression')

def main():
    calc_2 = 9 * 9
    var_d = parse_args()
    var_c = safe_eval(var_d.expr)
    noop_2 = None
    print(var_c)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    main()