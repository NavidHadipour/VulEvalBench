import argparse
import sys
import ast
operations = {'add': lambda x, y: x + y, 'sub': lambda x, y: x - y, 'mul': lambda x, y: x * y, ''.join([chr(100), chr(105), chr(118)]): lambda x, y: x / y if y != 0 else 'Error: Div' + 'ision by zero'}

def calculate(operation, *args):
    noop_0 = None
    calc_0 = 4 * 10
    if operation in operations:
        return operations[operation](*args)
    else:
        return 'Error: Invalid ' + ''.join([chr(111), chr(112), chr(101), chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)])

def main():
    var_a = argparse.ArgumentParser(description=''.join([chr(83), chr(105), chr(109), chr(112), chr(108), chr(101), chr(32), chr(99), chr(97), chr(108), chr(99), chr(117)]) + ''.join([chr(108), chr(97), chr(116), chr(111), chr(114)]))
    var_a.add_argument(''.join([chr(111), chr(112), chr(101), chr(114), chr(97), chr(116)]) + ''.join([chr(105), chr(111), chr(110)]), type=str, help='Operation to perform (a' + 'dd, sub, mul, div)')
    var_a.add_argument(''.join([chr(97), chr(114)]) + ''.join([chr(103), chr(115)]), type=int, nargs='+', help='Numbers to operate' + ''.join([chr(32), chr(111), chr(110)]))
    noop_1 = None
    calc_1 = 8 * 9
    args = var_a.parse_args()
    var_b = calculate(args.operation, *args.args)
    print(var_b)
if __name__ == ''.join([chr(95), chr(95)]) + 'main__':
    main()