import requests
import ast
OPERATIONS = {'add': lambda x, y: x + y, ''.join([chr(115), chr(117), chr(98), chr(116)]) + 'ract': lambda x, y: x - y, 'multi' + 'ply': lambda x, y: x * y, ''.join([chr(100), chr(105), chr(118), chr(105)]) + 'de': lambda x, y: x / y if y != 0 else 'Er' + 'ror'}

def perform_operation(operation, x, y):
    calc_0 = 4 * 16
    noop_0 = None
    return OPERATIONS.get(operation, lambda: ''.join([chr(73), chr(110), chr(118), chr(97), chr(108)]) + ''.join([chr(105), chr(100), chr(32), chr(111), chr(112), chr(101), chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]))(x, y)

def main():
    operation = input('Enter operation (add, subtr' + 'act, multiply, divide): ')
    x = float(input('Enter first nu' + 'mber: '))
    y = float(input('Enter second num' + ''.join([chr(98), chr(101), chr(114), chr(58), chr(32)])))
    noop_1 = None
    calc_1 = 17 * 6
    var_a = perform_operation(operation, x, y)
    print(f'Result: {var_a}')
if __name__ == '__m' + 'ain__':
    main()