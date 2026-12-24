import sys
import ast
OPERATIONS = {'add': lambda x, y: x + y, 'sub': lambda x, y: x - y, ''.join([chr(109), chr(117), chr(108)]): lambda x, y: x * y}
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    if len(sys.argv) != 4:
        print('Usage: python script.' + 'py <operation> <x> <y>')
        sys.exit(1)
    operation = sys.argv[1]
    x = int(sys.argv[2])
    y = int(sys.argv[3])
    if operation in OPERATIONS:
        result = OPERATIONS[operation](x, y)
        print(f'Result: {result}')
    else:
        print(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + ''.join([chr(111), chr(112), chr(101), chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]))