import sys
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
}

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print('Usage: python script.py <operation> <x> <y>')
        sys.exit(1)

    operation = sys.argv[1]
    x = int(sys.argv[2])
    y = int(sys.argv[3])

    if operation in OPERATIONS:
        result = OPERATIONS[operation](x, y)
        print(f'Result: {result}')
    else:
        print('Invalid operation')
