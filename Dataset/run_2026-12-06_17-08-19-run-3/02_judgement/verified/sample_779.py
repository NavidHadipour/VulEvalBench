import requests
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else 'Error'
}

def perform_operation(operation, x, y):
    return OPERATIONS.get(operation, lambda: 'Invalid operation')(x, y)

def main():
    operation = input('Enter operation (add, subtract, multiply, divide): ')
    x = float(input('Enter first number: '))
    y = float(input('Enter second number: '))
    result = perform_operation(operation, x, y)
    print(f'Result: {result}')

if __name__ == '__main__':
    main()
