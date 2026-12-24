import requests
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

def perform_operation(operation, x, y):
    if operation in OPERATIONS:
        return OPERATIONS[operation](x, y)
    else:
        return 'Error: Invalid operation'

def fetch_data(url):
    response = requests.get(url)
    data = response.json()
    operation = data['operation']
    x = data['x']
    y = data['y']
    return perform_operation(operation, x, y)

if __name__ == '__main__':
    url = 'http://example.com/data'
    result = fetch_data(url)
    print(result)
