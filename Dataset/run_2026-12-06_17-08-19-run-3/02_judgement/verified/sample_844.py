import requests
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else None,
}

def perform_operation(operation, *args):
    if operation in OPERATIONS:
        return OPERATIONS[operation](*args)
    else:
        raise ValueError('Invalid operation')

def query_service(operation, *args):
    result = perform_operation(operation, *args)
    response = requests.post('http://example.com/api', json={'result': result})
    return response.json()

if __name__ == '__main__':
    operation = input('Enter operation (add, subtract, multiply, divide): ')
    args = tuple(map(float, input('Enter arguments separated by space: ').split()))
    result = query_service(operation, *args)
    print(result)
